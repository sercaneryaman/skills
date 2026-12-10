# Grev miksi: ses + üç müzik bölümü (Freesound CC0) + earshot efektleri, müzik sese göre kısılır.
# A: "The Long Egyptian Walk" (648688) 0 -> "tahıl gelmedi" (kesilir, sessizlik + rüzgâr)
# B: "BASS BENDIR" (696751) gün çetelesi -> alıntı sonu (gerilim, yürüyüş)
# C: "ney-1" (440815) firavun/ekmek -> son (duygusal kapanış)
import json, numpy as np, soundfile as sf, librosa
from scipy.signal import butter, sosfilt
B = '/home/user/shorts-ofisi/filmler/grev'; SR = 48000
T = json.load(open(B + '/cues.json')); DUR = 64.3; N = int(SR * DUR)
hp = lambda x, f: sosfilt(butter(2, f, btype='high', fs=SR, output='sos'), x, axis=0)
lp = lambda x, f: sosfilt(butter(2, f, fs=SR, output='sos'), x, axis=0)
def load(p, mono=False):
    y, _ = librosa.load(p, sr=SR, mono=mono)
    y = y.T if y.ndim > 1 else np.stack([y, y], 1)
    return y / (np.abs(y).max() + 1e-9)
def put(buf, x, at, g=1.0):
    i = int(at * SR); x = x if x.ndim > 1 else np.stack([x, x], 1)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), N - i)
    if n > 0: buf[i:i + n] += x[:n] * g
def env(a, b, fi, fo):
    e = np.zeros(N); i0, i1 = int(a * SR), min(N, int(b * SR)); L = i1 - i0
    seg = np.ones(L); f1, f2 = int(fi * SR), int(fo * SR)
    seg[:f1] *= np.linspace(0, 1, f1); seg[L - f2:] *= np.linspace(1, 0, f2); e[i0:i1] = seg; return e[:, None]
def section(path, a, b, fi, fo, off=0.0, g=1.0):
    y = load(path); s = int(off * SR); y = y[s:s + int((b - a) * SR)]
    buf = np.zeros((N, 2)); put(buf, y, a, g); return buf * env(a, b, fi, fo)
voice = np.zeros((N, 2)); v, sr = sf.read(B + '/ses/voice.wav'); v = v if v.ndim == 1 else v.mean(1)
put(voice, v, 0)
# music
M = B + '/muzik/'
mA = section(M + '648688.mp3', 0.0, T['gelmedi'] + .15, .8, .35, g=.9)
mB = section(M + '696751.mp3', T['gun1'] - .4, T['firavun2'] + .3, .6, .9, off=2.0, g=1.0)
mC = section(M + '440815.mp3', T['firavun2'] - .5, DUR, 1.2, 1.6, off=8.0, g=.8)
mus = mA + mB * 1.25 + mC
# duck under the voice
vp = np.convolve(np.abs(voice[:, 0]), np.ones(int(.2 * SR)) / (.2 * SR), 'same'); vp = np.clip(vp / (np.percentile(vp, 95) + 1e-9), 0, 1)
mus *= (1 - .55 * vp)[:, None]
# sfx
S = B + '/sfx/'; fx = np.zeros((N, 2))
L = {k: load(S + k + '.wav') for k in ('tokmak', 'boom', 'whoosh', 'stamp', 'tick', 'yuru', 'ruzgar', 'davul', 'kagit')}
put(fx, L['boom'], T['maas'] - .2, .55)
put(fx, L['whoosh'], T['uc'] - .45, .45); put(fx, L['whoosh'], T['grup'] - .45, .35)
put(fx, L['tokmak'], T['isi'] + .02, .95); put(fx, L['boom'], T['isi'] + .05, .7)
for k in ('bunlar', 'firavun', 'duvar', 'maaslari', 'ekmek', 'bira'): put(fx, L['whoosh'], T[k] - .45, .3)
put(fx, L['kagit'], T['tahildi'] - .1, .35)
put(fx, L['boom'], T['gelmedi'] - .05, .6)
# wind under the silence and the tally
w = L['ruzgar']; wb = np.zeros((N, 2)); put(wb, np.concatenate([w, w]), T['gelmedi'] - .5, .55); fx += wb * env(T['gelmedi'] - .5, T['ustalar'] + 1.0, .8, 1.2)
for t in (T['gun1'], T['gun1'] + (T['gun2'] - T['gun1']) * .55, T['gun2'] + .3): put(fx, L['davul'], t, .9); put(fx, L['tick'], t, .5)
put(fx, L['tokmak'], T['yere'] + .05, .8)
put(fx, L['yuru'], T['hep'] - .1, .55); put(fx, L['yuru'], T['hep'] + 1.2, .45)
put(fx, L['davul'], T['otur'] + .05, .8)
put(fx, L['boom'], T['aciz'] - .05, .7)
for k in ('giysi', 'yag', 'balik'): put(fx, L['tick'], T[k] + .25, .45)
put(fx, L['whoosh'], T['firavun2'] - .5, .35); put(fx, L['boom'], T['ekmek2'] - .05, .65)
put(fx, L['boom'], T['kazandi'] - .05, .5)
put(fx, L['kagit'], T['katip'] - .2, .4); put(fx, L['kagit'], T['yazdi'] - .2, .35)
put(fx, L['stamp'], T['bilinen'] + .4, 1.0); put(fx, L['boom'], T['bilinen'] + .42, .6)
put(fx, L['whoosh'], T['abone'] - .45, .35)
mix = voice * 1.0 + fx * .55 + mus * .45
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); sp = vp > .3
print("voice", round(db(voice[sp, 0]), 1), "music under voice", round(db(mus[sp, 0] * .30), 1), "music alone", round(db(mus[~sp, 0] * .30), 1))
mix = hp(mix, 30); mix /= np.abs(mix).max() / .9
sf.write(B + '/proj/assets/mix.wav', mix.astype(np.float32), SR); print('mix', DUR)
