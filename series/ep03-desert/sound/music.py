# Original background track for ep03, synthesized from scratch (no samples): oud-like plucks in a
# D "hijaz" scale, drone bass, hand-drum (dum/tek) groove, light shaker and a bell hook. 100 BPM.
import numpy as np, sys, wave
SR=44100; BPM=100; B=60/BPM
dur=float(sys.argv[1]) if len(sys.argv)>1 else 240; out=sys.argv[2] if len(sys.argv)>2 else 'music.wav'
N=int(SR*(dur+2)); L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(11)
def f(m): return 440*2**((m-69)/12)
def add(sig,t,pan=0.0,g=1.0):
    i=int(t*SR); j=min(N,i+len(sig))
    if i>=N: return
    s=sig[:j-i]*g; L[i:j]+=s*(1-pan); R[i:j]+=s*(1+pan)
def pluck(m,d=0.7,damp=0.994):  # Karplus-Strong, darker = oud-like
    p=int(SR/f(m)); buf=rng.uniform(-1,1,p); n=int(SR*d); o=np.empty(n)
    for k in range(n):
        o[k]=buf[k%p]; buf[k%p]=damp*0.5*(buf[k%p]+buf[(k+1)%p])
    return o*np.exp(-np.linspace(0,3.5,n))
cache={}
def pl(m):
    if m not in cache: cache[m]=pluck(m)
    return cache[m]
def bell(m,d=1.0):
    t=np.arange(int(SR*d))/SR; fr=f(m)
    return (np.sin(2*np.pi*fr*t)+.3*np.sin(2*np.pi*fr*2.76*t)*np.exp(-t*6))*np.exp(-t*3.5)*np.minimum(1,t*400)
def drone(m,d):
    t=np.arange(int(SR*d))/SR; fr=f(m)
    return (np.sin(2*np.pi*fr*t)+.3*np.sin(2*np.pi*fr*2*t)+.1*np.sin(2*np.pi*fr*3*t))*np.minimum(1,t*8)*np.minimum(1,(d-t)*8).clip(0)
def dum():
    t=np.arange(int(SR*.35))/SR; ph=2*np.pi*np.cumsum(70+60*np.exp(-t*25))/SR
    return np.sin(ph)*np.exp(-t*9)
def tek():
    n=int(SR*.06); x=rng.uniform(-1,1,n); x=np.diff(np.concatenate([[0],x]))
    t=np.arange(n)/SR; return (x*.6+np.sin(2*np.pi*1800*t)*.4)*np.exp(-t*90)
def shaker():
    n=int(SR*.06); x=np.diff(np.concatenate([[0],rng.uniform(-1,1,n)]))
    return x*np.exp(-np.linspace(0,6,n))
DUM,TEK=dum(),tek()
# D hijaz: D Eb F# G A Bb C
CH=[[50,57,62],[55,62,67],[48,55,63],[50,57,62]]   # D, G, Cm(ish), D power voicings
ROOT=[38,43,36,38]
MEL=[[74,None,75,74,72,None,70,69],[67,None,69,70,72,None,70,None],[72,74,75,None,74,72,70,None],[69,70,69,66,62,None,None,None]]
ARP=[0,2,1,2,0,2,1,2]
GROOVE={0:DUM,1.5:TEK,2:TEK,2.5:DUM,3:TEK,3.5:TEK}   # maqsum-like
bars=int(dur/(4*B))+1
for b in range(bars):
    t0=b*4*B; c=b%4; sec=(b//8)%4
    add(drone(ROOT[c],4*B),t0,g=.16)
    for e in range(8):
        te=t0+e*B/2
        add(pl(CH[c][ARP[e]]+12),te,pan=-.3,g=.18*(1 if e%2==0 else .75))
        add(shaker(),te+.01,pan=.45,g=.018)
    for q,s in GROOVE.items():
        add(s,t0+q*B,pan=.1,g=.42 if s is DUM else .16)
    if sec in (1,3):
        for e,m in enumerate(MEL[c]):
            if m: add(pl(m),t0+e*B/2,pan=.2,g=.2); add(bell(m+12),t0+e*B/2,pan=.25,g=.05)
st=np.stack([L,R],1)[:int(SR*dur)]
fade=int(SR*2); st[:fade]*=np.linspace(0,1,fade)[:,None]; st[-fade*2:]*=np.linspace(1,0,fade*2)[:,None]
st/=np.abs(st).max()*1.12
w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes()); w.close()
print('ok',out,dur)
