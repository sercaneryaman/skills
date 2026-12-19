"""Resemble Enhance (denoise + studio timbre). Usage: iyilestir.py giris.wav cikis.wav [bas_sn bit_sn]
Runs on CPU, ~7x slower than real time. Keeps the source timeline (output 44.1 kHz, same length)."""
import sys, os, pathlib, torch, soundfile as sf
C = pathlib.Path(os.environ.get('SESLENDIRME_CACHE', pathlib.Path.home() / '.cache/seslendirme-temizle'))
sys.path[:0] = [str(C / 're_src/stub'), str(C / 're_src')]
from resemble_enhance.enhancer.inference import enhance
torch.set_num_threads(os.cpu_count() or 4)
src, out = sys.argv[1], sys.argv[2]
y, sr = sf.read(src)
if y.ndim > 1: y = y.mean(1)
if len(sys.argv) > 4: y = y[int(float(sys.argv[3]) * sr):int(float(sys.argv[4]) * sr)]
w, nsr = enhance(torch.tensor(y, dtype=torch.float32), sr, 'cpu', nfe=64, solver='midpoint', lambd=0.9, tau=0.5,
                 run_dir=C / 're_src/model_repo/enhancer_stage2')
sf.write(out, w.cpu().numpy(), nsr); print('ok', nsr, round(len(w) / nsr, 2))
