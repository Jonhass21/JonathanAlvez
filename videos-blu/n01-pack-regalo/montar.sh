#!/bin/bash
# frames/ + voz/voz.mp3 + musica.wav -> MP4 (1080x1920, 30 fps, 25 s). La voz entra 0,3 s tarde; música ~ -18 dB bajo la voz.
set -e; cd "$(dirname "$0")"
OUT=lumen-blu_N1_pack-regalo.mp4; D=25.0
python3 musica.py musica.wav >/dev/null
FC='[1:a]adelay=300|300,loudnorm=I=-15:TP=-2,apad=whole_dur=25,atrim=0:25,asplit=2[v][vk];[2:a]volume=0.42[m];[m][vk]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350:makeup=1[md];[v][md]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.93[a]'
ffmpeg -loglevel error -y -framerate 30 -i frames/f%05d.jpg -i voz/voz.mp3 -i musica.wav -filter_complex "$FC" -map 0:v -map "[a]" -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $D $OUT
echo "listo: $OUT"
