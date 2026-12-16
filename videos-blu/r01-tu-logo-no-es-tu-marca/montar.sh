#!/bin/bash
# frames/ + voz/voz.mp3 + musica.wav -> MP4. La voz entra 0,15 s tarde para caer en el beat; música ~ -18 dB bajo la voz.
set -e; cd "$(dirname "$0")"
OUT=lumen-blu_R1_tu-logo-no-es-tu-marca.mp4; D=29.032
[ -f musica.wav ] || python3 musica.py musica.wav
FC='[1:a]adelay=150|150,loudnorm=I=-15:TP=-2,apad=whole_dur=29.032,atrim=0:29.032,asplit=2[v][vk];[2:a]volume=0.42[m];[m][vk]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350:makeup=1[md];[v][md]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.93[a]'
ffmpeg -loglevel error -y -framerate 30 -i frames/f%05d.jpg -i voz/voz.mp3 -i musica.wav -filter_complex "$FC" -map 0:v -map "[a]" -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $D $OUT
echo "listo: $OUT"
