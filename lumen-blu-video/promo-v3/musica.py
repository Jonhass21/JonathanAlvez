"""Música del promo Lumen Blu v3: minimal house a 124 BPM, sintetizada por código (sin derechos de terceros).
Uso: python3 musica.py [salida.wav]"""
import sys, numpy as np
from scipy.signal import lfilter, butter, sosfilt
SR=44100; BPM=124; BEAT=60/BPM; BAR=BEAT*4; NB=23; TOTAL=NB*BAR
N=int(TOTAL*SR)+SR  # un segundo de cola
rng=np.random.default_rng(7)
L=np.zeros(N); R=np.zeros(N)
def add(buf,t0,sig,gain=1.0,pan=0.0):
    i=int(t0*SR)
    if i>=N: return
    sig=sig[:N-i]
    l=np.cos((pan+1)*np.pi/4); r=np.sin((pan+1)*np.pi/4)
    L[i:i+len(sig)]+=sig*gain*l; R[i:i+len(sig)]+=sig*gain*r
def t_(d): return np.arange(int(d*SR))/SR
def kick():
    t=t_(0.42); f=45+110*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)*np.exp(-t*7.5)+0.35*np.sin(2*ph)*np.exp(-t*30))*1.0+ np.exp(-t*400)*0.25
def clap():
    t=t_(0.25); n=rng.standard_normal(len(t)); sos=butter(2,[900,6000],'band',fs=SR,output='sos'); n=sosfilt(sos,n)
    env=np.exp(-t*22)+0.6*np.exp(-((t-0.012)**2)*8e4)+0.5*np.exp(-((t-0.024)**2)*8e4); return n*env*0.5
def hat(open_=False):
    d=0.25 if open_ else 0.06; t=t_(d); n=rng.standard_normal(len(t)); sos=butter(2,7500,'high',fs=SR,output='sos'); return sosfilt(sos,n)*np.exp(-t*(14 if open_ else 80))*0.28
def bass(f,d=0.22):
    t=t_(d); ph=2*np.pi*f*t; w=np.sin(ph)+0.35*np.sin(2*ph)+0.12*np.sin(3*ph); return w*np.minimum(1,t*300)*np.exp(-t*9)*0.55
def pluck(f,d=0.5):
    t=t_(d); s=sum(np.sin(2*np.pi*f*k*t+rng.random()*6)/k for k in (1,2,3,4))*np.exp(-t*7); return s*0.12*np.minimum(1,t*500)
def whoosh(d=0.45,up=True):
    t=t_(d); n=rng.standard_normal(len(t)); out=np.zeros_like(n); 
    for k in range(0,len(t),1024):
        fc=300+ (6000 if up else 6000)*((k/len(t)) if up else 1-(k/len(t)))**2
        sos=butter(2,[fc*0.6,min(fc*1.6,20000)],'band',fs=SR,output='sos'); out[k:k+1024]=sosfilt(sos,n[k:k+1024]) if k==0 else sosfilt(sos,n[k:k+1024])
    env=np.sin(np.pi*np.linspace(0,1,len(t)))**1.5; return out*env*0.35
# ---- patrón
kick_times=[]; drop=5*BAR
for b in range(NB):
    for q in range(4):
        t0=b*BAR+q*BEAT
        if b<5:
            if b==4 and q==3: continue          # respiro antes del drop
            kick_times.append((t0,0.55+0.1*b))   # kicks más suaves antes del drop
        elif b<21:
            kick_times.append((t0,1.0))
        elif b==21:
            if q<2: kick_times.append((t0,0.9))
        # b>=22: sin kick (cola)
k=kick()
kbus=np.zeros(N)
for t0,g in kick_times:
    i=int(t0*SR); kbus[i:i+len(k)]+=k[:N-i]*g if i<N else 0
for t0,g in kick_times: pass
# filtro que abre en los compases 1-5 (sobre los kicks + capas)
body=np.zeros(N)
for b in range(NB):
    for q in range(4):
        t0=b*BAR+q*BEAT
        if b>=5 and b<21:
            # hat off-beat y 16avos
            add(None,t0+BEAT/2,hat(False),1.0,0.15)
            if q%2==1: add(None,t0+BEAT*0.5,hat(True),0.55,-0.15)
            if b>=8: add(None,t0+BEAT*0.75,hat(False),0.5,0.3)
            if q in (1,3): add(None,t0,clap(),0.9)
            # bajo en contratiempos
            f=[55,55,65.4,49][b%4 if b>=5 else 0]
            add(None,t0+BEAT/2,bass(f),1.0)
            if q==3: add(None,t0+BEAT*0.75,bass(f*1.5,0.15),0.6)
            if b>=9 and q in (1,3): add(None,t0+BEAT*0.5,pluck([220,261.6,329.6,392][ (b+q)%4 ]),0.9,0.4 if q==1 else -0.4)
        elif b>=2 and b<5:
            add(None,t0+BEAT/2,hat(False),0.6+0.1*b,0.15)
            if b>=3 and q in (1,3): add(None,t0,clap(),0.4)
        elif b==21 and q==0:
            for f,pn in ((220,-0.5),(261.6,-0.2),(329.6,0.2),(392,0.5),(493.9,0.0)): add(None,t0,pluck(f,1.8)*1.8,1.0,pn)
        elif b>=20 and b<21 and q in (1,3):
            add(None,t0+BEAT/2,hat(False),0.6,0.15)
# riser compases 4-5 (bars index 3,4)
t=t_(2*BAR); nz=rng.standard_normal(len(t)); ris=np.zeros_like(nz)
for kk in range(0,len(t),2048):
    fc=400+9000*(kk/len(t))**2; sos=butter(2,min(fc,18000),'high',fs=SR,output='sos'); ris[kk:kk+2048]=sosfilt(sos,nz[kk:kk+2048])
ris*=np.linspace(0,1,len(t))**2.2*0.5
# corte de silencio justo antes del drop
cut=int((drop-BEAT*0.5)*SR); 
add(None,3*BAR,ris[:len(t)],1.0)
# whoosh en los barridos de escena (±0.17 s)
for b in [2,5,8,11,14,17,19,21][1:]:
    pass
sc=[2*BAR,8*BAR,11*BAR,14*BAR,17*BAR,19*BAR,21*BAR]
for s in sc: add(None,s-0.2,whoosh(0.45,True),0.7)
# impacto del drop
imp=t_(1.2); ni=rng.standard_normal(len(imp)); add(None,drop,sosfilt(butter(2,2500,'low',fs=SR,output='sos'),ni)*np.exp(-imp*4)*0.35,1.0)
# ---- mezcla con filtro lowpass que abre antes del drop sobre el kick
fkick=np.zeros(N); blk=2048
zi=None
for i0 in range(0,N,blk):
    tt=i0/SR
    fc=120+ (14000-120)*min(1,tt/(drop-BEAT))**2 if tt<drop else 16000
    sos=butter(2,fc,'low',fs=SR,output='sos'); seg=kbus[i0:i0+blk]
    from scipy.signal import sosfilt_zi
    if zi is None: zi=sosfilt_zi(sos)*0
    out,zi=sosfilt(sos,seg,zi=zi); fkick[i0:i0+blk]=out
# sidechain suave: duck de todo menos kick en cada kick
duck=np.ones(N)
for t0,g in kick_times:
    i=int(t0*SR); n=int(0.28*SR); env=1-0.55*np.exp(-np.arange(n)/(0.07*SR)); duck[i:i+n]=np.minimum(duck[i:i+n],env[:max(0,min(n,N-i))])
L=L*duck+fkick*1.0; R=R*duck+fkick*1.0
# silencio de 1 beat justo antes del drop (excepto riser)
# fade final
fo=int(1.2*SR); end=int(TOTAL*SR)
env=np.ones(N); env[end-fo:end]=np.linspace(1,0,fo); env[end:]=0; env[:int(0.01*SR)]=np.linspace(0,1,int(0.01*SR))
L*=env; R*=env
m=max(np.abs(L).max(),np.abs(R).max()); L=np.tanh(L/m*1.5)/np.tanh(1.5)*0.89; R=np.tanh(R/m*1.5)/np.tanh(1.5)*0.89
st=np.stack([L,R],1)[:end]; 
import wave
out=sys.argv[1] if len(sys.argv)>1 else 'musica.wav'
with wave.open(out,'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print('ok',out,round(len(st)/SR,2),'s')
