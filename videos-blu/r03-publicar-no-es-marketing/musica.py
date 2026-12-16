"""R3 · Publicar todos los días no es hacer marketing: minimal house 124 BPM, baja, compuesta por código.
Acelerada al inicio, más espaciada y apagada bajo el agua, "ruidosa" en la parte de los posts, limpia al final.
Efectos realistas: lápiz al escribir, borrador, clic al tildar, golpe suave al cerrar. Sin dings. Uso: python3 musica.py [salida.wav]"""
import sys, wave, numpy as np
from scipy.signal import butter, sosfilt
SR=44100; BEAT=60/124; NB=64; TOTAL=NB*BEAT; b=lambda n:n*BEAT
N=int((TOTAL+1.2)*SR); rng=np.random.default_rng(3)
L=np.zeros(N); R=np.zeros(N)
def t_(d): return np.arange(int(d*SR))/SR
def add(t0,sig,g=1.0,pan=0.0):
    i=int(t0*SR)
    if i<0 or i>=N: return
    sig=sig[:N-i]; l=np.cos((pan+1)*np.pi/4); r=np.sin((pan+1)*np.pi/4); L[i:i+len(sig)]+=sig*g*l; R[i:i+len(sig)]+=sig*g*r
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
def thud(g=1.0):
    t=t_(0.5); f=70*np.exp(-t*3)+40; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)*0.6*g
def click(g=1.0):
    t=t_(0.12); return (np.sin(2*np.pi*1500*t)*np.exp(-t*260)*.45+hp(rng.standard_normal(len(t)),3500)*np.exp(-t*140)*.3)*g
def scratch(d):       # lápiz escribiendo: raspado intermitente
    t=t_(d); n=bp(rng.standard_normal(len(t)),2500,7000); m=(np.sin(2*np.pi*13*t)>-0.2)*np.minimum(1,t*40)*np.minimum(1,(d-t)*40); return n*m*0.16
def swipe(d=0.45): # borrador / papel
    t=t_(d); n=bp(rng.standard_normal(len(t)),800,4500); return n*np.sin(np.pi*np.linspace(0,1,len(t)))**1.3*0.22
def bubble():         # burbuja sutil bajo el agua
    t=t_(0.09); f=350+900*t/0.09; return (np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*45)*0.5+bp(rng.standard_normal(len(t)),500,2500)*np.exp(-t*60)*0.2)*0.5
# ---------- tiempos (espejo de r03.html) ----------
T2=b(10); T3=b(18); T5=b(40); T6=b(51.5); T7=28.8
QT=[[12.33,13.44],[13.64,15.48],[15.53,18.12],[18.15,19.2]]
# ---------- groove por sección ----------
kicks=[]; k=kick()
def sec(n):
    t=b(n)
    if t<T2: return 'fast'
    if t<T3: return 'mid'
    if t<T5: return 'deep'
    if t<T6: return 'noise'
    if t<T7: return 'clean'
    return 'end'
for n in range(NB):
    t0=b(n); s=sec(n); q=n%4
    if s=='end':
        continue
    if s in ('fast','mid','noise','clean'):
        kicks.append((t0,0.8))
    if s=='deep' and n%2==0: kicks.append((t0,0.7))
    if s=='fast':
        for j in range(4): add(t0+j*BEAT/4,hat(False),0.55 if j%2 else 0.8,0.15)
        if q in (1,3): add(t0,clap(),0.6)
    if s=='mid':
        add(t0+BEAT/2,hat(False),0.8,0.15)
        if q in (1,3): add(t0,clap(),0.5)
    if s=='deep' and n%2==0: add(t0+BEAT/2,hat(False),0.5,0.15)
    if s=='noise':
        for j in range(4): add(t0+j*BEAT/4,hat(False),0.55,rng.uniform(-.5,.5))
        if q in (1,3): add(t0,clap(),0.6)
        if rng.random()<.5: add(t0+BEAT*0.75,clap(),0.35,rng.uniform(-.5,.5))
    if s=='clean':
        add(t0+BEAT/2,hat(False),0.8,0.15)
        if q in (1,3): add(t0,clap(),0.6)
    if s in ('fast','mid','clean','noise'): add(t0+BEAT/2,bass([55,65.4,49][(n//4)%3]),0.7)
    if s=='deep' and n%2==0: add(t0+BEAT/2,bass([55,65.4,49][(n//4)%3]),0.7)
    if s in ('mid','clean') and n%2==1: add(t0+BEAT*0.5,pluck([220,261.6,329.6,392][(n//2)%4]),0.7,0.35 if q==1 else -0.35)
kb=np.zeros(N)
for t0,g in kicks:
    i=int(t0*SR); kb[i:i+len(k)]+=k[:N-i]*g
# ---------- efectos ----------
for i,tb in enumerate(np.linspace(T3+0.35,T3+2.4,7)): add(tb,bubble(),0.6+0.2*(i%3==0),-0.4+0.15*i)   # al sumergirse
for a,b2 in QT: add(a,scratch(b2-a-0.12),1.0,-0.2)                                                       # lápiz escribiendo cada pregunta
add(T5,swipe(0.45),1.0)                                                                                  # se borran
for i in range(4): add(T6+0.9+i*0.42,click(0.9),1.0,-0.3+0.2*i)                                          # tildes
add(T7,thud(1.0),1.0)                                                                                    # golpe suave al cerrar
# ---------- mezcla ----------
duck=np.ones(N)
for t0,g in kicks:
    i=int(t0*SR); n=int(0.25*SR); e=1-0.45*np.exp(-np.arange(n)/(0.07*SR)); m=min(n,N-i); duck[i:i+m]=np.minimum(duck[i:i+m],e[:m])
L=L*duck+kb*0.9; R=R*duck+kb*0.9
# apagado "bajo el agua": filtro pasa-bajos suave entre la inmersión y el regreso a la superficie
for ch in (L,R):
    out=np.zeros(N); blk=2048
    for i0 in range(0,N,blk):
        tt=i0/SR; a=np.clip((tt-(T3+0.1))/1.2,0,1)*(1-np.clip((tt-(T5+0.1))/1.2,0,1)); fc=16000-14400*a
        out[i0:i0+blk]=lp(ch[i0:i0+blk],max(fc,900))
    ch[:]=out
end=int(TOTAL*SR); fo=int(1.2*SR); env=np.ones(N); env[end-fo:end]=np.linspace(1,0,fo); env[end:]=0; env[:int(0.01*SR)]=np.linspace(0,1,int(0.01*SR))
L*=env; R*=env; m=max(abs(L).max(),abs(R).max()); L=np.tanh(L/m*1.4)/np.tanh(1.4)*0.89; R=np.tanh(R/m*1.4)/np.tanh(1.4)*0.89
st=np.stack([L,R],1)[:end]; out=sys.argv[1] if len(sys.argv)>1 else 'musica.wav'
with wave.open(out,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print('ok',out,round(len(st)/SR,3),'s')
