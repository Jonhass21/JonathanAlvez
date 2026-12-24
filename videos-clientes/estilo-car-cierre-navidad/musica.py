# Música original del cierre, sintetizada por código. Uso: python3 musica.py salida.wav
import numpy as np, sys, wave
SR=48000;N=int(7.5*SR);B=.46;S0=2.55   # S0 = se enciende la estrella (tiempo 1)
rg=np.random.default_rng(4);seco=np.zeros((N+SR*3,2));env=np.zeros_like(seco)
def pon(x,t,v,pan=0,rev=.25):
    i=int(t*SR);k=min(len(x),len(seco)-i);e=x[:k,None]*v*np.array([1-max(0,pan),1+min(0,pan)]);seco[i:i+k]+=e;env[i:i+k]+=e*rev
def lp(x,f):
    F=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(F/(1+(q/f)**4),len(x))
def hp(x,f):return x-lp(x,f)
hz=lambda m:440*2**((m-71)/12)   # un tono abajo del Do escrito
def cuerda(m,d=2.2,br=3800):      # cuerda pulsada cálida: armónicos con caída propia
    t=np.arange(int(d*SR))/SR;f=hz(m);x=0
    for k in range(1,14):
        if f*k<12000:x=x+np.sin(2*np.pi*f*k*np.sqrt(1+.00025*k*k)*t+k)*np.sin(np.pi*k*.19)/k**1.05*np.exp(-t*(1.6+.75*k))
    x=x+lp(rg.normal(size=len(t)),2500)*np.exp(-t*160)*.25
    x*=np.minimum(1,t/.002)*np.minimum(1,(d-t)/.05);return lp(x,br)
def bajo(m,d=.42):
    t=np.arange(int(d*SR))/SR;f=hz(m);return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-6*t))*np.exp(-2.6*t)*np.minimum(1,t/.006)*np.minimum(1,(d-t)/.04)
def bombo():
    t=np.arange(int(.32*SR))/SR;return np.sin(2*np.pi*(52*t+3.2*(1-np.exp(-t*32))))*np.exp(-t*13)
def palma():
    t=np.arange(int(.25*SR))/SR;e=sum(np.where(t>=o,np.exp(-np.maximum(0,t-o)*(150 if o<.02 else 26)),0) for o in(0,.009,.02));return hp(lp(rg.normal(size=len(t)),5200),900)*e
def cascabel(a=1):                # sonajero de cuero: ruido filtrado, sin tono de campana
    t=np.arange(int(.13*SR))/SR;return hp(rg.normal(size=len(t)),5500)*np.exp(-t*36)*np.minimum(1,t/.006)*a
def pad(ns,d):
    t=np.arange(int(d*SR))/SR;x=sum(np.sin(2*np.pi*hz(n)*k*t*(1+c*.0015)+c+k)/k**1.8 for n in ns for k in(1,2,3) for c in(-1,1));return lp(x,2200)*np.minimum(1,t/.12)*np.minimum(1,(d-t)/.35)
b=lambda k:S0+k*B
# subida: el arpegio trepa con la luz
for i,m in enumerate([55,60,62,64,67,69,72,74,76,79]):pon(cuerda(m),b(-5+i*.5),.17+.022*i,-.4+.08*i,.35)
for i in range(20):pon(cascabel(),b(-5+i*.25),.012+.0032*i,.25)
for i,m in enumerate([43,43,45,47,43]):pon(bajo(m),b(-5+i),.10+.03*i,0,.05)
t=np.arange(int(5*B*SR))/SR;pon(hp(lp(rg.normal(size=len(t)),3500),500)*(t/t[-1])**3,b(-5),.10,0,.3)
# llegada y groove
for k,d,ns,r in[(0,2,[60,64,67],36),(2,2,[60,65,69],41),(4,3,[59,62,67],43),(7,3,[60,64,67,72],36)]:
    pon(pad(ns,d*B+.35 if k<7 else 2.2),b(k),.035,0,.5)
    for j in range(d if k<7 else 1):
        for h,n in enumerate(ns):pon(cuerda(n),b(k+j+(.0 if j==0 else 0))+h*.012,.17,-.35+h*.25,.3)
        pon(bajo(r+(7 if j%2 else 0),.42 if k<7 else 1.6),b(k+j),.34,0,.04)
for k in range(8):pon(bombo(),b(k),.6,0,.03)
for k in(1,3,5,6,6.5):pon(palma(),b(k),.15 if k!=6.5 else .10,.1,.35)
for i in range(28):pon(cascabel(),b(i*.25),.075 if i%4==2 else .045 if i%2==0 else .025,.25)
for k,m in[(0,84),(.5,83),(1,84),(1.5,79),(2,81),(2.5,84),(3,81),(4,83),(4.5,79),(5,83),(5.5,86),(6,88),(6.5,86),(7,84),(7,79)]:pon(cuerda(m,2.6,5200),b(k),.36,.15,.4)
# paso del auto: aire filtrado
t=np.arange(int(.9*SR))/SR;pon(hp(lp(rg.normal(size=len(t)),1500),180)*np.exp(-((t-.3)/.16)**2),3.0,.13,-.2,.3)
# sala
L=int(1.5*SR);tt=np.arange(L)/SR
for c in(0,1):
    ir=lp(rg.normal(size=L),4200)*np.exp(-tt*4.2);ir/=np.sqrt((ir**2).sum());n=len(seco)+L
    seco[:,c]+=np.fft.irfft(np.fft.rfft(env[:,c],n)*np.fft.rfft(ir,n),n)[:len(seco)]*.6
x=np.tanh(seco[:N]*.8);T=np.arange(N)/SR;x*=np.clip((7.48-T)/.9,0,1)[:,None]**1.3
x*=.78/np.abs(x).max()
w=wave.open(sys.argv[1],'wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
