# Grev v2 mix: voice + three CC0 music sections (Freesound) + earshot effects on the animation cues; music ducks under the voice.
import json, numpy as np, soundfile as sf, librosa
from scipy.signal import butter, sosfilt
B = '/home/user/shorts-ofisi/filmler/grev2'; G = '/home/user/shorts-ofisi/filmler/grev'; SR = 48000
T = json.load(open(B + '/cues.json')); DUR = T['DUR']; N = int(SR * DUR); S = T['S']
hp = lambda x, f: sosfilt(butter(2, f, btype='high', fs=SR, output='sos'), x, axis=0)
def load(p):
    y, _ = librosa.load(p, sr=SR, mono=False); y = y.T if y.ndim > 1 else np.stack([y, y], 1)
    return y / (np.abs(y).max() + 1e-9)
def put(buf, x, at, g=1.0):
    i = int(at * SR)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i)
    if n > 0: buf[i:i + n] += x[:n] * g
def env(a, b, fi, fo):
    e = np.zeros(N); i0, i1 = int(a * SR), min(N, int(b * SR)); L = i1 - i0; seg = np.ones(L)
    f1, f2 = int(fi * SR), int(fo * SR); seg[:f1] *= np.linspace(0, 1, f1); seg[L - f2:] *= np.linspace(1, 0, f2); e[i0:i1] = seg
    return e[:, None]
def section(path, a, b, fi, fo, off=0.0, g=1.0):
    y = load(path); s = int(off * SR); y = y[s:s + int((b - a) * SR)]; buf = np.zeros((N, 2)); put(buf, y, a, g); return buf * env(a, b, fi, fo)
voice = np.zeros((N, 2)); v, _ = librosa.load(B + '/ses/voice.wav', sr=SR); put(voice, np.stack([v, v], 1), 0)
M = G + '/muzik/'
mus = (section(M + '648688.mp3', 0.0, T['gelmez'] + .15, .8, .35, g=.9)
       + section(M + '696751.mp3', T['ardindan'] - .4, S[10] - .2, .6, .9, off=2.0) * 1.25
       + section(M + '440815.mp3', S[10] - .5, DUR, 1.2, 1.8, off=8.0, g=.8))
vp = np.convolve(np.abs(voice[:, 0]), np.ones(int(.2 * SR)) / (.2 * SR), 'same'); vp = np.clip(vp / (np.percentile(vp, 95) + 1e-9), 0, 1)
mus *= (1 - .55 * vp)[:, None]
X = {k: load(f'{G}/sfx/{k}.wav') for k in ('tokmak', 'boom', 'whoosh', 'stamp', 'tick', 'yuru', 'ruzgar', 'davul', 'kagit')}
fx = np.zeros((N, 2))
put(fx, X['whoosh'], T['koleler'] + .3, .4); put(fx, X['boom'], T['maasli'] - .05, .55)
put(fx, X['whoosh'], T['grev1'] - .55, .35); put(fx, X['tokmak'], T['grev1'] - .06, .95); put(fx, X['boom'], T['grev1'] - .03, .6)
put(fx, X['kagit'], S[3] - .2, .35); put(fx, X['whoosh'], T['krallar'] - .4, .3); put(fx, X['tick'], T['krallar'], .5)
for k in range(4): put(fx, X['tick'], T['oyar'] - .05 + k * .22, .45)
put(fx, X['whoosh'], T['boyar'] - .4, .35); put(fx, X['tick'], T['para'] + .25, .5); put(fx, X['davul'], T['tahildir'] - .1, .7)
for k in range(5): put(fx, X['davul'], T['bes'] + .1 + k * .16, .55)
put(fx, X['boom'], T['gelmez'] - .1, .55)
w = X['ruzgar']; wb = np.zeros((N, 2)); put(wb, np.concatenate([w, w]), T['gelmez'] - .5, .55); fx += wb * env(T['gelmez'] - .5, S[7] + .5, .8, 1.0)
for k in range(3): put(fx, X['tick'], T['ardindan'] - .2 + k * .5, .5)
put(fx, X['tokmak'], T['yere'] - .02, .85); put(fx, X['yuru'], T['nobet'] - .3, .55); put(fx, X['yuru'], T['nobet'] + 1.0, .45)
put(fx, X['davul'], T['otur'], .8); wb = np.zeros((N, 2)); put(wb, w, T['yetkili'] - .3, .45); fx += wb * env(T['yetkili'] - .3, S[9], .6, .6)
for k in range(5): put(fx, X['davul'], T['tahil_gelir'] - .1 + k * .1, .45)
put(fx, X['whoosh'], T['sorun'] - .3, .35); put(fx, X['tick'], T['yine'] + .3, .5); put(fx, X['tick'], T['yine'] + .9, .5)
put(fx, X['boom'], T['surpriz'] - .05, .6); put(fx, X['kagit'], T['papirus'] - .5, .45)
put(fx, X['tick'], S[11] + .1, .5); put(fx, X['tick'], T['roma'] - .1, .5); put(fx, X['whoosh'], T['dortyuz'] - .3, .3)
put(fx, X['kagit'], T['torino'] - .3, .35)
put(fx, X['stamp'], T['iste'] + .38, 1.0); put(fx, X['boom'], T['iste'] + .4, .55); put(fx, X['whoosh'], T['yani'] - .4, .3)
mix = voice + fx * .5 + mus * .28
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); sp = vp > .3
print('voice', round(db(voice[sp, 0]), 1), 'music under voice', round(db(mus[sp, 0] * .28), 1))
mix = hp(mix, 30); mix /= np.abs(mix).max() / .9
sf.write(B + '/proj/assets/mix.wav', mix.astype(np.float32), SR); print('mix', DUR)
