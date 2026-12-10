# Clean takes only (false starts removed), natural pauses, 20 ms fades at every cut.
# Line 11 is joined from two pieces so the 0.1 s dropout before "kilometre" is removed (15 ms crossfade).
import numpy as np, soundfile as sf, json
y, sr = sf.read('temiz.wav')
SEG = [(4.51, 7.95), (8.61, 12.13), (13.18, 15.10), (15.57, 19.90), (29.23, 35.26), (35.97, 39.73), (40.21, 42.34),
       (46.59, 49.25), (53.41, 57.36), (57.89, 60.67), [(61.30, 64.32), (64.40, 67.17)], (68.51, 71.50), (72.03, 75.58),
       (76.14, 80.86), (81.52, 85.90), (86.40, 91.86)]
GAP = {1: .38, 2: .45, 3: .5, 4: .55, 5: .45, 6: .38, 7: .55, 8: .38, 9: .38, 10: .5, 11: .55, 12: .38, 13: .4, 14: .6, 15: .42}
f = int(.02 * sr); xf = int(.015 * sr)
def cut(a, b, pre=.06, post=.12):
    return y[int((a - pre) * sr):int((b + post) * sr)].copy()
out, t, lt = [np.zeros(int(.3 * sr))], .3, []
for i, sg in enumerate(SEG, 1):
    if isinstance(sg, list):
        p1 = cut(*sg[0], post=0); p2 = cut(*sg[1], pre=0)
        x = np.concatenate([p1[:-xf], p1[-xf:] * np.linspace(1, 0, xf) + p2[:xf] * np.linspace(0, 1, xf), p2[xf:]])
    else:
        x = cut(*sg)
    x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
    out.append(x); lt.append([round(t, 3), round(t + len(x) / sr, 3)]); t += len(x) / sr
    g = GAP.get(i, .7); out.append(np.zeros(int(g * sr))); t += g
v = np.concatenate(out); sf.write('voice.wav', v.astype(np.float32), sr)
json.dump(lt, open('lines_t.json', 'w')); print('voice', round(len(v) / sr, 2), 'lines', len(lt))
