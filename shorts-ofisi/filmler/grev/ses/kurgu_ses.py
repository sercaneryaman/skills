# Ana okuma (2.4-62.6 s) + 2. kapanış okuması; uzun boşlukları 0.75 sn'ye kısaltır, sessizlikte gürültüyü bastırır.
import numpy as np, soundfile as sf
y, sr = sf.read('temiz.wav')
def act(seg, thr_db=-38):
    h = int(.01*sr); n = len(seg)//h
    e = np.array([np.sqrt(np.mean(seg[i*h:(i+1)*h]**2)) for i in range(n)])
    return 20*np.log10(e+1e-9) > thr_db, h
def trim_edges(a, b):
    seg = y[int(a*sr):int(b*sr)]; m, h = act(seg)
    idx = np.where(m)[0]; s = max(0, idx[0]*h - int(.12*sr)); e = min(len(seg), (idx[-1]+1)*h + int(.18*sr))
    return seg[s:e]
def squeeze(seg, maxgap=.75):
    m, h = act(seg); out = []; i = 0; last = 0; n = len(m)
    while i < n:
        if not m[i]:
            j = i
            while j < n and not m[j]: j += 1
            g = (j - i)*h/sr
            if g > maxgap and i > 0 and j < n:
                keep = int(maxgap*sr/2); a = i*h; b = j*h
                out.append(seg[last:a+keep]); last = b-keep
            i = j
        else: i += 1
    out.append(seg[last:])
    f = int(.015*sr); res = out[0]
    for p in out[1:]:
        r = np.linspace(1, 0, f); res = np.concatenate([res[:-f], res[-f:]*r + p[:f]*(1-r), p[f:]])
    return res
def gate(seg):
    m, h = act(seg, -42); g = np.repeat(np.where(m, 1.0, .2), h)
    g = np.pad(g, (0, len(seg)-len(g)), constant_values=.2)
    k = int(.06*sr); g = np.convolve(np.maximum.accumulate if False else g, np.ones(k)/k, 'same')
    return seg * np.clip(g, .2, 1)
main = squeeze(trim_edges(2.4, 62.7)); end = trim_edges(73.7, 76.8)
v = np.concatenate([np.zeros(int(.35*sr)), main, np.zeros(int(.55*sr)), end, np.zeros(int(.6*sr))])
v = gate(v)
sf.write('voice.wav', v.astype(np.float32), sr); print('voice', round(len(v)/sr, 2), 's')
