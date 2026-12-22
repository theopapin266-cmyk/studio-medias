import numpy as np, wave, glob, difflib, re, subprocess
from faster_whisper import WhisperModel
from script import PARTS
M = WhisperModel('small', device='cpu', compute_type='int8')
norm = lambda s: re.sub(r"[^a-zàâçéèêëîïôûùüÿœ' ]", ' ', s.lower()).split()
import sys
for p, sents in [(int(x), PARTS[int(x)]) for x in sys.argv[1].split(',')]:
    for i, (sp, cap, sc) in enumerate(sents):
        f = f'cbv/{p}_{i:02d}.wav'
        a = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ar', '16000', '-ac', '1', '-f', 's16le', '-'], capture_output=True).stdout
        a = np.frombuffer(a, np.int16).astype(np.float32) / 32768
        s, _ = M.transcribe(a, language='fr')
        txt = ' '.join(x.text for x in s)
        r = difflib.SequenceMatcher(None, norm(cap), norm(txt)).ratio()
        flag = '  <<<' if r < 0.8 else ''
        print(p, i, round(r, 2), round(len(a) / 16000, 1), txt[:110] + flag)
