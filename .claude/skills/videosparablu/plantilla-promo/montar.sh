#!/bin/bash
# Uso: ./montar.sh            -> con voz (voz/voz.mp3, alineada a las escenas)
#      ./montar.sh sin-voz    -> solo música
set -e; cd "$(dirname "$0")"
OUT=lumen-blu_promo_v3.mp4; D=42.58
[ -f musica.wav ] || python3 musica.py musica.wav
if [ "$1" = "sin-voz" ]; then
  ffmpeg -loglevel error -y -framerate 30 -i frames/f%05d.jpg -i musica.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $D $OUT
else
  python3 alinear_voz.py voz/voz.mp3 voz_alineada.wav
  FC='[1:a]loudnorm=I=-15:TP=-2,apad=whole_dur=42.58,atrim=0:42.58,asplit=2[v][vk];[2:a]volume=0.62[m];[m][vk]sidechaincompress=threshold=0.02:ratio=9:attack=15:release=300:makeup=1[md];[v][md]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.93[a]'
  ffmpeg -loglevel error -y -framerate 30 -i frames/f%05d.jpg -i voz_alineada.wav -i musica.wav -filter_complex "$FC" -map 0:v -map "[a]" -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t $D $OUT
fi
echo "listo: $OUT"
