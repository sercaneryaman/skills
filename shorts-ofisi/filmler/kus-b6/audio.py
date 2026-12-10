# B6 sound: cloned voice, an energetic 120 bpm synth sports bed (kick, clap, hats, bass, stab chords) that drops
# out for the last lines, crowd bed (earshot), whistle at the start and at the landing, ticks on each day, cheer +
# swoosh at the arrival, ticks as scoreboard rows land. Music is ducked under the voice.
import json, numpy as np, soundfile as sf, librosa
from scipy.signal import butter, sosfilt
B = '/home/user/shorts-ofisi/filmler/kus-b6'; A = B + '/proj/assets'; SR = 48000
T = json.load(open(B + '/cues.json')); DUR = T['DUR']; N = int(SR * DUR); t = np.arange(N) / SR
lp = lambda x, f: sosfilt(butter(2, f, fs=SR, output='sos'), x, axis=0)
hp = lambda x, f: sosfilt(butter(2, f, btype='high', fs=SR, output='sos'), x, axis=0)
rng = np.random.default_rng(3)
def load(n):
    y, _ = librosa.load(f'{B}/sfx/{n}', sr=SR, mono=True); return y / (np.abs(y).max() + 1e-9)
def put(buf, x, at, g=1.0, pan=0.0):
    i = int(at * SR)
    if i >= N: return
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i); buf[i:i + n, 0] += x[:n] * g * np.sqrt(1 - pan) ; buf[i:i + n, 1] += x[:n] * g * np.sqrt(1 + pan)
voice, fx, mus = (np.zeros((N, 2)) for _ in range(3))
v, sr = sf.read(A + '/voice.wav'); v = v.mean(1) if v.ndim > 1 else v
if sr != SR: v = librosa.resample(v, orig_sr=sr, target_sr=SR)
n = min(N, len(v)); voice[:n, 0] = v[:n]; voice[:n, 1] = v[:n]
vp = np.convolve(np.abs(voice[:, 0]), np.ones(int(.25 * SR)) / (.25 * SR), 'same'); vp = np.clip(vp / (vp.max() + 1e-9) * 3, 0, 1)
# ---- music: 120 bpm
bpm = 120; beat = 60 / bpm; end_mus = T['tek'] - .2
def kick():
    tt = np.arange(int(.35 * SR)) / SR; f = 50 + 90 * np.exp(-tt * 30); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)
def clap():
    tt = np.arange(int(.2 * SR)) / SR; return hp(rng.normal(0, 1, len(tt)), 900) * np.exp(-tt * 22) * .6
def hat():
    tt = np.arange(int(.05 * SR)) / SR; return hp(rng.normal(0, 1, len(tt)), 7000) * np.exp(-tt * 90) * .35
def saw(f, d):
    tt = np.arange(int(d * SR)) / SR; x = sum(np.sin(2 * np.pi * f * k * tt) / k for k in range(1, 8)); return x * np.exp(-tt * 3) * .25
K, C, H = kick(), clap(), hat()
mf = lambda m: 440 * 2 ** ((m - 69) / 12)
prog = [[45, 57, 60, 64], [41, 57, 60, 65], [48, 55, 60, 64], [43, 55, 59, 62]]
b = 0; tt0 = .05
while tt0 + b * beat < end_mus:
    at = tt0 + b * beat; bar = b // 4; ch = prog[bar % 4]; build = min(1, at / max(1, T['S']['4']))
    put(mus, K, at, .9)
    if b % 2 == 1: put(mus, C, at, .5 + .3 * build)
    for h in (0, .5): put(mus, H, at + h * beat, .5, .4 if h else -.4)
    put(mus, lp(saw(mf(ch[0] - 12), beat * .9), 400), at + .5 * beat, .55)            # off-beat bass
    if b % 4 == 0:
        for m in ch[1:]: put(mus, lp(saw(mf(m), beat * 1.6), 2400), at, .16 * (.5 + .5 * build), (m % 3 - 1) * .3)
    b += 1
rel = int(.6 * SR); i0 = int(end_mus * SR); mus[i0:i0 + rel] *= np.linspace(1, 0, rel)[:, None]; mus[i0 + rel:] = 0
mus *= (1 - .5 * vp)[:, None]
# ---- sfx
crowd = load('crowd.wav'); reps = int(np.ceil(N / len(crowd))) + 1; cb = np.tile(crowd, reps)[:N]
env = np.clip(t / 1.0, 0, 1) * (.5 + .5 * np.clip((t - T['S']['3']) / 6, 0, 1)) * np.clip((T['skor'] + 1 - t) / 1.5, .25, 1)
fx[:, 0] += cb * env * .10; fx[:, 1] += np.roll(cb, 3000) * env * .10
wh = load('whistle.wav'); put(fx, wh, T['cikti'] - .05, .55); put(fx, wh, T['indi'] - .05, .55); put(fx, wh, DUR - 1.6, .4)
tk = load('tick.wav')
for k in ('g3', 'g5', 'g7', 'g9', 'indi'): put(fx, tk, T[k] - .05, .8)
for k in ('skor', 'y2021', 'y2007', 'bitmedi'): put(fx, tk, T[k] - .1, .7)
put(fx, load('cheer.wav'), T['km'] - .1, .45); put(fx, load('swoosh.wav'), T['indi'] - .3, .5)
for k in ('ekim13', 'hala', 'skor'): put(fx, load('swoosh.wav'), T[k] - .25, .4)
mix = voice * 1.0 + fx * .85 + mus * .55
mix = hp(mix, 30); mix /= np.abs(mix).max() / .89
sf.write(A + '/mix.wav', mix.astype(np.float32), SR); print('mix', DUR)
