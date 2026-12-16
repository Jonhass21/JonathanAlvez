"""R1 · música minimal house a 124 BPM + efectos, sintetizados por código (sin derechos de terceros).
Los tiempos replican los de r01.html. Uso: python3 musica.py [salida.wav]"""
import sys, wave, numpy as np
from scipy.signal import butter, sosfilt
SR=44100; BPM=124; BEAT=60/BPM; NB=21; TOTAL=NB*BEAT; b=lambda n:n*BEAT
N=int((TOTAL+1.2)*SR); rng=np.random.default_rng(11)
L=np.zeros(N); R=np.zeros(N)
def t_(d): return np.arange(int(d*SR))/SR
def add(t0,sig,g=1.0,pan=0.0):
    i=int(t0*SR)
    if i<0 or i>=N: return
    sig=sig[:N-i]; l=np.cos((pan+1)*np.pi/4); r=np.sin((pan+1)*np.pi/4)
    L[i:i+len(sig)]+=sig*g*l; R[i:i+len(sig)]+=sig*g*r
def bp(sig,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),sig)
def hp(sig,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),sig)
def lp(sig,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),sig)
def kick():
    t=t_(0.42); f=45+110*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)*np.exp(-t*7.5)+0.35*np.sin(2*ph)*np.exp(-t*30))+np.exp(-t*400)*0.25
def clap():
    t=t_(0.25); n=bp(rng.standard_normal(len(t)),900,6000)
    return n*(np.exp(-t*22)+0.6*np.exp(-((t-0.012)**2)*8e4)+0.5*np.exp(-((t-0.024)**2)*8e4))*0.45
def hat(o=False):
    d=0.25 if o else 0.06; t=t_(d); return hp(rng.standard_normal(len(t)),7500)*np.exp(-t*(14 if o else 80))*0.26
def bass(f,d=0.22):
    t=t_(d); w=np.sin(2*np.pi*f*t)+0.35*np.sin(4*np.pi*f*t)+0.12*np.sin(6*np.pi*f*t); return w*np.minimum(1,t*300)*np.exp(-t*9)*0.5
def pluck(f,d=0.5):
    t=t_(d); s=sum(np.sin(2*np.pi*f*k*t+rng.random()*6)/k for k in (1,2,3,4))*np.exp(-t*7); return s*0.11*np.minimum(1,t*500)
def whoosh(d=0.5,up=True):
    t=t_(d); n=rng.standard_normal(len(t)); out=np.zeros_like(n)
    for k in range(0,len(t),1024):
        x=k/len(t); fc=300+6000*(x if up else 1-x)**2
        out[k:k+1024]=sosfilt(butter(2,[fc*.6,min(fc*1.6,20000)],'band',fs=SR,output='sos'),n[k:k+1024])
    return out*np.sin(np.pi*np.linspace(0,1,len(t)))**1.5*0.35
def clink(f0=2350,g=1.0):  # taza de cerámica: parciales inarmónicos + tic de ataque
    t=t_(0.5); s=sum(a*np.sin(2*np.pi*f0*m*t)*np.exp(-t*d) for m,a,d in ((1,1,16),(2.76,.55,22),(5.4,.3,30),(8.9,.14,44)))
    tick=hp(rng.standard_normal(len(t)),3000)*np.exp(-t*350)*.5
    return (s*.32+tick)*g
def tok(f=620):    # letra: golpe seco de madera
    t=t_(0.07); return np.sin(2*np.pi*(f*np.exp(-t*18))*t)*np.exp(-t*60)*.4
def hiss(d=1.6):   # vapor
    t=t_(d); n=bp(rng.standard_normal(len(t)),2500,9000); return n*np.sin(np.pi*np.linspace(0,1,len(t)))**1.4*0.16
def boom():
    t=t_(1.0); f=60*np.exp(-t*2.2)+28; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*3.4)*0.8
def imp_hi(d=0.9):
    t=t_(d); return lp(rng.standard_normal(len(t)),3200)*np.exp(-t*5)*0.3
# ---------- tiempos (espejo de r01.html) ----------
B4=b(4); B12=b(12); B17=b(17)
IMP=[B4+b(1),B4+b(1.5),B4+b(1.75)]; T_STEAM=B4+b(2); T_CAFE=B4+b(3); T_LUMB=B4+b(4); GAP=BEAT/4
# ---------- intro apagada (el logo "aburrido") ----------
for q in range(0,4):
    add(b(q)+BEAT/2,hat(False),0.35,0.15)
t=t_(b(4)); pad=(np.sin(2*np.pi*110*t)+0.6*np.sin(2*np.pi*164.8*t))*0.05*np.minimum(1,t*3)
add(0,pad*np.concatenate([np.ones(len(t)-int(0.4*SR)),np.linspace(1,0,int(0.4*SR))]),1.0)
# riser hacia el golpe de la cortina (beats 2.5 -> 4)
t=t_(b(1.9)); nz=rng.standard_normal(len(t)); ris=np.zeros_like(nz)
for kk in range(0,len(t),2048):
    fc=500+9000*(kk/len(t))**2; ris[kk:kk+2048]=hp(nz[kk:kk+2048],min(fc,18000))
add(b(2.1),ris*np.linspace(0,1,len(t))**2.2*0.5,1.0)
add(b(3.1),whoosh(0.5,True),0.55)       # rayo de la mascota
add(B4-0.1,boom(),0.9); add(B4-0.05,imp_hi(),1.0)
# ---------- groove (beats 4 a 17) ----------
kicks=[]
k=kick()
for n in range(4,21):
    if n==11 or n==16: continue          # respiros antes de los cortes
    if n>=18: g=0.55
    else: g=1.0
    kicks.append((b(n),g))
kb=np.zeros(N)
for t0,g in kicks:
    i=int(t0*SR); kb[i:i+len(k)]+=k[:N-i]*g
for n in range(4,21):
    t0=b(n); q=n%4
    add(t0+BEAT/2,hat(False),0.9,0.15)
    if q%2==1 and n>=6: add(t0+BEAT/2,hat(True),0.5,-0.15)
    if n>=8 and q in (1,3): add(t0,clap(),0.8)
    if n>=6 and n not in (11,16): add(t0+BEAT/2,bass([55,55,65.4,49][(n//4)%4]),0.9)
    if n>=8 and q in (1,3): add(t0+BEAT*0.5,pluck([220,261.6,329.6,392][(n//2)%4]),0.9,0.4 if q==1 else -0.4)
# acorde de arranque del cierre (CTA)
for f,p in ((220,-.5),(261.6,-.2),(329.6,.2),(392,.5),(493.9,0)): add(B17,pluck(f,1.8)*1.8,1.0,p)
# ---------- efectos sincronizados ----------
for i,m in enumerate(IMP): add(m,clink(2350*(1,0.93,1.08)[i],(1,.8,.6)[i]),1.0,0.0)
add(T_STEAM,hiss(1.7),1.0,0.2)
for i in range(10):
    t0=(T_CAFE if i<4 else T_LUMB-4*GAP)+i*GAP if i<4 else T_LUMB+(i-4)*GAP
    add(t0,tok(560+60*(i%3)),0.9,-0.2+0.04*i)
add(b(4)+b(6),whoosh(0.7,True),0.35,0.3)        # brillo que barre la palabra
add(B12-0.22,whoosh(0.4,True),0.8); add(B12-0.02,boom(),0.7); add(B12,imp_hi(0.7),0.9)
add(b(12.6),clink(2600,.5),0.7)                 # el logo "apoya" en la escena de la taza
add(B17-0.29,whoosh(0.6,True),0.8); add(B17-0.05,boom(),0.6)
# ---------- mezcla ----------
duck=np.ones(N)
for t0,g in kicks:
    i=int(t0*SR); n=int(0.28*SR); e=1-0.5*np.exp(-np.arange(n)/(0.07*SR)); m=min(n,N-i); duck[i:i+m]=np.minimum(duck[i:i+m],e[:m])
L=L*duck+kb; R=R*duck+kb
end=int(TOTAL*SR); fo=int(0.9*SR); env=np.ones(N); env[end-fo:end]=np.linspace(1,0,fo); env[end:]=0; env[:int(0.01*SR)]=np.linspace(0,1,int(0.01*SR))
L*=env; R*=env; m=max(abs(L).max(),abs(R).max()); L=np.tanh(L/m*1.5)/np.tanh(1.5)*0.89; R=np.tanh(R/m*1.5)/np.tanh(1.5)*0.89
st=np.stack([L,R],1)[:end]
out=sys.argv[1] if len(sys.argv)>1 else 'musica.wav'
with wave.open(out,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print('ok',out,round(len(st)/SR,3),'s')
