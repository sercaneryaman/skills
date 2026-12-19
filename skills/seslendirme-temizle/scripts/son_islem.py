"""Gentle finish + targeted plosive repair. Usage: son_islem.py giris.wav cikis.wav
Pops = windows where 30-140 Hz energy rivals 300-3000 Hz; only there a 150 Hz high-pass is crossfaded in.
150 Hz keeps an adult voice's fundamental (check f0 with olc.py; lower it for deep male voices)."""
import sys, subprocess, tempfile, os, numpy as np, soundfile as sf
src, out = sys.argv[1], sys.argv[2]; T = tempfile.mkdtemp()
ff = lambda a, o: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', a, '-ar', '48000', o], check=True)
ff('highpass=f=70:poles=2', f'{T}/b.wav'); ff('highpass=f=70:poles=2,highpass=f=150:poles=2,highpass=f=150:poles=2', f'{T}/hp.wav')
y, sr = sf.read(f'{T}/b.wav'); hp, _ = sf.read(f'{T}/hp.wav')
N, H = 2048, 480; fr = np.fft.rfftfreq(N, 1 / sr); lo = (fr >= 30) & (fr < 140); mid = (fr >= 300) & (fr < 3000)
pop = np.zeros(len(y)); n = 0
for i in range(0, len(y) - N, H):
    X = np.abs(np.fft.rfft(y[i:i + N] * np.hanning(N))) ** 2
    L, M = 10 * np.log10(X[lo].sum() + 1e-12), 10 * np.log10(X[mid].sum() + 1e-12)
    if L > M - 4 and L > 10 * np.log10(N) - 45: pop[max(0, i - int(.02 * sr)):i + N + int(.02 * sr)] = 1; n += 1
k = np.hanning(int(.03 * sr)); k /= k.sum(); m = np.clip(np.convolve(pop, k, 'same'), 0, 1)
sf.write(f'{T}/p.wav', (y * (1 - m) + hp * m).astype(np.float32), sr)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{T}/p.wav', '-af',
                'equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3200:t=q:w=1:g=1.5,equalizer=f=10000:t=q:w=1:g=1,'
                'deesser=i=0.25,acompressor=threshold=-22dB:ratio=2:attack=10:release=150:makeup=1.3',
                '-ar', '48000', out], check=True)
print('patlama penceresi', n, 'tepe', round(float(np.abs(sf.read(out)[0]).max()), 2))
