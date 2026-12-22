import numpy as np, wave, sys
from scipy.signal import butter, lfilter
from kit import BPM, BEAT
SR = 44100
rng = np.random.default_rng(9)
def flt(x, f, kind='low', o=2):
    b, a = butter(o, np.array(f) / (SR / 2), btype=kind); return lfilter(b, a, x)
def put(buf, sig, t):
    i = int(t * SR)
    if i >= len(buf): return
    n = min(len(sig), len(buf) - i); buf[i:i + n] += sig[:n]
def env(n, dec): return np.exp(-np.arange(n) / SR * dec)

def kick():
    n = int(0.35 * SR); t = np.arange(n) / SR
    f = 50 + 120 * np.exp(-t * 40)
    return np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 7) * 2.5) * 0.8
def clap():
    n = int(0.25 * SR); s = flt(rng.standard_normal(n), [900, 4000], 'band') * env(n, 18)
    return s / np.max(np.abs(s)) * 0.5
def hat(open_=False):
    n = int((0.12 if open_ else 0.04) * SR); s = flt(rng.standard_normal(n), 7000, 'high') * env(n, 25 if open_ else 90)
    return s * 0.22
def cowbell(f, d=0.22):
    n = int(d * SR); t = np.arange(n) / SR
    s = np.sign(np.sin(2 * np.pi * f * t)) + np.sign(np.sin(2 * np.pi * f * 1.48 * t))
    s = flt(s, [f * 0.8, f * 4], 'band') * env(n, 14)
    return s / np.max(np.abs(s)) * 0.32
def bass808(f, d):
    n = int(d * SR); t = np.arange(n) / SR
    ff = f * (1 + 0.6 * np.exp(-t * 30))
    s = np.sin(2 * np.pi * np.cumsum(ff) / SR) * np.minimum(1, (d - t) / 0.05) * env(n, 1.2)
    return np.tanh(s * 2.2) * 0.55
def tick():
    n = int(0.05 * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * 1800 * t) * env(n, 80) * 0.35
def thud():
    n = int(0.5 * SR); t = np.arange(n) / SR
    return np.tanh(np.sin(2 * np.pi * (45 + 60 * np.exp(-t * 20)) * t) * env(n, 6) * 3) * 0.7 + flt(rng.standard_normal(n), 800) * env(n, 20) * 0.6
def poof():
    n = int(0.3 * SR); s = flt(rng.standard_normal(n), [500, 3000], 'band') * env(n, 12)
    return s / np.max(np.abs(s)) * 0.35
def whoosh():
    n = int(0.6 * SR); t = np.arange(n) / SR
    s = rng.standard_normal(n) * np.sin(np.pi * t / 0.6) ** 2
    return flt(s, [400, 5000], 'band') * 0.5
def ring():
    n = int(2 * BEAT * SR); t = np.arange(n) / SR
    s = np.sign(np.sin(2 * np.pi * 2200 * t)) * (np.sin(2 * np.pi * 14 * t) > 0) * 0.12
    return flt(s, 6000) * np.minimum(1, (2 * BEAT - t) / 0.02)

def note(m): return 440 * 2 ** ((m - 69) / 12)
# F# minor phonk riff (16 steps of 1/8)
RIFF = [78, None, 78, 81, None, 78, 76, None, 74, None, 74, 76, None, 74, 73, None]
BASS = [42, 42, 38, 40]  # per bar roots

def make(T, drop, events, out):
    n = int(T * SR); m = np.zeros(n + SR)
    steps = int(T / (BEAT / 2)) + 1
    for k in range(steps):
        t = k * BEAT / 2
        step = k % 16
        bar = k // 8
        r = RIFF[step]
        if r: put(m, cowbell(note(r)) * (0.75 if t < drop else 1.0), t)
        if t >= drop - 0.0:
            if step % 8 in (0, 3): put(m, kick(), t)
            if step % 8 == 4: put(m, clap(), t)
            if step % 8 == 0: put(m, bass808(note(BASS[bar % 4]), BEAT * 1.4), t)
            put(m, hat(), t)
            if step % 4 == 3:
                put(m, hat(), t + BEAT / 4)
        else:
            if k % 2 == 0: put(m, hat() * 0.6, t)
            if step % 8 == 4 and t > drop - 4 * BEAT: put(m, clap() * 0.6, t)
    # pre-drop filter sweep: low-pass the intro
    i = int(drop * SR)
    m[:i] = flt(m[:i], 2500)
    sfx = np.zeros_like(m)
    lib = dict(tick=tick, thud=thud, poof=poof, whoosh=whoosh, ring=ring)
    for kind, t in events:
        put(sfx, lib[kind](), t)
    mix = m * 0.8 + sfx
    mix = mix[:n]
    fo = int(0.6 * SR); mix[-fo:] *= np.linspace(1, 0, fo)
    mix = np.tanh(mix * 1.1) / np.tanh(1.1)
    mix /= np.max(np.abs(mix)) / 0.95
    st = np.stack([mix, mix], 1)
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
