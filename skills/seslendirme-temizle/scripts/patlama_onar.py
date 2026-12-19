"""Repair mic pops and sharp consonant bursts. Usage: patlama_onar.py temiz.wav ham.wav cikis.wav [ofset_sn] [tavan_db=12] [patlama_db=7]
temiz.wav must share ham.wav's timeline (iyilestir.py keeps it); ofset = start of temiz inside ham (e.g. 112).
1. Pops: in the RAW take, breath blasts push the <120 Hz waveform past 0.2 (the phone then saturates/compresses the
   speech riding on it). Those windows (-20/+40 ms) are lowered patlama_db in temiz with 10 ms ramps.
2. Bursts: any 2 ms peak more than tavan_db above the 40 ms RMS is pulled down to that ceiling (1 ms attack, 25 ms release).
Prints how many of each it fixed."""
import sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
src, ham, out = sys.argv[1:4]; off = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
CEIL = float(sys.argv[5]) if len(sys.argv) > 5 else 12.0   # burst ceiling, dB over 40 ms RMS
POP = float(sys.argv[6]) if len(sys.argv) > 6 else 7.0     # pop window cut, dB
y, sr = sf.read(src); y = y.mean(1) if y.ndim > 1 else y
h, hsr = sf.read(ham); h = h.mean(1) if h.ndim > 1 else h
h = h[int(off * hsr):int(off * hsr) + int(len(y) / sr * hsr)]
lf = np.abs(sosfiltfilt(butter(4, 120, 'low', fs=hsr, output='sos'), h)) > 0.2
g = np.ones(len(y)); n_pop = 0; i = 0; r = int(.01 * sr)
idx = np.flatnonzero(lf)
while i < len(idx):
    j = i
    while j + 1 < len(idx) and idx[j + 1] - idx[j] < int(.01 * hsr): j += 1
    a = int((idx[i] / hsr - .02) * sr); b = int((idx[j] / hsr + .04) * sr); a, b = max(a, r), min(b, len(y) - r)
    w = np.full(b - a, 10 ** (-POP / 20)); w[:r] = np.linspace(1, w[0], r); w[-r:] = np.linspace(w[0], 1, r)
    g[a:b] = np.minimum(g[a:b], w); n_pop += 1; i = j + 1
y = y * g
# burst limiter
F = int(.002 * sr); pk = np.maximum.reduceat(np.abs(y), np.arange(0, len(y), F))
rms = np.sqrt(np.convolve(y ** 2, np.ones(int(.04 * sr)) / int(.04 * sr), 'same'))[::F][:len(pk)]
ceil = rms * 10 ** (CEIL / 20); gb = np.minimum(1, ceil / (pk + 1e-9)); n_b = int(np.sum(gb < .9))
rel = np.exp(-F / (.025 * sr)); s = 1.0; out_g = np.empty_like(gb)
for k in range(len(gb) - 1, -1, -1):          # look-ahead: gain already low when the burst arrives
    s = min(gb[k], s * rel + (1 - rel)); out_g[k] = s
gs = np.repeat(out_g, F)[:len(y)]; gs = np.convolve(gs, np.ones(int(.001 * sr)) / int(.001 * sr), 'same')
sf.write(out, (y * gs).astype(np.float32), sr); print('patlama', n_pop, 'sivri tepe', n_b)
