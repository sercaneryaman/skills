#!/bin/sh
set -e
P=/home/user/shorts-ofisi/filmler/grev2; cd $P
until grep -q VOX_DONE vox_fix.log; do timeout 30 tail -f /dev/null || true; done
python3 pick.py > pick.log 2>&1
ffmpeg -v error -y -i ses/voice_raw.wav -af "highpass=f=70,equalizer=f=250:t=q:w=1.2:g=-1.5,equalizer=f=3200:t=q:w=1.4:g=1.2,deesser=i=0.25,acompressor=threshold=-20dB:ratio=2:attack=10:release=150:makeup=1.3" -ar 48000 -ac 1 ses/voice.wav
python3 align.py > align.log 2>&1
python3 build.py > build.log 2>&1
python3 audio.py > audio.log 2>&1
echo PREP_DONE
cd proj && hyperframes render . -o ../raw.mp4 -q delivery --quiet > ../render.log 2>&1
cd .. && ffmpeg -v error -y -i raw.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=9 -c:a aac -b:a 256k -ar 48000 -ac 2 -movflags +faststart ../../videolar/07_grev_v2.mp4
echo CHAIN_DONE
