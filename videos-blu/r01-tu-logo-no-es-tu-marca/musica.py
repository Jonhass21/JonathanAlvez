"""R1 · Tu logo no es tu marca: minimal house a 124 BPM, baja, compuesta por código (sin derechos de terceros).
Efectos del plan: clic de lápiz al firmar, papel que se arruga en el desorden, golpe suave al cerrar. Sin dings.
Uso: python3 musica.py [salida.wav]"""
import sys, wave, numpy as np
from scipy.signal import butter, sosfilt
SR=44100; BPM=124; BEAT=60/BPM; NB=60; TOTAL=NB*BEAT; b=lambda n:n*BEAT
N=int((TOTAL+1.2)*SR); rng=np.random.default_rng(5)
L=np.zeros(N); R=np.zeros(N)
def t_(d): return np.arange(int(d*SR))/SR
def add(t0,sig,g=1.0,pan=0.0):
    i=int(t0*SR)
    if i<0 or i>=N: return
    sig=sig[:N-i]; l=np.cos((pan+1)*np.pi/4); r=np.sin((pan+1)*np.pi/4)
    L[i:i+len(sig)]+=sig*g*l; R[i:i+len(sig)]+=sig*g*r
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def kick():
    t=t_(0.4); f=45+100*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)*np.exp(-t*8)+0.3*np.sin(2*ph)*np.exp(-t*30))+np.exp(-t*400)*0.2
def hat(o=False):
    d=0.22 if o else 0.06; t=t_(d); return hp(rng.standard_normal(len(t)),7500)*np.exp(-t*(14 if o else 80))*0.22
def clap():
    t=t_(0.22); n=bp(rng.standard_normal(len(t)),900,6000); return n*(np.exp(-t*24)+0.5*np.exp(-((t-0.012)**2)*8e4))*0.3
def bass(f,d=0.22):
    t=t_(d); w=np.sin(2*np.pi*f*t)+0.3*np.sin(4*np.pi*f*t); return w*np.minimum(1,t*300)*np.exp(-t*9)*0.45
def pluck(f,d=0.45):
    t=t_(d); s=sum(np.sin(2*np.pi*f*k*t+rng.random()*6)/k for k in (1,2,3))*np.exp(-t*8); return s*0.09*np.minimum(1,t*500)
def whoosh(d=0.45):   # barrido horizontal, suave
    t=t_(d); n=rng.standard_normal(len(t)); out=np.zeros_like(n)
    for k in range(0,len(t),1024):
        fc=600+3500*np.sin(np.pi*k/len(t)); out[k:k+1024]=bp(n[k:k+1024],fc*.6,min(fc*1.5,16000))
    return out*np.sin(np.pi*np.linspace(0,1,len(t)))**1.6*0.22
def pencil():         # clic de lápiz: golpe seco + raspado corto
    t=t_(0.16); tick=np.sin(2*np.pi*1800*t)*np.exp(-t*220)*.5+hp(rng.standard_normal(len(t)),4000)*np.exp(-t*120)*.35
    return tick
def thud(g=1.0):      # golpe suave
    t=t_(0.5); f=70*np.exp(-t*3)+40; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)*0.6*g
def pop_(f=520):      # entrada de pieza
    t=t_(0.09); return np.sin(2*np.pi*(f*np.exp(-t*20))*t)*np.exp(-t*50)*.35
def crumple(d=0.7):   # papel que se arruga
    t=t_(d); n=bp(rng.standard_normal(len(t)),1500,9000); env=np.zeros(len(t))
    for _ in range(26):
        c=rng.random()*d*0.9; env+=np.exp(-np.maximum(0,t-c)*90)*(t>=c)*(0.3+rng.random()*0.7)
    return n*env*np.exp(-t*2.5)*0.3
# ---------- tiempos (espejo de r01.html) ----------
T2=b(9.5); T2L=6.15; T3=b(15); T4=b(30); T5=b(40); T6=b(49); T7=27.45
PE=[b(20),b(22),b(24),b(27),b(29)]
# ---------- base ----------
kicks=[]
for n in range(0,NB):
    t0=b(n)
    if n>=2: add(t0+BEAT/2,hat(False),0.55 if n<15 else 0.8,0.15)
    if n>=15 and n<=54 and n not in (29,39,48):
        kicks.append((t0,0.8))
        if n%4 in (1,3): add(t0,clap(),0.6)
        if n>=17: add(t0+BEAT/2,bass([55,55,65.4,49][(n//4)%4]),0.7)
        if n%2==1 and n>=19: add(t0+BEAT*0.5,pluck([220,261.6,329.6,392][(n//2)%4]),0.7,0.35 if n%4==1 else -0.35)
    if n>=55 and n<=58: kicks.append((t0,0.4))
k=kick(); kb=np.zeros(N)
for t0,g in kicks:
    i=int(t0*SR); kb[i:i+len(k)]+=k[:N-i]*g
# pad suave de inicio
t=t_(b(15)); pad=(np.sin(2*np.pi*110*t)+0.5*np.sin(2*np.pi*164.8*t))*0.04*np.minimum(1,t*2); pad*=np.concatenate([np.ones(len(t)-int(0.6*SR)),np.linspace(1,0,int(0.6*SR))]); add(0,pad,1.0)
# ---------- efectos (solo los del plan, realistas) ----------
add(T2L,pencil(),1.0,0.2)                          # clic de lápiz: el logo "firma"
add(T5+0.02,crumple(0.75),1.0,0.0)                 # papel que se arruga en el desorden de 19 s
for i in range(5): add(T5+0.3+i*0.38,crumple(0.25)*0.7,0.7,-0.4+0.2*i)
add(T7,thud(1.0),1.0)                              # golpe suave al cerrar
# rotura de las piezas ("la firma sola no alcanza"): crujido seco de cartón/cerámica + golpe sordo
def crack():
    t=t_(0.22); n=bp(rng.standard_normal(len(t)),1200,7500); return (n*(np.exp(-t*38)+0.6*np.exp(-((t-0.03)**2)*3e4))*0.5)+np.sin(2*np.pi*(150*np.exp(-t*20)+60)*t)*np.exp(-t*25)*0.4
FALL0=21.55; GR=2600; YB=1620; SCA_Y=[790,770,1290,1250,1490]
for i in range(5):
    tb=FALL0+i*0.12+np.sqrt(2*(YB-SCA_Y[i])/GR); add(tb,crack(),0.9,-0.5+0.25*i)
# ---------- mezcla ----------
duck=np.ones(N)
for t0,g in kicks:
    i=int(t0*SR); n=int(0.25*SR); e=1-0.45*np.exp(-np.arange(n)/(0.07*SR)); m=min(n,N-i); duck[i:i+m]=np.minimum(duck[i:i+m],e[:m])
L=L*duck+kb*0.9; R=R*duck+kb*0.9
end=int(TOTAL*SR); fo=int(1.2*SR); env=np.ones(N); env[end-fo:end]=np.linspace(1,0,fo); env[end:]=0; env[:int(0.01*SR)]=np.linspace(0,1,int(0.01*SR))
L*=env; R*=env; m=max(abs(L).max(),abs(R).max()); L=np.tanh(L/m*1.4)/np.tanh(1.4)*0.89; R=np.tanh(R/m*1.4)/np.tanh(1.4)*0.89
st=np.stack([L,R],1)[:end]
out=sys.argv[1] if len(sys.argv)>1 else 'musica.wav'
with wave.open(out,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print('ok',out,round(len(st)/SR,3),'s')
