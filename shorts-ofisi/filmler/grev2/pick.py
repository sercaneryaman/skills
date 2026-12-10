# Pick the best take per line: Whisper accuracy gate (within .04 of the line's best), then 55% similarity to her real
# voice (her strike reading + profile chapters) + 45% UTMOS naturalness. Trim edges, gentle clean, assemble with
# paragraph-aware pauses, then forced-align the spoken text for word timings.
import json, re, difflib, glob, sys, numpy as np, soundfile as sf, librosa, whisper
sys.path.insert(0, '/home/user/shorts-ofisi/sablonlar/ses'); from utmos_score import score as utmos
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
P = '/home/user/shorts-ofisi/filmler/grev2'; SR = 48000
L = json.load(open(P + '/lines.json'))
asr = whisper.load_model('small')
ve = ChatterboxMultilingualTTS.from_pretrained(device='cpu').ve
emb = lambda y: ve.embeds_from_wavs([y], sample_rate=16000)[0]
ham, _ = librosa.load(P + '/../grev/ses/temiz2.wav', sr=16000)
real = np.mean([emb(ham[int(a * 16000):int(b * 16000)]) for a, b in ((14.1, 28.3), (46.5, 56.0), (6.3, 13.2))]
               + [emb(librosa.load(f'/home/user/shorts-ofisi/ses/temiz/bolum{k}.wav', sr=16000)[0]) for k in (2, 10)], axis=0)
norm = lambda s: re.sub(r"[^a-zçğıöşü ]", "", s.replace('İ', 'i').replace('I', 'ı').lower()).split()
picks = []
for i, l in enumerate(L, 1):
    rows = []
    for f in sorted(glob.glob(f'{P}/voice/l{i:02d}_*.wav')):
        y16, _ = librosa.load(f, sr=16000)
        h = asr.transcribe(f, language='tr', fp16=False)['text']
        acc = difflib.SequenceMatcher(None, norm(l['say']), norm(h)).ratio()
        e = emb(y16); sim = float(np.dot(real, e) / np.linalg.norm(real) / np.linalg.norm(e))
        rows.append([f, acc, sim, utmos(f), h.strip()])
    best = max(r[1] for r in rows); ok = [r for r in rows if r[1] >= best - .04]
    z = lambda v, a: (v - min(a)) / (max(a) - min(a) + 1e-9)
    S_ = [r[2] for r in ok]; U_ = [r[3] for r in ok]
    for r in ok: r.append(.55 * z(r[2], S_) + .45 * z(r[3], U_))
    win = max(ok, key=lambda r: r[5])
    for r in rows: print(i, r[0][-6:-4], f'acc={r[1]:.3f} sim={r[2]:.3f} mos={r[3]:.2f}', '*' if r is win else ' ', r[4], flush=True)
    picks.append(win[0])
json.dump(picks, open(P + '/picks.json', 'w'), indent=1)
# assemble: trim silence at the edges, pauses by position in the story
GAP = {2: .55, 3: .6, 5: .45, 6: .5, 8: .6, 9: .55, 10: .45, 11: .5}
parts, lt, t = [np.zeros(int(.35 * SR))], [], .35
for i, f in enumerate(picks, 1):
    y, sr = librosa.load(f, sr=SR); yt, idx = librosa.effects.trim(y, top_db=38)
    a = max(0, idx[0] - int(.06 * SR)); b = min(len(y), idx[1] + int(.12 * SR)); y = y[a:b]
    fd = int(.02 * SR); y[:fd] *= np.linspace(0, 1, fd); y[-fd:] *= np.linspace(1, 0, fd)
    parts.append(y); lt.append([round(t, 3), round(t + len(y) / SR, 3)]); t += len(y) / SR
    g = GAP.get(i, .38); parts.append(np.zeros(int(g * SR))); t += g
v = np.concatenate(parts); sf.write(P + '/ses/voice_raw.wav', v.astype(np.float32), SR)
json.dump(lt, open(P + '/ses/lines_t.json', 'w')); print('assembled', round(len(v) / SR, 2))
