# Builds the sound-effects track for ep03 from library SFX (vidIQ sound library, saved as wav) plus a few
# synthesized originals (helicopter rotor, water drips). Times are seconds on the episode timeline.
# Usage: python3 sfx.py <sfxdir> <out.wav> shots-t0.json cards.json
import numpy as np, subprocess, sys, json, wave
SR=48000; SFXDIR=sys.argv[1]; OUT=sys.argv[2]
SH=json.load(open(sys.argv[3])); CARDS=set(json.load(open(sys.argv[4])))
DUR=SH[-1]+6
def load(n):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'{SFXDIR}/{n}.wav','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,'<i2').astype(float)/32768
S={n:load(n) for n in 'whoosh pop boom buzz lost whoop laugh trombone steps tick click flyby car wind stall sand sparkle breath grunt stamp page'.split()}
rng=np.random.default_rng(5)
def heli(d=4.0):  # original rotor chop: filtered noise, amplitude-modulated at ~13 Hz
    n=int(SR*d); t=np.arange(n)/SR; x=rng.uniform(-1,1,n)
    for _ in range(3): x=np.convolve(x,np.ones(12)/12,'same')
    env=(0.35+0.65*np.maximum(0,np.sin(2*np.pi*13*t))**3)
    return x*env*3*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.6)
def drip():
    t=np.arange(int(SR*.18))/SR; fr=900+1600*np.exp(-t*40)
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.exp(-t*30)*.7
S['heli']=heli(); S['heliL']=heli(6.0); S['drip']=drip()
T=np.zeros(int(SR*DUR))
def at(t,n,g=1.0,rate=1.0):
    s=S[n]
    if rate!=1.0: s=np.interp(np.arange(0,len(s)-1,rate),np.arange(len(s)),s)
    i=int(t*SR); j=min(len(T),i+len(s)); T[i:j]+=s[:j-i]*g
s=lambda i,o=0: SH[i]+o
# soft desert wind bed under every desert shot (not cards, not close-ups)
CLOSE={5,16,20,28,44,61}
for i in range(len(SH)-1):
    if i in CARDS or i in CLOSE or i==2: continue
    a,b=SH[i],SH[i+1]; w=S['wind']; k=0
    while a+k<b:
        seg=w[:int((b-a-k)*SR)]; at(a+k,'wind',.0)  # placeholder keeps API uniform
        i0=int((a+k)*SR); T[i0:i0+len(seg)]+=seg*.14*np.minimum(1,np.arange(len(seg))/2400); k+=len(w)/SR
for i,t0 in enumerate(SH):
    if i: at(t0-.12,'whoosh',.28)
    if i in CARDS: at(t0+.12,'pop',.3)
cues=[
 (s(0,2.2),'boom',.5),(s(0,2.25),'lost',.7),(s(2,.1),'whoop',.4),
 (s(3),'car',.35),(s(4),'stall',.8),(s(4,.6),'buzz',.4),(s(5,.3),'lost',.6),(s(6,.4),'pop',.35),
 (s(9,.3),'boom',.4),(s(10,.2),'whoop',.35),(s(12),'sand',.6),(s(12,2.6),'sand',.5),
 (s(13),'stamp',.7),(s(13,.1),'buzz',.4),(s(15,.4),'tick',.5),(s(16,.4),'laugh',.35),
 (s(17,.3),'sand',.4),(s(18,.3),'pop',.3),(s(20,1.6),'whoop',.3),
 (s(24,.6),'stamp',.6),*[(s(25,.3+k*.45),'drip',.35) for k in range(6)],
 (s(29,.5),'stamp',.55),(s(30,.4),'stamp',.6),(s(30,.6),'trombone',.35),
 (s(31),'sand',.6),(s(31,1.4),'sand',.6),(s(32,.5),'page',.4),
 *[(s(33,.3+k*.5),'drip',.45) for k in range(6)],*[(s(34,.2+k*.35),'drip',.5,1.1) for k in range(6)],
 (s(36),'breath',.7),(s(36,.8),'wind',.25),(s(38,.3),'click',.6),(s(40,.6),'tick',.4),
 (s(41),'boom',.4),(s(41,.1),'buzz',.5),(s(43,.2),'sparkle',.5),(s(44,.5),'stamp',.6),
 (s(47,.3),'laugh',.4),(s(49,.4),'grunt',.6,.8),(s(51,.3),'trombone',.3),
 (s(52),'sand',.5),(s(52,1.3),'sand',.5),(s(53,.4),'sparkle',.6),
 *[(s(54,.3+k*.6),'sparkle',.4) for k in range(5)],(s(54,.5),'heliL',.15),
 (s(55),'heli',.55),(s(55,.4),'boom',.35),(s(56),'heliL',.4),(s(56,.2),'whoop',.5),(s(56,.8),'laugh',.4),
 *[(s(57+k,.5),'pop',.4) for k in range(1,4)],(s(63,.2),'boom',.4),(s(64,.8),'click',.6),(s(64,1.0),'whoop',.3),
]
for c in cues: at(c[0],c[1],c[2],c[3] if len(c)>3 else 1.0)
T=np.tanh(T*1.1)/1.1
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(T,-1,1)*32767).astype('<i2').tobytes()); w.close()
print('cues',len(cues),'peak',np.abs(T).max())
