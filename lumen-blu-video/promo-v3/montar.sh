#!/bin/bash
# Uso: ./montar.sh [voz.mp3]   -> lumen-blu_promo_v3.mp4
# Sin voz: solo música. Con voz: la música baja (ducking) mientras habla.
set -e; cd "$(dirname "$0")"
OUT=lumen-blu_promo_v3.mp4
if [ -n "$1" ]; then
  AUD='[1:a]aresample=44100,apad,atrim=0:44.52,asplit=2[v][vs];[2:a]volume=0.85[m0];[m0][vs]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=350[md];[v]volume=1.25[vv];[vv][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]'
  ffmpeg -loglevel error -y -framerate 30 -i frames/f%05d.jpg -i "$1" -i musica.wav -filter_complex "$AUD" -map 0:v -map "[a]" -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t 44.52 $OUT
else
  ffmpeg -loglevel error -y -framerate 30 -i frames/f%05d.jpg -i musica.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -t 44.52 $OUT
fi
echo "listo: $OUT"
