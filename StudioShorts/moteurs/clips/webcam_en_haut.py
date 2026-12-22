import json, re, subprocess, os, sys
import numpy as np
SRC = np.load('srccap.npy')
def has_src(t0, t1):
    i0, i1 = max(0, int(t0 * 2) - 1), int(t1 * 2) + 2
    return SRC[i0:i1].any()
T = json.load(open('transcript.json'))
segs = T['segs']
DUR = 1554.2
# choose cut points near every 60 s at a gap between segments
ends = [s['end'] for s in segs]
starts = [s['start'] for s in segs]
cuts = [0.0]
while DUR - cuts[-1] > 75:
    target = cuts[-1] + 60
    cands = [(abs(e - target), e) for i, e in enumerate(ends) if 48 <= e - cuts[-1] <= 66]
    cut = min(cands)[1] + 0.15 if cands else target
    cuts.append(cut)
cuts.append(DUR)
clips = list(zip(cuts[:-1], cuts[1:]))
print(len(clips), [round(b - a) for a, b in clips])

def ass_time(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'

HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: W,Anton,130,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,0,0,0,0,100,100,1,0,1,9,3,5,40,40,0

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def make_ass(a, b, path):
    words = [w for s in segs for w in s['words'] if a <= w['s'] < b]
    lines = []
    # group into chunks of up to 3 words / 14 chars
    chunks, cur = [], []
    for w in words:
        txt = w['w'].strip()
        if not txt: continue
        cur.append((w['s'], w['e'], txt))
        if len(cur) >= 3 or len(' '.join(c[2] for c in cur)) > 14 or re.search(r'[.!?,]$', txt):
            chunks.append(cur); cur = []
    if cur: chunks.append(cur)
    for i, c in enumerate(chunks):
        if has_src(c[0][0], c[-1][1]): continue
        s = c[0][0] - a
        e = min(c[-1][1] + 0.25, (chunks[i + 1][0][0] - a) if i + 1 < len(chunks) else b - a)
        txt = ' '.join(x[2] for x in c).upper()
        txt = re.sub(r'[{}\\]', '', txt)
        lines.append(f'Dialogue: 0,{ass_time(s)},{ass_time(e)},W,,0,0,0,,{{\\pos(540,760)\\fscx115\\fscy115\\t(0,90,\\fscx100\\fscy100)}}{txt}')
    open(path, 'w').write(HEAD + '\n'.join(lines) + '\n')

LAY = ("[0:v]split=2[a][b];[a]crop=148:104:6:22,scale=1080:760:flags=lanczos[top];"
       "[b]crop=335:360:153:0,scale=1080:1160:flags=lanczos[bot];[top][bot]vstack,ass={ass}:fontsdir=../../outils[v]")
os.makedirs('out', exist_ok=True)
only = [int(x) for x in sys.argv[1:]] or range(1, len(clips) + 1)
for n in only:
    a, b = clips[n - 1]
    ass = f'out/p{n:02d}.ass'; make_ass(a, b, ass)
    out = f'out/Roblox_1_Seul_Tir_Partie_{n:02d}.mp4'
    if os.path.exists(out): continue
    tmp = out + '.tmp.mp4'
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', 'src.mp4',
                        '-filter_complex', LAY.format(ass=ass), '-map', '[v]', '-map', '0:a',
                        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-r', '30', '-c:a', 'aac', '-b:a', '160k',
                        '-movflags', '+faststart', tmp])
    if r.returncode == 0:
        os.replace(tmp, out); print('ok', n, round(b - a, 1), flush=True)
