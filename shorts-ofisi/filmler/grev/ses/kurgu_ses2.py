# kurgu_ses.py ile aynı kesimler: kesim noktaları eski temiz.wav'dan hesaplanır, örnekler yeni temiz2.wav'dan alınır.
import numpy as np, soundfile as sf
ref, sr = sf.read('temiz.wav'); src, _ = sf.read('temiz2.wav'); assert len(ref) == len(src)
def act(seg, thr_db=-38):
    h = int(.01*sr); n = len(seg)//h
    e = np.array([np.sqrt(np.mean(seg[i*h:(i+1)*h]**2)) for i in range(n)])
    return 20*np.log10(e+1e-9) > thr_db, h
def edges(a, b):
    i0 = int(a*sr); seg = ref[i0:int(b*sr)]; m, h = act(seg); idx = np.where(m)[0]
    s = max(0, idx[0]*h - int(.12*sr)); e = min(len(seg), (idx[-1]+1)*h + int(.18*sr)); return i0+s, i0+e
def squeeze(s0, e0, maxgap=.75):
    seg = ref[s0:e0]; m, h = act(seg); pieces = []; i = 0; last = 0; n = len(m)
    while i < n:
        if not m[i]:
            j = i
            while j < n and not m[j]: j += 1
            if (j-i)*h/sr > maxgap and i > 0 and j < n:
                keep = int(maxgap*sr/2); pieces.append((last, i*h+keep)); last = j*h-keep
            i = j
        else: i += 1
    pieces.append((last, len(seg)))
    out = [src[s0+a:s0+b] for a, b in pieces]; f = int(.015*sr); res = out[0]
    for p in out[1:]:
        r = np.linspace(1, 0, f); res = np.concatenate([res[:-f], res[-f:]*r + p[:f]*(1-r), p[f:]])
    return res
s, e = edges(2.4, 62.7); main = squeeze(s, e); s2, e2 = edges(73.7, 76.8); end = src[s2:e2]
f = int(.02*sr); end = end.copy(); end[:f] *= np.linspace(0, 1, f); end[-f:] *= np.linspace(1, 0, f)
main = main.copy(); main[:f] *= np.linspace(0, 1, f); main[-f:] *= np.linspace(1, 0, f)
v = np.concatenate([np.zeros(int(.35*sr)), main, np.zeros(int(.55*sr)), end, np.zeros(int(.6*sr))])
old, _ = sf.read('voice.wav'); print('yeni', len(v), 'eski', len(old))
sf.write('voice2.wav', v.astype(np.float32), sr)
