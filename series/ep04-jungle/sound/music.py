# Original background track for ep04 (jungle), synthesized from scratch (no samples):
# marimba in C-major pentatonic, log drums, shakers, soft pad and a bird-whistle hook. 104 BPM.
import numpy as np, sys, wave
SR=44100; BPM=104; B=60/BPM
dur=float(sys.argv[1]) if len(sys.argv)>1 else 200; out=sys.argv[2] if len(sys.argv)>2 else 'music.wav'
N=int(SR*(dur+3)); L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(4)
def f(m): return 440*2**((m-69)/12)
def add(sig,t,pan=0.0,g=1.0):
    i=int(t*SR); j=min(N,i+len(sig))
    if i>=N: return
    s=sig[:j-i]*g; L[i:j]+=s*(1-pan); R[i:j]+=s*(1+pan)
cache={}
def marimba(m,d=.6):
    if (m,d) in cache: return cache[(m,d)]
    t=np.arange(int(SR*d))/SR; fr=f(m)
    s=(np.sin(2*np.pi*fr*t)*np.exp(-t*7)+.35*np.sin(2*np.pi*fr*4*t)*np.exp(-t*30)+.12*np.sin(2*np.pi*fr*10*t)*np.exp(-t*60))*np.minimum(1,t*800)
    cache[(m,d)]=s; return s
def logdrum(m):
    t=np.arange(int(SR*.4))/SR; fr=f(m)*(1+.3*np.exp(-t*40))
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*11)
def kick():
    t=np.arange(int(SR*.3))/SR; ph=2*np.pi*np.cumsum(55+80*np.exp(-t*30))/SR
    return np.sin(ph)*np.exp(-t*10)
def shaker(g=1):
    n=int(SR*.07); x=np.diff(np.concatenate([[0],rng.uniform(-1,1,n)]))
    return x*np.exp(-np.linspace(0,5,n))*np.minimum(1,np.linspace(0,8,n))*g
def pad(ms,d):
    t=np.arange(int(SR*d))/SR; s=np.zeros_like(t)
    for m in ms:
        for det in (-.12,.12): s+=np.sin(2*np.pi*f(m+det)*t)
    return s/len(ms)*np.minimum(1,t/.6)*np.minimum(1,(d-t)/.6).clip(0)
def whistle(m,d=.35):  # bird-like slide up
    t=np.arange(int(SR*d))/SR; fr=f(m)*(1+.12*np.minimum(1,t/.08))*(1+.02*np.sin(2*np.pi*9*t))
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.minimum(1,t*60)*np.exp(-t*4)
KICK=kick()
# C pentatonic: C D E G A
CH=[[60,64,67],[57,60,64],[62,67,69],[55,60,64]]   # C, Am, Dsus, G/C
BASS=[36,33,38,31]
ARP=[0,1,2,1,0,2,1,2]
MEL=[[79,None,76,79,81,None,79,76],[76,None,74,72,74,None,None,None],[74,76,79,None,81,79,76,None],[72,74,72,69,67,None,None,None]]
bars=int(dur/(4*B))+1
for b in range(bars):
    t0=b*4*B; c=b%4; sec=(b//8)%4
    add(pad([m-12 for m in CH[c]],4*B),t0,g=.05)
    add(logdrum(BASS[c]+12),t0,g=.35); add(logdrum(BASS[c]+19),t0+1.5*B,pan=.2,g=.22); add(logdrum(BASS[c]+12),t0+2.5*B,g=.25)
    add(KICK,t0,g=.35); add(KICK,t0+2*B,g=.3)
    for e in range(8):
        te=t0+e*B/2
        add(marimba(CH[c][ARP[e]]),te,pan=-.35,g=.16*(1 if e%2==0 else .7))
        add(shaker(.022 if e%2 else .03),te+.005,pan=.5)
        add(shaker(.015),te+B/4,pan=.55)
    if sec in (1,3):
        for e,m in enumerate(MEL[c]):
            if m: add(marimba(m,.5),t0+e*B/2,pan=.25,g=.17)
    if b%4==2: add(whistle(91),t0+3*B,pan=-.6,g=.05); add(whistle(93),t0+3.4*B,pan=-.6,g=.04)
st=np.stack([L,R],1)[:int(SR*dur)]
fade=int(SR*2); st[:fade]*=np.linspace(0,1,fade)[:,None]; st[-fade*2:]*=np.linspace(1,0,fade*2)[:,None]
st/=np.abs(st).max()*1.12
w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes()); w.close()
print('ok',out,dur)
