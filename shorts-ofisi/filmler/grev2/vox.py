# 4 takes per line: 2 with her own strike-video reading (same register), 2 with the main voice profile reference.
import json, sys, os, soundfile as sf, torch
from voxcpm import VoxCPM
P = sys.argv[1]; S = '/home/user/shorts-ofisi/ses'
m = VoxCPM.from_pretrained('openbmb/VoxCPM2', load_denoiser=False, optimize=False, device='cpu'); sr = m.tts_model.sample_rate
REFS = [P + '/ref/grev_a.wav', S + '/vc_hedef.wav']
for i, l in enumerate(json.load(open(P + '/lines.json')), 1):
    for k in range(4):
        out = f'{P}/voice/l{i:02d}_{k}.wav'
        if os.path.exists(out): continue
        torch.manual_seed(41 * i + 1013 * k)
        w = m.generate(text=l['say'], reference_wav_path=REFS[k // 2], cfg_value=2.0 if k % 2 == 0 else 2.4, inference_timesteps=14)
        sf.write(out, w, sr); print('ok', i, k, flush=True)
print('VOX_DONE', flush=True)
