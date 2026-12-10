"""Original Egyptian-style beds in maqam Hijaz on D (ney, oud, darbuka, drone).
All sounds synthesized here: no third-party samples, no licence needed."""
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, fftconvolve, lfilter

SR = 48000
DUR = 62.0
rng = np.random.default_rng(7)
D3 = 146.83
HIJAZ = [0, 1, 4, 5, 7, 8, 10, 12, 13, 16, 17, 19]  # D Eb F# G A Bb C D ...

def hz(deg, base=D3):
    o, i = divmod(deg, 7)
    return base * 2 ** ((HIJAZ[i] + 12 * o) / 12)

def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], 'band', fs=SR, output='sos'), x)

def lp(x, f, order=2):
    return sosfilt(butter(order, f, 'low', fs=SR, output='sos'), x)

def hp(x, f, order=2):
    return sosfilt(butter(order, f, 'high', fs=SR, output='sos'), x)

def buf():
    return np.zeros(int(SR * DUR) + SR * 4)

def add(b, x, t, g=1.0):
    i = int(t * SR)
    n = min(len(x), len(b) - i)
    if n > 0:
        b[i:i + n] += g * x[:n]

def reverb(x, t60=2.6, mix=0.32, pre=0.02):
    n = int(t60 * SR)
    env = np.exp(-6.9 * np.arange(n) / n)
    ir = rng.standard_normal(n) * env
    ir = lp(ir, 6000)
    ir = np.concatenate([np.zeros(int(pre * SR)), ir])
    ir /= np.sqrt(np.sum(ir ** 2))
    w = fftconvolve(x, ir)[:len(x)]
    return (1 - mix) * x + mix * w * 0.9

# ---------- instruments ----------
def oud(f, dur=1.2, bright=0.55, g=1.0):
    n = int(dur * SR)
    out = np.zeros(n)
    for det in (-1.5, 1.5):  # double course
        ff = f * 2 ** (det / 1200)
        L = SR / ff
        Li = int(L)
        frac = L - Li
        exc = rng.uniform(-1, 1, Li + 2)
        exc = lp(exc, 1500 + 5000 * bright, 1)
        x = np.zeros(n)
        x[:Li + 2] = exc[:min(Li + 2, n)]
        damp = 0.996 - (1 - bright) * 0.004
        a = np.zeros(Li + 3)
        a[0] = 1
        a[Li] = -0.5 * damp * (1 - frac)
        a[Li + 1] = -0.5 * damp
        a[Li + 2] = -0.5 * damp * frac
        out += lfilter([1.0], a, x)
    body = bp(out, 90, 400) * 0.6 + bp(out, 400, 3500) * 0.9 + hp(out, 3500) * 0.25
    pick = bp(rng.standard_normal(int(0.006 * SR)), 2000, 7000) * 0.25
    body[:len(pick)] += pick
    env = np.minimum(1, np.arange(n) / (0.002 * SR))
    return g * body * env / (np.max(np.abs(body)) + 1e-9)

def ney(f, dur, g=1.0, slide_from=None, vib=0.6):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f0 = np.full(n, f)
    if slide_from:
        k = np.minimum(1, t / 0.18)
        f0 = slide_from + (f - slide_from) * (1 - (1 - k) ** 2)
    vibr = 1 + 0.006 * vib * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t / 0.5)
    ph = 2 * np.pi * np.cumsum(f0 * vibr) / SR
    tone = (np.sin(ph) + 0.32 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)
            + 0.05 * np.sin(4 * ph))
    breath = rng.standard_normal(n)
    breath = bp(breath, f * 0.9, f * 4.5) * 1.3 + hp(breath, 3000) * 0.03
    amp = 1 + 0.08 * lp(rng.standard_normal(n), 3)
    att = np.minimum(1, t / 0.12) ** 1.5
    rel = np.minimum(1, (dur - t) / 0.25).clip(0)
    x = (tone * 0.85 + breath * 0.16) * amp * att * rel
    return g * lp(x, 4200) / 1.3

def doum(g=1.0):
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    f = 70 + 55 * np.exp(-t / 0.03)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.16)
    x += bp(rng.standard_normal(n), 100, 900) * np.exp(-t / 0.01) * 0.4
    return g * x

def tek(g=1.0, soft=False):
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    x = bp(rng.standard_normal(n), 2500, 8000) * np.exp(-t / (0.012 if not soft else 0.008))
    x += np.sin(2 * np.pi * 820 * t) * np.exp(-t / 0.03) * 0.35
    return g * x * (0.55 if soft else 1.0)

def riq(g=1.0):
    n = int(0.25 * SR)
    t = np.arange(n) / SR
    x = hp(rng.standard_normal(n), 6000) * np.exp(-t / 0.06)
    return g * x * 0.35

def drone(dur, g=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f, a in ((D3 / 2, 1.0), (D3 * 0.75, 0.55), (D3, 0.35)):
        for d in (-0.3, 0.3):
            ph = 2 * np.pi * f * (1 + d / 1200) * t
            x += a * sum(np.sin(k * ph) / k ** 1.4 for k in range(1, 9))
    x = lp(x, 1400)
    sw = 1 + 0.15 * np.sin(2 * np.pi * 0.07 * t)
    env = np.minimum(1, t / 4) * np.minimum(1, (dur - t) / 3).clip(0)
    return g * x * sw * env / np.max(np.abs(x))

# ---------- rhythm ----------
def maqsum(b, start, end, bpm, g=1.0, sparse=False):
    """Maqsum: D T - T D - T - (eighths)."""
    e = 60 / bpm / 2
    pat = ['D', 'T', '', 't', 'D', '', 'T', 'r'] if not sparse else ['D', '', '', '', 'D', '', 'T', '']
    t = start
    k = 0
    while t < end:
        s = pat[k % 8]
        hum = rng.normal(0, 0.006)
        if s == 'D': add(b, doum(), t + hum, g)
        elif s == 'T': add(b, tek(), t + hum, g * 0.8)
        elif s == 't': add(b, tek(soft=True), t + hum, g * 0.8)
        elif s == 'r': add(b, riq(), t + hum, g * 0.6)
        t += e
        k += 1

# ---------- melodies (degree, beats) ----------
TAQSIM = [  # slow, free ney phrases: (degree, seconds, slide_from_degree)
    (0, 3.0, None), (1, 1.2, 0), (2, 2.2, None), (1, 1.0, None), (0, 3.2, 1),
    (None, 1.2, None),
    (2, 1.4, None), (3, 1.2, None), (4, 3.0, 3), (3, 1.0, None), (2, 1.2, None), (1, 1.4, 2), (0, 3.4, None),
    (None, 1.0, None),
    (4, 1.6, None), (5, 1.2, None), (6, 1.0, None), (7, 3.2, 6), (6, 1.0, None), (5, 1.4, None), (4, 3.0, None),
    (None, 1.0, None),
    (3, 1.2, None), (2, 1.2, None), (1, 1.6, 2), (0, 5.0, None),
]

OUD_LINE = [  # (degree, eighths)
    (0, 2), (1, 1), (2, 1), (3, 2), (2, 2), (4, 3), (3, 1), (2, 2), (1, 2), (0, 4),
    (2, 1), (3, 1), (4, 2), (5, 1), (4, 1), (3, 2), (2, 2), (1, 1), (2, 1), (0, 4),
    (4, 2), (5, 1), (6, 1), (7, 4), (6, 1), (5, 1), (4, 2), (3, 2), (2, 2), (1, 2), (0, 6),
]

def play_taqsim(b, start, g=1.0, octave=1):
    t = start
    while t < DUR - 4:
        for deg, d, sl in TAQSIM:
            if deg is not None:
                f = hz(deg) * 2 ** (octave - 1) * 2
                sf_ = hz(sl) * 2 ** (octave - 1) * 2 if sl is not None else None
                add(b, ney(f, d + 0.15, slide_from=sf_), t, g)
            t += d
            if t >= DUR - 4:
                break

def play_oud(b, start, end, bpm, g=1.0, octave=0):
    e = 60 / bpm / 2
    t = start
    while t < end:
        for deg, n8 in OUD_LINE:
            if t >= end:
                break
            f = hz(deg) * 2 ** octave
            add(b, oud(f, dur=max(0.5, n8 * e * 1.6)), t, g)
            if n8 >= 3:  # tremolo on long notes
                for k in range(1, n8 * 2):
                    add(b, oud(f, dur=0.35, bright=0.4), t + k * e / 2, g * 0.45)
            t += n8 * e

def master(x, path):
    x = hp(x, 35)
    x = x / (np.max(np.abs(x)) + 1e-9) * 0.89
    sf.write(path, x[:int(SR * DUR)].astype(np.float32), SR)
    print('wrote', path)

if __name__ == '__main__':
    # A: Ney taqsim over drone, sparse frame drum (mystic, slow)
    b = buf()
    add(b, drone(DUR), 0, 0.30)
    play_taqsim(b, 1.5, 0.55)
    maqsum(b, 8.0, DUR - 3, 72, 0.35, sparse=True)
    master(reverb(b, 3.2, 0.38), 'A_ney_taksim.wav')

    # B: Oud melody + darbuka maqsum (folk, moving)
    b = buf()
    add(b, drone(DUR), 0, 0.16)
    maqsum(b, 2.0, DUR - 2, 92, 0.45)
    play_oud(b, 0.0, DUR - 2.5, 92, 0.55)
    master(reverb(b, 2.0, 0.24), 'B_ud_darbuka.wav')

    # C: Oud + ney together, light percussion (cinematic)
    b = buf()
    add(b, drone(DUR), 0, 0.22)
    play_oud(b, 0.5, DUR - 3, 80, 0.38, octave=-1)
    play_taqsim(b, 6.0, 0.4)
    maqsum(b, 12.0, DUR - 3, 80, 0.3, sparse=True)
    master(reverb(b, 2.8, 0.33), 'C_ud_ney.wav')
