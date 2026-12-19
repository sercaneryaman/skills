"""Measure voice files. Usage: olc.py dosya.wav[:bas:bit] ...
Prints DNSMOS (sig/bak/ovrl), band balance, noise floor, peak, f0 and 'breath-like' spans (-45..-25 dB, >=120 ms,
between silences). Mix files score lower bak because music counts as background: compare like with like."""
import sys, numpy as np, soundfile as sf, librosa
from speechmos import dnsmos
for arg in sys.argv[1:]:
    p = arg.split(':'); y, sr = sf.read(p[0]); y = y.mean(1) if y.ndim > 1 else y
    a, b = (float(p[1]), float(p[2])) if len(p) > 2 else (0, len(y) / sr); s = y[int(a * sr):int(b * sr)]
    z = librosa.resample(s, orig_sr=sr, target_sr=16000); z = z / (np.abs(z).max() + 1e-9) * .9
    r = [dnsmos.run(z[i:i + 160000], 16000) for i in range(0, max(1, len(z) - 160000 + 1), 160000)]
    mos = {k: round(float(np.mean([x[k] for x in r])), 2) for k in ('sig_mos', 'bak_mos', 'ovrl_mos')}
    S = np.abs(np.fft.rfft(s)) ** 2; fr = np.fft.rfftfreq(len(s), 1 / sr)
    band = [round(float(10 * np.log10(S[(fr >= l) & (fr < h)].sum() / S.sum())), 1) for l, h in [(20, 100), (100, 200), (200, 500), (500, 1200), (1200, 2500), (2500, 5000), (5000, 9000), (9000, 16000)]]
    F = int(.02 * sr); e = 20 * np.log10(np.sqrt(np.add.reduceat(s ** 2, np.arange(0, len(s), F)) / F) + 1e-9)
    f0 = librosa.yin(librosa.resample(s, orig_sr=sr, target_sr=16000), fmin=70, fmax=400, sr=16000)
    rms = librosa.feature.rms(y=librosa.resample(s, orig_sr=sr, target_sr=16000))[0][:len(f0)]
    br, run = [], 0
    for i, v in enumerate(e):
        if -45 < v < -25: run += 1
        else:
            if run >= 6 and v < -45 and i - run > 0 and e[i - run - 1] < -45: br.append(round(a + (i - run) * .02, 2))
            run = 0
    print(p[0].split('/')[-1], mos, 'bant', band, 'taban', round(np.percentile(e, 10), 1), 'tepe', round(float(np.abs(s).max()), 2),
          'f0', np.percentile(f0[rms > np.percentile(rms, 60)], [10, 50, 90]).round(0).tolist(), 'nefes?', br[:20])
