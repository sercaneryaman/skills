#!/usr/bin/env bash
# One-time setup: venv (numpy>=2 over system torch), Resemble Enhance source + weights, DNSMOS.
set -euo pipefail
C=${SESLENDIRME_CACHE:-$HOME/.cache/seslendirme-temizle}; mkdir -p "$C"; cd "$C"
[ -x venv/bin/python ] || python3 -m venv --system-site-packages venv
venv/bin/pip install -q "numpy>=2,<2.3" matplotlib celluloid ptflops resampy tabulate speechmos onnxruntime librosa soundfile huggingface_hub omegaconf rich "torch==2.6.0" "torchaudio==2.6.0"
if [ ! -d re_src/resemble_enhance ]; then
  rm -rf re_pkg re_src; venv/bin/pip download -q resemble-enhance==0.0.1 --no-deps -d re_pkg
  mkdir re_src && (cd re_src && python3 -m zipfile -e ../re_pkg/resemble_enhance-0.0.1-py3-none-any.whl .)
fi
# deepspeed is only needed for training: stub it for inference
S=re_src/stub/deepspeed; mkdir -p $S/runtime
printf 'class DeepSpeedConfig:\n    def __init__(self,*a,**k): pass\ndef init_distributed(*a,**k): pass\ndef initialize(*a,**k): raise RuntimeError("stub")\n' > $S/__init__.py
printf 'def get_accelerator():\n    raise RuntimeError("stub")\n' > $S/accelerator.py
: > $S/runtime/__init__.py; echo 'class DeepSpeedEngine: pass' > $S/runtime/engine.py; echo 'def clip_grad_norm_(*a,**k): pass' > $S/runtime/utils.py
if [ ! -f re_src/model_repo/enhancer_stage2/ds/G/default/mp_rank_00_model_states.pt ]; then
  # xet CAS host may be blocked by the proxy: force the plain LFS path
  HF_HUB_DISABLE_XET=1 venv/bin/python -c "from huggingface_hub import snapshot_download; snapshot_download('ResembleAI/resemble-enhance', allow_patterns=['enhancer_stage2/*'], local_dir='re_src/model_repo')"
fi
echo "hazır: $C"
