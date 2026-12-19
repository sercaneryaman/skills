"""Cut sentences without breaths and place them. Usage: kes.py plan.json cikis.wav
plan.json: {"lead": 0.3, "gap": 0.28, "segments": [{"src": "x.wav", "a": 6.66, "b": 10.22, "at": null, "gap": null}, ...]}
a/b = whisper start of first word / end of last word in src. Edges move to the first real silence (-46 dB / 30 ms,
max 0.35 s; "hard_a"/"hard_b": true keeps that edge exact, for words with no pause between), so a breath separated by silence is never kept. "at" = absolute start time (keeps sync with a picture
edit), otherwise the clip follows the previous one after "gap". Writes cikis.wav and cikis.json (line times)."""
import sys, json, numpy as np, soundfile as sf
P = json.load(open(sys.argv[1])); out = sys.argv[2]; cache = {}
def load(f):
    if f not in cache:
        y, sr = sf.read(f); cache[f] = (y.mean(1) if y.ndim > 1 else y, sr)
    return cache[f]
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
def edge(y, sr, t, d):
    W, S = int(.03 * sr), int(.005 * sr); i = int(t * sr)
    for _ in range(int(.35 * sr / S)):
        j = i - W if d < 0 else i
        if db(y[max(j, 0):max(j, 0) + W]) < -46: return (i + d * int((.02 if d < 0 else .03) * sr)) / sr
        i += d * S
    return i / sr
clips, t, sr0 = [], P.get('lead', .3), None
for s in P['segments']:
    y, sr = load(s['src']); sr0 = sr0 or sr; assert sr == sr0, 'all sources need one sample rate'
    a2 = s['a'] if s.get('hard_a') else edge(y, sr, s['a'], -1); b2 = s['b'] if s.get('hard_b') else edge(y, sr, s['b'], 1)
    x = y[int(a2 * sr):int(b2 * sr)].copy(); f = int(.012 * sr); x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    T = s['at'] if s.get('at') is not None else t
    if clips: assert T - clips[-1][1] > .12, f'overlap at {T:.2f}'
    clips.append([round(T, 3), round(T + len(x) / sr, 3), x]); t = T + len(x) / sr + (s.get('gap') or P.get('gap', .28))
v = np.zeros(int((clips[-1][1] + .05) * sr0))
for T, _, x in clips: i = int(T * sr0); v[i:i + len(x)] += x
sf.write(out, v.astype(np.float32), sr0); json.dump([c[:2] for c in clips], open(out[:-4] + '.json', 'w'))
print('ses', round(len(v) / sr0, 2), 'boşluklar', [round(clips[k][0] - clips[k - 1][1], 2) for k in range(1, len(clips))])
