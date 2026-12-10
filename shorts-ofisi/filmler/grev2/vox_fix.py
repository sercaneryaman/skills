import json, sys, os, soundfile as sf, torch
from voxcpm import VoxCPM
P = '/home/user/shorts-ofisi/filmler/grev2'; S = '/home/user/shorts-ofisi/ses'
m = VoxCPM.from_pretrained('openbmb/VoxCPM2', load_denoiser=False, optimize=False, device='cpu'); sr = m.tts_model.sample_rate
L = json.load(open(P + '/lines.json'))
JOBS = [(4, range(0, 6)), (10, range(4, 8))]
for i, ks in JOBS:
    for k in ks:
        out = f'{P}/voice/l{i:02d}_{k}.wav'
        if os.path.exists(out): continue
        ref = S + '/vc_hedef.wav' if k % 3 != 2 else P + '/ref/grev_a.wav'
        torch.manual_seed(53 * i + 1019 * k)
        w = m.generate(text=L[i - 1]['say'], reference_wav_path=ref, cfg_value=2.0 if k % 2 == 0 else 2.3, inference_timesteps=14)
        sf.write(out, w, sr); print('ok', i, k, flush=True)
print('VOX_DONE', flush=True)
