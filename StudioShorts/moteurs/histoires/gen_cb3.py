import os, torch, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
from script import PARTS
m = ChatterboxMultilingualTTS.from_pretrained(device='cpu')
for p, sents in [(2, PARTS[2]), (3, PARTS[3])]:
    for i, (sp, cap, sc) in enumerate(sents):
        out = f'cbv2/{p}_{i:02d}.wav'
        if os.path.exists(out): continue
        torch.manual_seed(77 + i)
        w = m.generate(sp, language_id='fr', audio_prompt_path='ref_tom.wav', exaggeration=0.9, cfg_weight=0.3)
        ta.save(out + '.tmp.wav', w, m.sr); os.replace(out + '.tmp.wav', out)
        print('done', out, flush=True)
