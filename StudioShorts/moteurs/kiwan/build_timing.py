import json, wave, numpy as np, glob
from scipy.signal import resample_poly
from script import PARTS
import sys, subprocess
SR = 44100
DIR = sys.argv[1] if len(sys.argv) > 1 else 'cbv'
ONLY = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else None
GAP = float(sys.argv[3]) if len(sys.argv) > 3 else 0.22
SPEED = float(sys.argv[4]) if len(sys.argv) > 4 else 1.0
meta = json.load(open('timing.json'))
for p, sents in PARTS.items():
    if ONLY and p not in ONLY: continue
    out = [np.zeros(int(SR * 0.15))]; t = 0.15; info = []
    for i, (sp, cap, sc) in enumerate(sents):
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{DIR}/{p}_{i:02d}.wav', '-af', f'atempo={SPEED}', '-ar', str(SR), '-ac', '1',
                              '-f', 's16le', '-'], capture_output=True).stdout
        a = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
        thr = 0.02 * np.max(np.abs(a))
        nz = np.where(np.abs(a) > thr)[0]
        a = a[max(0, nz[0] - 400): nz[-1] + 2500]
        a[:200] *= np.linspace(0, 1, 200); a[-800:] *= np.linspace(1, 0, 800)
        d = len(a) / SR
        info.append(dict(cap=cap, scene=sc, start=t, speech=d))
        g = GAP + (0.15 if i == 0 else 0)
        out += [a, np.zeros(int(SR * g))]; t += d + g
    out.append(np.zeros(int(SR * 1.2))); t += 1.2
    full = np.concatenate(out); full = full / np.max(np.abs(full)) * 0.9
    with wave.open(f'voice_{p}.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((full * 32767).astype(np.int16).tobytes())
    for k, x in enumerate(info): x['end'] = info[k + 1]['start'] if k + 1 < len(info) else t
    meta[str(p)] = dict(total=t, sents=info); print(p, round(t, 1))
json.dump(meta, open('timing.json', 'w'), ensure_ascii=False, indent=1)
