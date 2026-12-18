"""R1 · Competí por marca, no por precio: minimal house 124 BPM, baja, compuesta por código. Efectos realistas: golpes secos, clics. Sin dings.
Uso: python3 musica.py [salida.wav]"""
import sys, wave, numpy as np
from scipy.signal import butter, sosfilt
SR=44100; BEAT=60/124; TOTAL=24.4
N=int((TOTAL+1.0)*SR); rng=np.random.default_rng(8)
L=np.zeros(N); R=np.zeros(N)
def t_(d): return np.arange(int(d*SR))/SR
def add(t0,sig,g=1.0,pan=0.0):
    i=int(t0*SR)
    if i<0 or i>=N: return
    sig=sig[:N-i]; l=np.cos((pan+1)*np.pi/4); r=np.sin((pan+1)*np.pi/4); L[i:i+len(sig)]+=sig*g*l; R[i:i+len(sig)]+=sig*g*r
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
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
def knock(g=1.0):   # golpe de madera: el cartel se apoya
    t=t_(0.18); return (np.sin(2*np.pi*(320*np.exp(-t*14)+120)*t)*np.exp(-t*38)*0.6+bp(rng.standard_normal(len(t)),800,3500)*np.exp(-t*90)*0.25)*g
def click(g=1.0):
    t=t_(0.12); return (np.sin(2*np.pi*1500*t)*np.exp(-t*260)*.45+hp(rng.standard_normal(len(t)),3500)*np.exp(-t*140)*.3)*g
def land(g=1.0):    # objeto que cae en la caja
    t=t_(0.2); return (np.sin(2*np.pi*(180*np.exp(-t*20)+90)*t)*np.exp(-t*30)*0.55+bp(rng.standard_normal(len(t)),500,2500)*np.exp(-t*70)*0.2)*g
VO=0.4
W=lambda raw: raw+VO
T_END=22.0
kicks=[]; k=kick()
for n in range(int(TOTAL/BEAT)+1):
    t0=n*BEAT
    if t0>TOTAL-0.5: break
    kicks.append((t0,0.8 if t0<T_END else 0.5)); add(t0+BEAT/2,hat(False),0.8,0.15)
    if n%2==1: add(t0+BEAT/2,hat(True),0.4,-0.15)
    if n%4 in (1,3): add(t0,clap(),0.55)
    add(t0+BEAT/2,bass([55,65.4,49][(n//4)%3]),0.65)
    if n%2==1 and n>=8: add(t0+BEAT*0.5,pluck([220,261.6,329.6,392][(n//2)%4]),0.65,0.35 if n%4==1 else -0.35)
kb=np.zeros(N)
for t0,g in kicks:
    i=int(t0*SR); kb[i:i+len(k)]+=k[:N-i]*g
# efectos sincronizados con las palabras de la voz (tiempos de la toma original + VO)
def glass(g=1.0):   # vaso que se apoya en la mesa
    t=t_(0.25); return (sum(np.sin(2*np.pi*f*t)*np.exp(-t*d)*a for f,a,d in ((1850,.35,30),(2900,.2,40),(4400,.1,55)))+bp(rng.standard_normal(len(t)),1500,6000)*np.exp(-t*120)*.2)*g
def chalk(d=0.5):   # tiza sobre pizarra
    t=t_(d); n=bp(rng.standard_normal(len(t)),1800,6500); m=(np.sin(2*np.pi*11*t)>-0.3)*np.minimum(1,t*30)*np.minimum(1,(d-t)*30); return n*m*0.14
def paper(g=1.0):
    t=t_(0.18); return bp(rng.standard_normal(len(t)),900,5000)*np.exp(-t*30)*0.25*g
def whoosh(d=0.6,g=1.0):   # aire de la cortina de marca
    t=t_(d); n=bp(rng.standard_normal(len(t)),300,2600); e=np.sin(np.pi*np.minimum(1,t/d))**2; return n*e*0.16*g
T4=W(12.44)-0.1
add(0.3,paper(.8),1.0,0.3)                               # aparece el precio
add(W(1.16)+0.05,thud(.55),1.0,0.3)                      # sticker -20%
add(W(1.84),click(.6),1.0,0.2)                           # barra de ventas
add(W(3.36)+0.05,glass(),1.0,-0.3); add(W(3.36)+0.23,glass(.9),1.0,0.3)   # los dos vasos
add(W(7.28)-0.1,paper(),1.0,-0.2)                        # etiqueta "Coca"
add(T4-0.32,whoosh(),1.0)                                # cortina: los pasos
add(W(14.2)-0.1,chalk(0.4),1.0,0.1); add(W(14.6)-0.1,chalk(0.7),1.0,-0.1)  # tachar y escribir en la pizarra
add(W(15.6)-0.05,paper(.7),1.0,-0.3)                     # despiece de la hamburguesa
add(W(17.44)+0.05,knock(.8),1.0,0.2)                     # banderita de la casa
add(W(19.68)-0.1,paper(.8),1.0,0.3); add(W(20.8)-0.1,click(.7),1.0,0.3)   # precio entero y tilde
add(T_END-0.32,whoosh(),1.0)                             # cortina al cierre
add(T_END,thud(1.0),1.0)                                 # cierre de marca
duck=np.ones(N)
for t0,g in kicks:
    i=int(t0*SR); n=int(0.25*SR); e=1-0.45*np.exp(-np.arange(n)/(0.07*SR)); m=min(n,N-i); duck[i:i+m]=np.minimum(duck[i:i+m],e[:m])
L=L*duck+kb*0.9; R=R*duck+kb*0.9
end=int(TOTAL*SR); fo=int(1.0*SR); env=np.ones(N); env[end-fo:end]=np.linspace(1,0,fo); env[end:]=0; env[:int(0.01*SR)]=np.linspace(0,1,int(0.01*SR))
L*=env; R*=env; m=max(abs(L).max(),abs(R).max()); L=np.tanh(L/m*1.4)/np.tanh(1.4)*0.89; R=np.tanh(R/m*1.4)/np.tanh(1.4)*0.89
st=np.stack([L,R],1)[:end]; out=sys.argv[1] if len(sys.argv)>1 else 'musica.wav'
with wave.open(out,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
print('ok',out,round(len(st)/SR,3),'s')
