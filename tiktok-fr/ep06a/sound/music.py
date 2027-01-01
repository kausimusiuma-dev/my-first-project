# Original background track for ep06 (week without electricity), synthesized from scratch (no samples):
# soft music-box/celesta arpeggios in E minor, warm pad, sub bass, light brush pulse and storm wind. 78 BPM.
# From the moment the light returns the music moves to the relative major for a warmer mood.
import numpy as np, sys, wave
SR=44100; BPM=78; TR=2; B=60/BPM
dur=float(sys.argv[1]) if len(sys.argv)>1 else 200; out=sys.argv[2] if len(sys.argv)>2 else 'music.wav'
warm_at=float(sys.argv[3]) if len(sys.argv)>3 else dur*.8
N=int(SR*(dur+3)); L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(11)
def f(m): return 440*2**((m+TR-69)/12)
def add(sig,t,pan=0.0,g=1.0):
    i=int(t*SR); j=min(N,i+len(sig))
    if i>=N: return
    s=sig[:j-i]*g; L[i:j]+=s*(1-pan); R[i:j]+=s*(1+pan)
cache={}
def bell(m,d=1.6):
    if (m,d) in cache: return cache[(m,d)]
    t=np.arange(int(SR*d))/SR; fr=f(m)
    s=(np.sin(2*np.pi*fr*t)*np.exp(-t*2.2)+.4*np.sin(2*np.pi*fr*2.76*t)*np.exp(-t*6)+.15*np.sin(2*np.pi*fr*5.4*t)*np.exp(-t*12))*np.minimum(1,t*600)
    cache[(m,d)]=s; return s
def pad(ms,d):
    t=np.arange(int(SR*d))/SR; s=np.zeros_like(t)
    for m in ms:
        for det in (-.1,.1): s+=np.sin(2*np.pi*f(m+det)*t)+.3*np.sin(2*np.pi*f(m+det)*2*t)
    return s/len(ms)*np.minimum(1,t/1.2)*np.minimum(1,(d-t)/1.2).clip(0)
def sub(m,d):
    t=np.arange(int(SR*d))/SR; return np.sin(2*np.pi*f(m)*t)*np.minimum(1,t/.05)*np.exp(-t*1.2)
def brush(g=1):
    n=int(SR*.18); x=rng.uniform(-1,1,n); x=np.convolve(x,np.ones(6)/6,'same')-np.convolve(x,np.ones(30)/30,'same')
    return x*np.exp(-np.linspace(0,6,n))*g
# wind bed
n=int(SR*(dur+3)); w=rng.uniform(-1,1,n); 
for k in (200,60): w=np.convolve(w,np.ones(k)/k,'same')
lfo=.5+.5*np.sin(np.arange(n)/SR*2*np.pi*.07); L+=w*lfo*1.6; R+=np.roll(w,4000)*lfo*1.6
COLD=[[62,65,69],[58,62,65],[60,64,67],[57,61,64]]   # Dm Bb C A
WARM=[[65,69,72],[60,64,67],[62,65,69],[58,62,65]]   # F C Dm Bb
ARP=[0,1,2,1,2,1,0,1]
MELC=[[74,None,72,None,69,None,None,None],[70,None,69,None,65,None,None,None],[72,None,74,None,76,None,72,None],[73,None,None,None,69,None,None,None]]
MELW=[[77,None,76,None,72,None,None,None],[72,None,74,None,76,None,None,None],[77,None,79,None,81,None,77,None],[74,None,None,None,72,None,None,None]]
bars=int(dur/(4*B))+1
for b in range(bars):
    t0=b*4*B; c=b%4; warm=t0>=warm_at; CH=WARM if warm else COLD; MEL=MELW if warm else MELC; sec=(b//8)%2
    add(pad([m-12 for m in CH[c]],4*B+1),t0,g=.07)
    add(sub(CH[c][0]-24,4*B),t0,g=.22)
    for e in range(8):
        add(bell(CH[c][ARP[e]]+12,1.2),t0+e*B/2,pan=-.3+.6*(e%2),g=.07*(1 if e%2==0 else .7))
    add(brush(.05),t0+B); add(brush(.05),t0+3*B)
    if sec==1:
        for e,m in enumerate(MEL[c]):
            if m: add(bell(m+12,2.2),t0+e*B/2,pan=.15,g=.11)
st=np.stack([L,R],1)[:int(SR*dur)]
fade=int(SR*2); st[:fade]*=np.linspace(0,1,fade)[:,None]; st[-fade*2:]*=np.linspace(1,0,fade*2)[:,None]
st/=np.abs(st).max()*1.12
w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st*32767).astype('<i2').tobytes()); w.close()
print('ok',out,dur)
