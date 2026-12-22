import os, torch, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from script import PARTS
import sys
ONLY=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else None
os.makedirs('cbv', exist_ok=True)
m = ChatterboxMultilingualTTS.from_pretrained(device='cpu')
for p, sents in PARTS.items():
    if ONLY and p not in ONLY: continue
    for i, (sp, cap, sc) in enumerate(sents):
        out = f'cbv/{p}_{i:02d}.wav'
        if os.path.exists(out): continue
        torch.manual_seed(int(os.environ.get('SEED', 450)) + i)
        w = m.generate(sp, language_id='fr', audio_prompt_path='ref_tom.wav', exaggeration=0.9, cfg_weight=0.3)
        ta.save(out + '.tmp.wav', w, m.sr); os.replace(out + '.tmp.wav', out)
        print('done', out, flush=True)
