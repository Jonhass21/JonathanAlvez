#!/bin/bash
# Uso: ./montar.sh  -> renderiza los 3 slides y arma los MP4 (1080x1350, 30 fps, loop de 5,8 s)
set -e; cd "$(dirname "$0")"; export VW=1080 VH=1350
python3 musica.py >/dev/null
for s in 1 2 3; do
  OUTSUB=_s$s node ../comun/render.js "c2.html?s=$s" 30 6 | tail -1
  ffmpeg -loglevel error -y -framerate 30 -i frames_s$s/f%05d.jpg -i musica_s$s.wav -map 0:v -map 1:a -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -af volume=0.5 -c:a aac -b:a 192k -movflags +faststart -t 5.8 lumen-blu_C2_slide$s.mp4
  echo "listo: lumen-blu_C2_slide$s.mp4"
done
