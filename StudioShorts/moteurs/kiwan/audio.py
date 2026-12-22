import json, wave, numpy as np
from scipy.signal import butter, lfilter
SR = 44100
timing = json.load(open('timing.json'))
loop = np.load('music_loop.npy').astype(np.float64)
def lp(x, f, o=1):
    b, a = butter(o, f / (SR / 2)); return lfilter(b, a, x)
import sys
for p in [int(x) for x in sys.argv[1].split(',')]:
    T = timing[str(p)]['total']; n = int(T * SR)
    off = int(SR * (11.4 * (p - 1) % 45))
    mus = np.tile(loop, 4)[off:off + n]
    mus[:int(SR * 0.6)] *= np.linspace(0, 1, int(SR * 0.6))
    mus[-int(SR * 1.2):] *= np.linspace(1, 0, int(SR * 1.2))
    v = np.frombuffer(wave.open(f'voice_{p}.wav').readframes(10 ** 9), np.int16).astype(np.float64) / 32768
    v = np.pad(v, (0, max(0, n - len(v))))[:n]
    vr = np.sqrt(np.mean(v[np.abs(v) > 0.02] ** 2))
    mus = mus / np.sqrt(np.mean(mus ** 2)) * vr * 10 ** (-13 / 20)
    env = lp(np.abs(v), 3)
    duck = 1 - 0.35 * np.clip(env / (0.3 * vr), 0, 1)
    mix = v + mus * duck
    mix /= max(1.0, np.max(np.abs(mix)) / 0.97)
    st = np.stack([mix, mix], 1)
    with wave.open(f'mix_{p}.wav', 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
    print(p, 'mixed', round(T, 1))
