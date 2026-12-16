"""C2 · música de los 3 slides: minimal house 124 BPM, baja, en loop de 12 beats (5,806 s), compuesta por código.
Efectos realistas y pocos: golpe suave / clic seco. Sin dings. Uso: python3 musica.py  -> musica_s1.wav, musica_s2.wav, musica_s3.wav"""
import sys, wave, numpy as np
from scipy.signal import butter, sosfilt
SR=44100; BEAT=60/124; NB=12; TOTAL=NB*BEAT; b=lambda n:n*BEAT
def t_(d): return np.arange(int(d*SR))/SR
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def kick(r):
    t=t_(0.4); f=45+100*np.exp(-t*28); ph=2*np.pi*np.cumsum(f)/SR
    return (np.sin(ph)*np.exp(-t*8)+0.3*np.sin(2*ph)*np.exp(-t*30))+np.exp(-t*400)*0.2
def hat(r,o=False):
    d=0.22 if o else 0.06; t=t_(d); return hp(r.standard_normal(len(t)),7500)*np.exp(-t*(14 if o else 80))*0.22
def clap(r):
    t=t_(0.22); n=bp(r.standard_normal(len(t)),900,6000); return n*(np.exp(-t*24)+0.5*np.exp(-((t-0.012)**2)*8e4))*0.3
def bass(f,d=0.22):
    t=t_(d); w=np.sin(2*np.pi*f*t)+0.3*np.sin(4*np.pi*f*t); return w*np.minimum(1,t*300)*np.exp(-t*9)*0.45
def pluck(r,f,d=0.45):
    t=t_(d); s=sum(np.sin(2*np.pi*f*k*t+r.random()*6)/k for k in (1,2,3))*np.exp(-t*8); return s*0.09*np.minimum(1,t*500)
def thud(g=1.0):
    t=t_(0.5); f=70*np.exp(-t*3)+40; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*7)*0.6*g
def click(r,g=1.0):   # clic seco (lápiz / perilla)
    t=t_(0.12); return (np.sin(2*np.pi*1500*t)*np.exp(-t*260)*.45+hp(r.standard_normal(len(t)),3500)*np.exp(-t*140)*.3)*g
# --- cruce de 4,5:1 del slide 2 (misma cuenta que c2.html) ---
def hexv(h): return [int(h[i:i+2],16) for i in (1,3,5)]
def lum(h):
    c=[(v/255)/12.92 if v/255<=.03928 else ((v/255+.055)/1.055)**2.4 for v in hexv(h)]; return .2126*c[0]+.7152*c[1]+.0722*c[2]
def mixc(a,b_,k): return '#'+''.join(format(int(round(x+(y-x)*k)),'02x') for x,y in zip(hexv(a),hexv(b_)))
def ratio(a,b_): x,y=lum(a),lum(b_); return (max(x,y)+.05)/(min(x,y)+.05)
def eio(x): return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
def t45():
    for i in range(0,4000):
        t=1.3+i*0.001*2.7/4.0
        p=eio(min(1,(t-1.3)/2.7))
        if ratio(mixc('#c3ccd4','#031236',p),'#e8f6fb')>=4.5: return t
T45=t45()
def make(slide):
    r=np.random.default_rng(10+slide); N=int((TOTAL+0.6)*SR); L=np.zeros(N); R=np.zeros(N)
    def add(t0,sig,g=1.0,pan=0.0):
        i=int(t0*SR)
        if i<0 or i>=N: return
        sig=sig[:N-i]; l=np.cos((pan+1)*np.pi/4); rr=np.sin((pan+1)*np.pi/4); L[i:i+len(sig)]+=sig*g*l; R[i:i+len(sig)]+=sig*g*rr
    kb=np.zeros(N); k=kick(r)
    for n in range(NB):
        t0=b(n); i=int(t0*SR); kb[i:i+len(k)]+=k[:N-i]*0.8
        add(t0+BEAT/2,hat(r),0.8,0.15)
        if n%2==1: add(t0+BEAT/2,hat(r,True),0.4,-0.15)
        if n%4 in (1,3): add(t0,clap(r),0.6)
        add(t0+BEAT/2,bass([55,65.4,49][ (n//4)%3 ]),0.7)
        if n%2==1: add(t0+BEAT*0.5,pluck(r,[220,261.6,329.6,392][(n//2)%4]),0.7,0.35 if n%4==1 else -0.35)
    # efectos por slide (los mismos instantes de la animación)
    if slide==2:
        for t in np.arange(1.45,4.0,0.2): add(t,click(r,.35),1.0,0.2)       # perilla del contraste
        add(T45,click(r,1.0),1.0,0.0); add(T45+0.01,thud(.5),1.0)            # se tilda 4,5:1
    if slide==3:
        for t in (1.6,2.7,3.8): add(t,thud(.8),1.0)                          # cada arreglo se aplica
        add(4.55,thud(1.0),1.0)                                              # golpe suave al cerrar
    duck=np.ones(N)
    for n in range(NB):
        i=int(b(n)*SR); nn=int(0.25*SR); e=1-0.45*np.exp(-np.arange(nn)/(0.07*SR)); m=min(nn,N-i); duck[i:i+m]=np.minimum(duck[i:i+m],e[:m])
    L=L*duck+kb*0.9; R=R*duck+kb*0.9
    if slide==1:   # la música se "ensucia" mientras el texto se pierde (filtro que se cierra) y se abre en el loop
        for ch in (L,R):
            out=np.zeros(N); blk=2048
            for i0 in range(0,N,blk):
                tt=i0/SR; fc=16000-14000*np.clip((tt-1.7)/1.7,0,1)*(1-np.clip((tt-5.2)/0.58,0,1))
                out[i0:i0+blk]=lp(ch[i0:i0+blk],max(fc,900))
            ch[:]=out
    end=int(TOTAL*SR); L=L[:end];R=R[:end]
    m=max(abs(L).max(),abs(R).max()); L=np.tanh(L/m*1.4)/np.tanh(1.4)*0.89; R=np.tanh(R/m*1.4)/np.tanh(1.4)*0.89
    st=np.stack([L,R],1); fn=f'musica_s{slide}.wav'
    with wave.open(fn,'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes())
    print('ok',fn,round(len(st)/SR,3),'s')
for s in (1,2,3): make(s)
print('cruce 4,5:1 en',round(T45,2),'s')
