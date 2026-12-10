# Pacing: add pauses at sentence ends (0.45 s) and commas (0.18 s), slow 10%, master to mp3.
import sys, whisper, subprocess, numpy as np, soundfile as sf
src, dst = sys.argv[1], sys.argv[2]
asr = whisper.load_model('small')
x, sr = sf.read(src)
ws = [w for s in asr.transcribe(src, language='tr', fp16=False, word_timestamps=True)['segments'] for w in s['words']]
out, prev = [], 0
for a, b in zip(ws, ws[1:]):
    t = a['word'].strip(); g = 0.45 if t.endswith(('.', '?', '!', ':')) else 0.18 if t.endswith(',') else 0
    if g:
        i = int((a['end'] + b['start']) / 2 * sr); out += [x[prev:i], np.zeros(int(g * sr))]; prev = i
out.append(x[prev:]); sf.write(src + '.p.wav', np.concatenate(out), sr)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src + '.p.wav', '-af',
  'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,atempo=0.9,adelay=600:all=1,apad=pad_dur=0.8,highpass=f=60,acompressor=threshold=-20dB:ratio=2:attack=10:release=150,loudnorm=I=-16:TP=-1.5:LRA=8',
  '-ar', '48000', '-c:a', 'libmp3lame', '-b:a', '256k', dst], check=True)
