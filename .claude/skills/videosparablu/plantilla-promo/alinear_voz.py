"""Alinea la locución a las escenas: corta cada frase de voz.mp3 y la ubica donde el video la necesita.
Uso: python3 alinear_voz.py voz/voz.mp3 voz_alineada.wav"""
import subprocess, sys
src, out = sys.argv[1], sys.argv[2]
TOTAL = 88*60/124
# (inicio en la voz original, fin, segundo del video donde empieza la frase)
FR = [(0.00,4.16,0.10),(4.56,9.92,5.19),(10.48,14.64,12.11),(15.04,16.08,16.75),(16.40,19.44,19.65),
      (19.76,22.08,23.53),(22.48,28.00,27.35),(28.32,32.88,33.00),(33.36,36.16,37.99)]
parts=[]; labels=[]
for i,(a,b,t) in enumerate(FR):
    a0=max(0,a-0.05); b0=b+0.22; d=b0-a0; ms=int((t-0.05)*1000)
    parts.append(f"[0:a]atrim={a0:.3f}:{b0:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={d-0.08:.3f}:d=0.08,adelay={ms}|{ms}[p{i}]")
    labels.append(f"[p{i}]")
fc=";".join(parts)+";"+"".join(labels)+f"amix=inputs={len(FR)}:normalize=0:duration=longest,apad=whole_dur={TOTAL:.3f},atrim=0:{TOTAL:.3f}[o]"
subprocess.run(["ffmpeg","-loglevel","error","-y","-i",src,"-filter_complex",fc,"-map","[o]","-ar","44100","-ac","2",out],check=True)
print("voz alineada ->",out)
