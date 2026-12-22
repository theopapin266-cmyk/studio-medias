import json, subprocess, sys, os
cuts = json.load(open('cuts.json')); N = len(cuts)
F = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../outils/Anton-Regular.ttf')).replace('\\', '/').replace(':', '\\:')
def vf(n):
    return (
        "[0:v]split=2[a][b];"
        "[a]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.25[bg];"
        "[b]scale=1080:-2[fg];"
        "[bg][fg]overlay=0:(H-h)/2,"
        f"drawtext=fontfile={F}:text='ON RÉAGIT AUX':fontsize=100:fontcolor=white:borderw=8:bordercolor=black:x=(w-tw)/2:y=330,"
        f"drawtext=fontfile={F}:text='PIRES IDIOTS':fontsize=118:fontcolor=0xFFD36B:borderw=8:bordercolor=black:x=(w-tw)/2:y=445,"
        f"drawbox=x=(iw-380)/2:y=1360:w=380:h=110:color=0xE53935@1:t=fill,"
        f"drawtext=fontfile={F}:text='PARTIE {n}/{N}':fontsize=76:fontcolor=white:x=(w-tw)/2:y=1372,"
        f"drawtext=fontfile={F}:text='Vidéo originale \\: Laink et Terracid':fontsize=40:fontcolor=white@0.85:x=(w-tw)/2:y=1505,"
        "format=yuv420p[v]")
only = [int(x) for x in sys.argv[1:]] or range(1, N + 1)
for n in only:
    a, b = cuts[n - 1]
    out = f'out/On_reagit_aux_pires_idiots_Partie_{n}.mp4'
    tmp = out + '.tmp.mp4'
    r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.2f}', '-t', f'{b - a:.2f}', '-i', 'src.mp4', '-filter_complex', vf(n),
                        '-map', '[v]', '-map', '0:a', '-r', '30', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21',
                        '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', tmp])
    if r.returncode == 0:
        os.replace(tmp, out); print('ok', n, flush=True)
