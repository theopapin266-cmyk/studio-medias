import sys, subprocess
from videos import VIDEOS
from kit import render
from audio import make
k = int(sys.argv[1]); v = VIDEOS[k]
make(v['T'], v['drop'], v['sfx'](), f'a{k}.wav')
render(v['fn'], v['T'], f'v{k}.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'v{k}.mp4', '-i', f'a{k}.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', v['name'] + '.mp4'], check=True)
print('ok', v['name'])
