# Builds the sound-effects track for ep02 from library SFX (scratchpad/sfx/*.wav) plus a few
# synthesized originals (notification chime, sparks). Times are seconds on the episode timeline.
import numpy as np, subprocess, sys, json, wave
SR=48000; SFXDIR=sys.argv[1]; OUT=sys.argv[2]; DUR=252.0
def load(n):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'{SFXDIR}/{n}.wav','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,'<i2').astype(float)/32768
S={n:load(n) for n in 'whoosh pop lost buzz laugh whoop crowd trombone steps ching static page stamp tick flyby click boom car'.split()}
rng=np.random.default_rng(3)
def bell(m,d=.6):
    t=np.arange(int(SR*d))/SR; f=440*2**((m-69)/12)
    return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*20))*np.exp(-t*7)*np.minimum(1,t*800)
def chime(shift=0):  # original 3-note phone-style notification (not any real ringtone)
    o=np.zeros(int(SR*.8))
    for k,m in enumerate([84,88,91]):
        b=bell(m+shift); i=int(k*.085*SR); o[i:i+len(b)]+=b[:len(o)-i]
    return o*.5
S['chime']=chime()
def sparks(d=1.8):
    o=np.zeros(int(SR*d))
    for _ in range(40):
        i=rng.integers(0,len(o)-2000); n=rng.integers(200,1500)
        o[i:i+n]+=rng.uniform(-1,1,n)*np.exp(-np.linspace(0,5,n))*rng.uniform(.3,1)
    return o*.6
S['sparks']=sparks()
T=np.zeros(int(SR*DUR))
def at(t,n,g=1.0,rate=1.0):
    s=S[n] if callable(S[n])==False else S[n]
    if rate!=1.0: s=np.interp(np.arange(0,len(s)-1,rate),np.arange(len(s)),s)
    i=int(t*SR); j=min(len(T),i+len(s)); T[i:j]+=s[:j-i]*g
SH=json.load(open(sys.argv[3]))  # shot start times
CARDS=set(json.load(open(sys.argv[4])))
for i,t0 in enumerate(SH):
    if i: at(t0-.12,'whoosh',.28)               # every cut gets a soft whoosh
    if i in CARDS: at(t0+.12,'pop',.3)          # card art pops in
s=lambda i,o=0: SH[i]+o
cues=[
 (2.17,'lost',.9),(2.25,'buzz',.5),(s(1),'boom',.55),
 (s(3,.3),'pop',.35),(s(3,1.1),'pop',.35),(s(3,1.9),'pop',.35),
 (s(4,.2),'car',.25),(s(7,.3),'flyby',.18),(s(11),'boom',.6),(s(11,.3),'static',.4),
 *[(s(12,.4+k*.16),'tick',.6) for k in range(10)],
 (s(13),'sparks',.55),(s(13,.1),'static',.35),(s(14,1.0),'buzz',.4),
 (s(16,.1),'page',.6),(s(17,.5),'click',.6),(s(18,.15),'lost',.8),(s(18,.5),'buzz',.5),
 *[(s(19,.3+k*.35),'tick',.45) for k in range(7)],
 (s(20,.4),'chime',.35),(s(22,.6),'pop',.35),(s(23),'steps',.5),(s(24,.2),'buzz',.8),
 (s(25,.2),'car',.25),(s(26),'steps',.5),(s(26,.9),'steps',.4),(s(26,.2),'crowd',.18),
 (s(27,.05),'boom',.5),(s(27,.15),'buzz',.7),(s(28,.4),'ching',.45),(s(29,.4),'chime',.35),
 (s(30,.3),'static',.35),(s(32,.25),'trombone',.45),(s(33,.3),'page',.5),
 (s(34),'static',.4),(s(34,.8),'static',.3),(s(35,.1),'whoop',.4),(s(36,.4),'static',.25),
 (s(41,.4),'buzz',.4),(s(43,.1),'boom',.5),(s(44,.6),'stamp',.6),(s(44,1.6),'stamp',.45),
 (s(45,.4),'pop',.35),(s(45,1.2),'pop',.35),(s(45,2.0),'pop',.35),(s(46,.3),'page',.5),
 *[(s(47,.3+k*.5),'tick',.55) for k in range(6)],
 (s(48,.2),'flyby',.6),(s(49),'steps',.4),(s(50,.1),'page',.6),
 *[(s(52,.3+k*1.1),'click',.5) for k in range(2)],(s(53,.8),'chime',.3),
 (s(55,.4),'page',.5),(s(56,.3),'laugh',.6),(s(57,.1),'whoop',.45),(s(57,1.1),'laugh',.55),
 (s(59,.4),'laugh',.35),
 *[(s(60+k,.5),'pop',.4) for k in range(6)],(s(66,.4),'pop',.35),
 (s(67,.1),'page',.6),(s(68),'steps',.5),(s(68,1.2),'steps',.45),(s(69,.5),'page',.4),
 (s(70,.1),'crowd',.45),(s(70,.6),'laugh',.5),
 (208.219,'boom',.5),(208.219,'chime',.6),
 *[(s(72,k*.13),'chime',.45,1+((k*5)%7-3)*.04) for k in range(28)],
 *[(s(73,.3+k*.4),'chime',.25,1.06) for k in range(4)],
 (s(75,2.0),'click',.8),(s(76,.5),'pop',.35),
 *[(s(77+k,.6),'pop',.35) for k in range(4)],(s(82,.4),'pop',.35),(s(83,.1),'flyby',.3),
 (s(84,.8),'click',.6),(s(84,1.0),'whoop',.3),
]
for c in cues: at(c[0],c[1],c[2],c[3] if len(c)>3 else 1.0)
T=np.tanh(T*1.1)/1.1
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(T,-1,1)*32767).astype('<i2').tobytes()); w.close()
print('cues',len(cues),'peak',np.abs(T).max())
