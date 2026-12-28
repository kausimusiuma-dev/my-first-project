# Sound-effects track for ep08 (avalanche): library SFX (vidIQ sound library, saved as wav) + synthesized originals
# (mountain wind, avalanche rumble, snow crunch, beacon beeps, digging, helicopter). Usage: python3 sfx.py <sfxdir> <out.wav> <timeline.json>
import numpy as np, subprocess, sys, json, wave
SR=48000; SFXDIR=sys.argv[1]; OUT=sys.argv[2]; SH=json.load(open(sys.argv[3]))
DUR=SH[-1]['t1']+3
def load(n):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'{SFXDIR}/{n}.wav','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,'<i2').astype(float)/32768
S={n:load(n) for n in 'whoosh pop boom stamp sparkle click tick ching page breath lost wind whoop'.split()}
rng=np.random.default_rng(7); out=np.zeros(int(SR*(DUR+2)))
tt=lambda d:np.arange(int(SR*d))/SR
def put(x,t,g):
    i=int(t*SR); j=min(len(out),i+len(x)); 
    if i<len(out) and i>=0: out[i:j]+=x[:j-i]*g
def noise(d,k1,k2):
    w=rng.uniform(-1,1,int(SR*d)); return np.convolve(w,np.ones(k1)/k1,'same')-np.convolve(w,np.ones(k2)/k2,'same')
def hiss(d): x=noise(d,2,8); return x*np.minimum(1,tt(d)/.3)*np.minimum(1,(d-tt(d))/.5).clip(0)
def crackle(d):
    x=np.zeros(int(SR*d))
    for _ in range(int(d*14)):
        i=rng.integers(0,len(x)-400); x[i:i+300]+=rng.uniform(-1,1,300)*np.exp(-np.arange(300)/40)*rng.uniform(.2,1)
    return x
def drip():
    t=tt(.12); return np.sin(2*np.pi*np.cumsum(900+1400*np.exp(-t*40))/SR)*np.exp(-t*40)
def knock():
    t=tt(.15); return (np.sin(2*np.pi*120*t)+.5*noise(.15,3,20)[:len(t)])*np.exp(-t*45)
def splash(d=1.2):
    x=noise(d,2,30); t=tt(d); return x*np.exp(-t*3.5)*np.minimum(1,t/.01)
def lap(d):
    x=noise(d,20,200); t=tt(d); return x*(.6+.4*np.sin(2*np.pi*.7*t))*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.4).clip(0)
def scrape(d):
    x=noise(d,3,12); t=tt(d); return x*(.5+.5*np.abs(np.sin(2*np.pi*1.2*t)))*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.3).clip(0)
mix_=lambda a,b,k:a+(b-a)*min(1,max(0,k))
def rumble(d):
    x=noise(d,60,400); t=tt(d); return x*np.minimum(1,t/.8)*np.minimum(1,(d-t)/.8).clip(0)*(1+.3*np.sin(2*np.pi*3*t))*4
def whumpf():
    t=tt(.5); return (np.sin(2*np.pi*55*t)+.6*noise(.5,30,200)[:len(t)]*3)*np.exp(-t*7)
def beep(f=2900,d=.09):
    t=tt(d); return np.sin(2*np.pi*f*t)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.01).clip(0)
def crunch():
    x=noise(.14,2,6); t=tt(.14); return x*np.exp(-t*30)
def dig():
    return np.concatenate([noise(.25,2,14)*np.exp(-tt(.25)*9),np.zeros(int(SR*.1))])
def heli(d):
    t=tt(d); ch=(np.sin(2*np.pi*11*t)>.3).astype(float); x=noise(d,20,120)*ch*3+np.sin(2*np.pi*70*t)*ch*.4
    return x*np.minimum(1,t/1.0)
STAMP_CARDS={'speed','concrete','calm','sign','gully','cornice','whumpf','shovel','myth1b','myth2b','myth3b','myth4b','q1a','q2a','q4a'}
for i,s in enumerate(SH):
    t0,sc,o=s['t0'],s['scene'],s['o']; k=o.get('k',''); d=s['t1']-t0
    if s.get('P') and i>0: put(S['whoosh'],t0-.25,.35)
    elif i>0: put(S['page'] if sc=='card' else S['whoosh'],t0-.05,.10 if sc=='card' else .12)
    if sc=='card':
        if k in STAMP_CARDS: put(S['stamp'],t0+.6,.3)
        if k in ('title','myth','quiz','golden','kit','how'): put(S['boom'],t0+.1,.25)
        if k in ('q1a','q2a','q3a','q4a','score','sub'): put(S['ching'],t0+.3,.3)
        if k=='minutes': [put(S['tick'],t0+j*.5,.22) for j in range(int(d*2))]
        if k=='sub': put(S['click'],t0+.8,.5); put(S['sparkle'],t0+1.2,.3)
        if k in ('beacon','kitbeacon'): [put(beep(),t0+.3+j*mix_(.6,.2,j/(d*3)),.25) for j in range(int(d*3))]
        if k=='shout': put(S['whoop'],t0+.2,.2)
        if k=='whumpf': put(whumpf(),t0+.3,.6)
        if k in ('title','speed','myth2'): put(rumble(min(d,3)),t0,.25)
        if k in ('chance','chance2','trio','self','forecast','snowfall','airbag'): put(S['pop'],t0+.15,.25)
        if k=='call': put(S['lost'],t0+.2,.12)
        if k=='probe': [put(crunch(),t0+.3+j*.8,.3) for j in range(int(d/.8))]
    if sc=='mount':
        put(S['wind'],t0,.08) if 'wind' in S else put(hiss(d),t0,.05)
        if o.get('walk'): [put(crunch(),t0+.3+j*.45,.15) for j in range(int(d/.45))]
        if o.get('crack'): put(whumpf(),t0+.3,.7)
        if o.get('slide'): put(rumble(d+.5),t0,.6); put(S['boom'],t0+.3,.4)
    if sc=='slide':
        put(rumble(d),t0,.35 if o.get('phase')=='swim' else .2)
        if o.get('phase')=='stop': put(S['boom'],t0+.6,.3)
    if sc=='buried':
        put(S['breath'],t0+.5,.22)
        if o.get('phase')=='calm': [put(beep(2400,.07),t0+1+j*1.2,.05) for j in range(int(d/1.2))]
    if sc=='rescue':
        ph=o.get('phase')
        if ph=='beacon': [put(beep(),t0+.2+j*mix_(.9,.18,j/(d*3)),.28) for j in range(int(d*3)) if .2+j*mix_(.9,.18,j/(d*3))<d]
        if ph=='dig': [put(dig(),t0+.2+j*.4,.3) for j in range(int(d/.4))]
        if ph=='safe': put(heli(d),t0,.18)
    if sc=='list' and o.get('n',1)>1: put(S['pop'],t0+.1,.3)
    if i==0: put(rumble(2.5),0,.5)
    if sc=='room' and o.get('phase') in ('cozy','morning') and i>5: put(S['sparkle'],t0+.3,.2)
out=out[:int(SR*DUR)]; out=out/max(1,np.abs(out).max()/.9)
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close(); print('ok',OUT,DUR)
