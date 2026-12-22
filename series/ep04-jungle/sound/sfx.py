# Builds the sound-effects track for ep04 (jungle): library SFX (vidIQ sound library, saved as wav) plus
# synthesized originals: birds, insects, crickets, rain, river, fire, mosquitoes, frog, snake hiss, boat motor.
# Usage: python3 sfx.py <sfxdir> <out.wav> shots-t0.json
import numpy as np, subprocess, sys, json, wave
SR=48000; SFXDIR=sys.argv[1]; OUT=sys.argv[2]
SH=json.load(open(sys.argv[3])); HOOK=float(sys.argv[4]) if len(sys.argv)>4 else 1.8
DUR=SH[-1]+6
def load(n):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'{SFXDIR}/{n}.wav','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,'<i2').astype(float)/32768
S={n:load(n) for n in 'whoosh pop boom buzz lost whoop laugh trombone steps tick click sparkle breath grunt stamp page'.split()}
rng=np.random.default_rng(9)
tt=lambda d:np.arange(int(SR*d))/SR
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def env(n,a=.01,r=.05):
    t=np.arange(n)/SR; d=n/SR; return np.minimum(1,t/a)*np.minimum(1,(d-t)/r).clip(0)
def chirp():
    d=.05+rng.random()*.08; t=tt(d); f0=2200+rng.random()*2200; f1=f0*(.7+rng.random()*.9)
    fr=np.linspace(f0,f1,len(t)); return np.sin(2*np.pi*np.cumsum(fr)/SR)*env(len(t),.005,.02)
def birds(d,dens=3.0):
    x=np.zeros(int(SR*d)); k=0
    while True:
        k+=rng.exponential(1/dens)
        if k>d-.6: break
        n=rng.integers(1,5); g=.15+rng.random()*.25
        for j in range(n):
            c=chirp(); i=int((k+j*.09)*SR); x[i:i+len(c)]+=c[:len(x)-i]*g
    return x
def insects(d,f=5200,am=32):
    n=int(SR*d); w=rng.uniform(-1,1,n); band=lp(w,4)-lp(w,12)
    t=np.arange(n)/SR; return band*(.5+.5*np.sin(2*np.pi*am*t))*(.6+.4*np.sin(2*np.pi*.23*t))*env(n,.8,.8)
def crickets(d):
    t=tt(d); s=np.sin(2*np.pi*4600*t)*(np.sin(2*np.pi*28*t)>0.3)*(np.sin(2*np.pi*1.1*t)>-.2)
    return s*.35*env(len(t),.5,.5)
def rain(d):
    n=int(SR*d); w=rng.uniform(-1,1,n); x=lp(w,3)*.5
    for _ in range(int(d*90)):
        i=rng.integers(0,n-400); x[i:i+300]+=np.sin(np.arange(300)*.6)*np.exp(-np.arange(300)/50)*rng.random()*.8
    return x*env(n,.6,.6)
def river(d):
    n=int(SR*d); w=rng.uniform(-1,1,n); x=lp(w,24)*3; t=np.arange(n)/SR
    return x*(.7+.3*np.sin(2*np.pi*.4*t))*env(n,.6,.6)
def fire(d):
    n=int(SR*d); x=lp(rng.uniform(-1,1,n),40)*1.5
    for _ in range(int(d*14)):
        i=rng.integers(0,n-500); x[i:i+400]+=rng.uniform(-1,1,400)*np.exp(-np.arange(400)/40)*rng.random()
    return x*env(n,.3,.4)
def mosquito(d):
    t=tt(d); fr=560+25*np.sin(2*np.pi*5*t)+40*np.sin(2*np.pi*.7*t); ph=np.cumsum(fr)/SR
    saw=2*(ph%1)-1; return (lp(saw,3))*.35*(.6+.4*np.sin(2*np.pi*1.3*t))*env(len(t),.3,.3)
def croak():
    t=tt(.35); pulse=(np.sin(2*np.pi*38*t)>.6).astype(float); return lp(pulse*np.sin(2*np.pi*320*t),3)*env(len(t),.02,.1)*1.2
def hiss(d=.9):
    n=int(SR*d); w=rng.uniform(-1,1,n); return (w-lp(w,6))*env(n,.08,.3)*.8
def motor(d):
    t=tt(d); fr=72+6*np.sin(2*np.pi*.5*t); ph=np.cumsum(fr)/SR; saw=2*(ph%1)-1
    return (lp(saw,6)*.8+lp(rng.uniform(-1,1,len(t)),12)*.4)*(.8+.2*np.sin(2*np.pi*9*t))*env(len(t),.6,.8)
def squawk():
    t=tt(.3); fr=1300+500*np.sin(2*np.pi*14*t); s=np.sign(np.sin(2*np.pi*np.cumsum(fr)/SR))
    return lp(s,3)*np.minimum(1,t*80)*np.exp(-t*5)*.5
def growl(d=1.4):
    n=int(SR*d); t=np.arange(n)/SR; return lp(rng.uniform(-1,1,n),60)*4*(.5+.5*np.sin(2*np.pi*7*t))*env(n,.3,.5)
def crackle(): return fire(.6)
S.update(croak=croak(),hiss=hiss(),squawk=squawk(),growl=growl())
T=np.zeros(int(SR*DUR))
def put(t,s,g=1.0):
    i=int(t*SR); j=min(len(T),i+len(s))
    if i<len(T): T[i:j]+=s[:j-i]*g
def at(t,n,g=1.0,rate=1.0):
    s=S[n]
    if rate!=1.0: s=np.interp(np.arange(0,len(s)-1,rate),np.arange(len(s)),s)
    put(t,s,g)
s=lambda i,o=0: SH[i]+o
span=lambda i:(SH[i],SH[i+1] if i+1<len(SH) else SH[i]+5)
CARDS={2,8,11,13,19,22,27,31,36,38,40,42,50,51,52,53,55,56,57}; MAP={7}; FACES={6,25,54}
NIGHT={34,35}; RAIN={14,15}; RIVER={12,16,37,39,41,43,44,45,46,47,48,49}; DUSK={9,16,17,26,29,30,32,33}
# ambience beds (contiguous runs of jungle shots so they don't restart at every cut)
for i in range(len(SH)):
    if i in CARDS or i in MAP: continue
    a,b=span(i); d=b-a+.3
    if i in NIGHT: put(a,crickets(d),.08); put(a,insects(d,am=45),.05)
    elif i in RAIN: put(a,rain(d),.22)
    else:
        put(a,birds(d,2.2 if i not in DUSK else 1.2),.12 if i not in FACES else .07); put(a,insects(d),.035)
    if i in RIVER: put(a,river(d),.12 if i not in {16} else .07)
for i,t0 in enumerate(SH):
    if i: at(t0-.12,'whoosh',.25)
    if i in CARDS: at(t0+.12,'pop',.28)
WALK={3:(0,1),5:(0,.6),9:(0,1),12:(0,.5),37:(0,1),39:(0,1),43:(0,1),44:(0,.9)}
for i,(p0,p1) in WALK.items():
    a,b=span(i); d=b-a; k=a+p0*d; step=.42 if i!=5 else .27
    while k<a+p1*d-.1: at(k,'tick',.18,.7); k+=step
H=HOOK
cues=[
 (s(0,H),'boom',.5),(s(0,H+.05),'lost',.7),(s(0,H+.3),'squawk',.4),(s(1,.4),'squawk',.25),(s(2,.1),'whoop',.4),
 (s(4,.2),'sparkle',.5),(s(5,.2),'whoop',.25),(s(6,.4),'pop',.35),(s(7,.6),'tick',.5),
 (s(10),'boom',.45),(s(10,.05),'stamp',.6),(s(13,.2),'buzz',.35),(s(14,.4),'laugh',.3),
 (s(17,.4),'breath',.4),(s(18,.3),'buzz',.25),(s(21),'boom',.4),(s(21,.3),'croak',.6),(s(21,1.1),'croak',.5),(s(22,.6),'croak',.5),
 (s(23,.6),'click',.5),*[(s(24,.2+k*.45),'stamp',.35,1.3) for k in range(5)],(s(24,.5),'hiss',.5),(s(25,.2),'breath',.5),(s(26,.5),'growl',.35),
 (s(27,.5),'trombone',.25),(s(28,.4),'sparkle',.5),(s(30),'boom',.35),(s(30,.3),'hiss',.5),
 *[(s(32,.3+k*.5),'stamp',.4) for k in range(5)],*[(s(33,.3+k*.35),'page',.3) for k in range(4)],(s(33,1.9),'whoop',.25),
 (s(34,.4),'breath',.45),(s(34,1.2),'growl',.25),(s(36,.5),'pop',.3),(s(38,.4),'sparkle',.4),(s(40,.6),'tick',.4),
 (s(41),'boom',.4),(s(42,.4),'buzz',.25),(s(46,.3),'sparkle',.5),(s(47),'boom',.35),(s(48,.5),'laugh',.4),(s(48,.2),'whoop',.35),
 (s(49,.2),'whoop',.5),(s(49,.8),'laugh',.4),*[(s(50+k,.5),'pop',.4) for k in range(1,4)],(s(56,.2),'boom',.4),(s(57,.8),'click',.6),(s(57,1.0),'whoop',.3),
]
for c in cues: at(c[0],c[1],c[2],c[3] if len(c)>3 else 1.0)
# synthesized beds tied to shots
a,b=span(18); put(a+.2,mosquito(b-a),.32); a,b=span(20); put(a,mosquito(b-a),.18); a,b=span(1); put(a+1,mosquito(1.5),.08)
for i in (15,): a,b=span(i); [put(a+.3+k*.4,np.sin(2*np.pi*1400*tt(.08))*np.exp(-tt(.08)*50),.3) for k in range(int((b-a)/.4))]
for i in (16,17,35,45,46,47,48,49):
    a,b=span(i); put(a,fire(b-a+.2),.14)
a,b=span(16); put(a,lp(rng.uniform(-1,1,int(SR*(b-a))),8)*.3*env(int(SR*(b-a)),.5,.5),.3)  # boiling hiss
a,_=span(47); _,b=span(49); put(a+.1,motor(b-a),.22)
T=np.tanh(T*1.1)/1.1
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(T,-1,1)*32767).astype('<i2').tobytes()); w.close()
print('cues',len(cues),'peak',np.abs(T).max())
