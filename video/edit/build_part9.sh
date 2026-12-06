#!/bin/bash
# Rebuild Part 6 ("Fillar hujumi"). Stages as in build_part1.sh: prep, audio, render, final.
# Mix differs from Part 1 on the user's request ("jarangdorroq"): louder (-14 LUFS), presence lift on the voice, less music bass.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p out exports
STAGE="${1:-all}"
CHROME="${CHROME:-/opt/pw-browsers/chromium}"
total() { python3 -c "import json;print(json.load(open('src/edit_p9.json'))['end'])"; }
ENC=(-c:v libx264 -crf 21 -preset slow -maxrate 5000k -bufsize 10M -pix_fmt yuv420p -c:a copy -movflags +faststart)

if [[ $STAGE == all || $STAGE == prep ]]; then
  python3 edit/edit_p9.py
  python3 edit/sfx_p9.py
  python3 edit/make_ir.py out/ir.wav
fi

if [[ $STAGE == all || $STAGE == audio ]]; then
  # v3 (2026-12-06): broadcast voice matched to the reference (@historyofuzb): warmer low end, softer highs, firm compression,
  # NO reverb/echo. Under it: Veo's own sound (ducked) and a very low ambient bed (no melody). Click + bell on the subscribe card.
  T=$(total)
  ffmpeg -v error -y -i public/voice9/voice_p9.wav -i edit/music_p9.wav -i edit/sfx_p9.wav -i edit/veo9.wav -filter_complex "
    [0:a]aresample=44100,highpass=f=70,equalizer=f=220:t=q:w=1.0:g=-4.5,equalizer=f=2600:t=h:w=2000:g=-6,equalizer=f=5500:t=h:w=4000:g=-5,lowpass=f=11000,deesser=i=0.4,acompressor=threshold=0.05:ratio=5:attack=5:release=120:makeup=3,apad=whole_dur=$T,asplit=3[v][k1][k2];
    [3:a]aresample=44100,highpass=f=40,volume=0.85,apad=whole_dur=$T[vo0];[vo0][k1]sidechaincompress=threshold=0.04:ratio=3:attack=25:release=600:makeup=1[veo];
    [1:a]aresample=44100,lowpass=f=140,volume=0.3,apad=whole_dur=$T[b0];[b0][k2]sidechaincompress=threshold=0.04:ratio=2:attack=60:release=900:makeup=1[bed];
    [2:a]aresample=44100,volume=0.45[s];
    [v][veo][bed][s]amix=inputs=4:normalize=0:duration=longest,atrim=0:$T,afade=t=out:st=$(python3 -c "print($T-2.0)"):d=2.0,loudnorm=I=-14:TP=-1.0:LRA=9,alimiter=limit=0.89:level=false" \
    -ac 2 -ar 44100 -c:a aac -b:a 192k out/audio_p9.m4a
fi

if [[ $STAGE == all || $STAGE == render ]]; then
  npx remotion render src/index.ts Part9 out/video_p9_raw.mp4 --browser-executable="$CHROME" --concurrency=3 --timeout=120000 --crf=14 --codec=h264 --muted
fi

if [[ $STAGE == all || $STAGE == final ]]; then
  T="${LIMIT:-$(total)}"
  # the corner logo fades out smoothly before the subscribe card (that card shows the channel avatar itself)
  LF=$(python3 -c "import json;e=json.load(open('src/edit_p9.json'));s=[o['t0'] for o in e['over'] if o['k']=='subend'];print(round((s[0] if s else e['end'])-0.9,2))")
  ffmpeg -v error -y -i out/video_p9_raw.mp4 -i out/audio_p9.m4a -vf "noise=alls=4:allf=t" -t "$T" "${ENC[@]}" exports/part9_elchi_va_toy_1080p_logosiz.mp4
  ffmpeg -v error -y -i out/video_p9_raw.mp4 -i out/audio_p9.m4a -loop 1 -framerate 30 -i instagram/logo_rotating.png -loop 1 -framerate 30 -i instagram/logo_static.png -filter_complex "
    [2:v]format=rgba,rotate=a=0.45*t:c=none:ow=iw:oh=ih,scale=170:170,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='alpha(X,Y)*(0.72+0.28*sin(2*PI*T/2.6))',fade=t=out:st=$LF:d=0.7:alpha=1[a];
    [3:v]format=rgba,scale=170:170,fade=t=out:st=$LF:d=0.7:alpha=1[b];
    [0:v][b]overlay=W-w-34:150:shortest=1[v1];[v1][a]overlay=W-w-34:150:shortest=1,noise=alls=4:allf=t[vo]" \
    -map "[vo]" -map 1:a -t "$T" "${ENC[@]}" exports/part9_elchi_va_toy_1080p.mp4
fi
echo "done: $STAGE"
