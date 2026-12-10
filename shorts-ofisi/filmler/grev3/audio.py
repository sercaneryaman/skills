# Voice + 'Mystery Bazaar' (Kevin MacLeod, incompetech, CC BY 4.0) kept far under the voice.
import json, numpy as np, soundfile as sf, librosa
from scipy.signal import butter, sosfilt
B = '/home/user/shorts-ofisi/filmler/grev3'; SR = 48000
C = json.load(open(B + '/cues.json')); DUR = C['DUR']; N = int(SR * DUR)
v, _ = librosa.load(B + '/ses/voice.wav', sr=SR); voice = np.zeros(N); voice[:min(N, len(v))] = v[:N]
m, _ = librosa.load(B + '/muzik/mystery_bazaar.mp3', sr=SR, mono=False); m = m.T if m.ndim > 1 else np.stack([m, m], 1)
m = m[:N]; m = np.pad(m, ((0, N - len(m)), (0, 0))); m /= np.abs(m).max() + 1e-9
fi, fo = int(1.5 * SR), int(2.5 * SR); m[:fi] *= np.linspace(0, 1, fi)[:, None]; m[-fo:] *= np.linspace(1, 0, fo)[:, None]
vp = np.convolve(np.abs(voice), np.ones(int(.25 * SR)) / (.25 * SR), 'same'); vp = np.clip(vp / (np.percentile(vp, 95) + 1e-9), 0, 1)
m = sosfilt(butter(2, [120, 7000], 'band', fs=SR, output='sos'), m, axis=0)
m *= (1 - .6 * vp)[:, None]
db0 = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); sp0 = vp > .3
g = 10 ** ((db0(voice[sp0]) - 19 - db0(m[sp0, 0])) / 20); mix = np.stack([voice, voice], 1) + m * g
db = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9); sp = vp > .3
print('voice', round(db(voice[sp]), 1), 'music under voice', round(db(m[sp, 0] * g), 1))
mix = sosfilt(butter(2, 40, btype='high', fs=SR, output='sos'), mix, axis=0); mix /= np.abs(mix).max() / .9
sf.write(B + '/proj/assets/mix.wav', mix.astype(np.float32), SR); print('mix', DUR)
