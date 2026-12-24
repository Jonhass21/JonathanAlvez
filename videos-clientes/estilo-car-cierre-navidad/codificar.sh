#!/bin/bash
# ./codificar.sh <carpeta-temporal>  → genera los dos MP4
set -e; cd "$(dirname "$0")"; T=$1; mkdir -p $T/c
for i in 0 1 2; do node render.js cuadros $T/c $i 3 & done; python3 musica.py $T/m.wav; wait
N=estilo-car-cierre-navidad
ffmpeg -y -loglevel error -framerate 30 -i $T/c/%04d.png -vf "format=gbrp,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,noise=c0s=3:c0f=t" -c:v libx264 -crf 16 -preset medium -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart $N-sin-audio.mp4
ffmpeg -y -loglevel error -i $N-sin-audio.mp4 -i $T/m.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $N-con-musica.mp4
