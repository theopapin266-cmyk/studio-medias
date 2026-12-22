"""Fabrique un épisode de Kiwan (Windows, Mac ou Linux).
Usage :  python fabriquer.py 5 Le_titre   ->  a_valider/Kiwan_Episode_05_Le_titre.mp4"""
import os, sys, subprocess
ICI = os.path.dirname(os.path.abspath(__file__)); os.chdir(ICI)
RACINE = os.path.abspath(os.path.join(ICI, '..', '..'))
FF = os.path.join(RACINE, 'outils', 'ffmpeg', 'bin')
if os.path.isdir(FF): os.environ['PATH'] = FF + os.pathsep + os.environ['PATH']
N = sys.argv[1]; NOM = sys.argv[2] if len(sys.argv) > 2 else 'episode'
py = sys.executable
def run(*a): print('>', ' '.join(a), flush=True); subprocess.run(a, check=True)
run(py, 'gen.py', N)                                   # voix Chatterbox (~1 min par phrase)
r = subprocess.run([py, 'verifier.py', N], capture_output=True, text=True); print(r.stdout)
open(f'verif_{N}.txt', 'w', encoding='utf-8').write(r.stdout)   # lignes '<<<' : supprimer cbv/N_XX.wav et relancer avec SEED=autre
run(py, 'build_timing.py', 'cbv', N, '0.22', '1.12')
run(py, 'audio.py', N)
run(py, 'render.py', 'video', N)
out = os.path.join(RACINE, 'a_valider', f'Kiwan_Episode_{int(N):02d}_{NOM}.mp4')
run('ffmpeg', '-v', 'error', '-y', '-i', f'part{N}_v.mp4', '-i', f'mix_{N}.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
    '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out)
print('OK ->', out)
