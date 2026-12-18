# Original background track, synthesized from scratch (no samples): light ukulele-style
# plucks, soft bass, glockenspiel hook, shaker and soft kick. C major, 104 BPM.
import numpy as np, sys, wave
SR=44100; BPM=104; B=60/BPM
dur=float(sys.argv[1]) if len(sys.argv)>1 else 252; out=sys.argv[2] if len(sys.argv)>2 else 'music.wav'
N=int(SR*(dur+2)); L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(7)
def f(m): return 440*2**((m-69)/12)
def add(sig,t,pan=0.0,g=1.0):
    i=int(t*SR); j=min(N,i+len(sig))
    if i>=N: return
    s=sig[:j-i]*g; L[i:j]+=s*(1-pan)/1; R[i:j]+=s*(1+pan)/1
def pluck(m,d=0.9):  # Karplus-Strong
    p=int(SR/f(m)); buf=rng.uniform(-1,1,p); n=int(SR*d); o=np.empty(n)
    for k in range(n):
        o[k]=buf[k%p]; buf[k%p]=0.996*0.5*(buf[k%p]+buf[(k+1)%p])
    return o*np.exp(-np.linspace(0,3,n))
cache={}
def pl(m):
    if m not in cache: cache[m]=pluck(m)
    return cache[m]
def bell(m,d=1.2):
    t=np.arange(int(SR*d))/SR; fr=f(m)
    return (np.sin(2*np.pi*fr*t)+.35*np.sin(2*np.pi*fr*2.76*t)*np.exp(-t*6)+.15*np.sin(2*np.pi*fr*5.4*t)*np.exp(-t*12))*np.exp(-t*3.2)*np.minimum(1,t*400)
def bass(m,d):
    t=np.arange(int(SR*d))/SR; fr=f(m)
    return (np.sin(2*np.pi*fr*t)+.25*np.sin(4*np.pi*fr*t))*np.minimum(1,t*60)*np.exp(-t*1.2)*np.minimum(1,(d-t)*30).clip(0)
def kick():
    t=np.arange(int(SR*.3))/SR; ph=2*np.pi*np.cumsum(50+90*np.exp(-t*30))/SR
    return np.sin(ph)*np.exp(-t*12)
def shaker():
    n=int(SR*.07); x=rng.uniform(-1,1,n); x=np.diff(np.concatenate([[0],x]))
    return x*np.exp(-np.linspace(0,6,n))*np.minimum(1,np.arange(n)/200)
K=kick()
# chords: C, Am, F, G (voicings as midi)
CH=[[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67]]
ROOT=[36,33,41,43]
MEL=[[76,None,79,76,74,None,72,None],[72,None,76,None,74,72,69,None],[69,None,72,74,76,None,77,76],[74,None,71,None,74,None,None,None]]
STRUM=[1,0,1,1,0,1,1,0]  # 8th-note strum pattern
bars=int(dur/(4*B))+1
for b in range(bars):
    t0=b*4*B; c=b%4; sec=(b//8)%4  # sections change density
    for e in range(8):
        te=t0+e*B/2
        if STRUM[e]:
            for k,m in enumerate(CH[c]):
                add(pl(m),te+k*0.012,pan=-.3,g=.16*(1 if e%2==0 else .8))
        add(shaker(),te,pan=.4,g=.022*(1.3 if e%2 else .8))
    for q in range(4):
        if q in (0,2): add(K,t0+q*B,g=.35)
    add(bass(ROOT[c],2*B*.95),t0); add(bass(ROOT[c]+(7 if c!=1 else 7),2*B*.95),t0+2*B)
    if sec in (1,3):  # glockenspiel hook on alternate sections
        for e,m in enumerate(MEL[c]):
            if m: add(bell(m),t0+e*B/2,pan=.25,g=.12)
st=np.stack([L,R],1)[:int(SR*dur)]
fade=int(SR*2); st[:fade]*=np.linspace(0,1,fade)[:,None]; st[-fade*2:]*=np.linspace(1,0,fade*2)[:,None]
st/=np.abs(st).max()*1.12
w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes()); w.close()
print('ok',out,dur)
