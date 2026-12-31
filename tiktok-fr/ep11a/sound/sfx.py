# Sound-effects track for ep11 (heat without water): library SFX (vidIQ sound library, saved as wav) + synthesized originals
# (cicadas, birds, bottle rattle, phone ring, car engine). Usage: python3 sfx.py <sfxdir> <out.wav> <timeline.json>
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
def env(t,a,r): return np.minimum(1,t/a)*np.exp(-t*r)
def thunder(d=3.0,near=1.0):
    t=tt(d); x=noise(d,30,400)*3
    crack=noise(.25,1,8)[:int(SR*.25)]*env(tt(.25),.002,12)*near
    x=x*env(t,.05+.3*(1-near),1.2+.6*near); x[:len(crack)]+=crack*2
    return x
def engine(d): t=tt(d); return (np.sin(2*np.pi*48*t)+.5*np.sin(2*np.pi*96*t))*.5*np.minimum(1,t/.5)
def cicada(d):
    t=tt(d); c=np.sin(2*np.pi*4200*t)*(0.5+0.5*np.sign(np.sin(2*np.pi*60*t)))*(0.6+0.4*np.sin(2*np.pi*.7*t))
    return c*np.minimum(1,t/.8)*np.minimum(1,(d-t)/.6).clip(0)
def wobble(d): t=tt(d); return np.sin(2*np.pi*(300+80*np.sin(2*np.pi*1.2*t))*t)*.4*np.minimum(1,t/.3)*np.minimum(1,(d-t)/.5).clip(0)
def ring(d=2.4):
    t=tt(d); x=np.sin(2*np.pi*880*t)*np.sin(2*np.pi*20*t)**2
    return x*((t%1.2)<.6)
def rattle(d):
    x=np.zeros(int(SR*d))
    for k in range(int(d*7)):
        i=int(k/7*SR); n=noise(.05,1,3)[:int(SR*.05)]*env(tt(.05),.001,60); j=min(len(x),i+len(n)); x[i:j]+=n[:j-i]
    return x
def birds(d):
    x=np.zeros(int(SR*d))
    for k in range(int(d*.8)):
        i=int(rng.uniform(0,max(.1,d-.5))*SR); t=tt(.12); fr=rng.uniform(2600,3800)+1600*np.sin(np.pi*t/.12); c=np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*t/.12)
        for j in range(rng.integers(2,4)):
            ii=i+j*int(SR*.15); jj=min(len(x),ii+len(c)); x[ii:jj]+=c[:jj-ii]*.5
    return x
STAMP_CARDS={'nopuddle','carhot','nevercar','light','myth1b','myth2b','myth3b','myth4b','q1a','q2a','q3a','q4a','sign4','shade','hat','bottle'}
for i,s in enumerate(SH):
    t0,sc,o=s['t0'],s['scene'],s['o']; k=o.get('k',''); d=s['t1']-t0
    if s.get('P') and i>0: put(S['whoosh'],t0-.25,.35)
    elif i>0: put(S['page'] if sc=='card' else S['whoosh'],t0-.05,.10 if sc=='card' else .12)
    if sc=='card':
        if k in STAMP_CARDS: put(S['stamp'],t0+.6,.3)
        if k in ('title','myth','quiz','stroke','carhot','prevent'): put(S['boom'],t0+.1,.25)
        if k in ('q1a','q2a','q3a','q4a','score','sub'): put(S['ching'],t0+.3,.3)
        if k in ('noon','drink','car10','thermo'): [put(S['tick'],t0+j*.66,.2) for j in range(int(d*1.5))]
        if k=='sub': put(S['click'],t0+.8,.5); put(S['sparkle'],t0+1.2,.3)
        if k in ('sign1','sign3'): put(wobble(d),t0,.12)
        if k in ('cool','sips','fan'): put(S['sparkle'],t0+.4,.2)
        if k in ('germs','light','car10','sign2'): put(S['pop'],t0+.3,.25)
    if sc=='heat':
        if o.get('car') and o.get('inside'): put(S['sparkle'],t0+.4,.3)
        else: put(cicada(d),t0,.035)
        if not o.get('inside'): put(birds(d),t0,.03)
        if o.get('dizzy'): put(wobble(d),t0,.15)
        if o.get('empty'): put(rattle(min(d,2.5)),t0+.3,.25)
        if o.get('phone'): put(ring(),t0+.3,.15)
        if o.get('car'): put(engine(d),t0,.15)
        if o.get('shade') and not o.get('wait') and not o.get('phone'): put(S['pop'],t0+.5,.25)
    if sc=='list' and o.get('n',1)>1: put(S['pop'],t0+.1,.3)
    if sc=='room' and i>5: put(S['sparkle'],t0+.3,.2)
out=out[:int(SR*DUR)]; out=out/max(1,np.abs(out).max()/.9)
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close(); print('ok',OUT,DUR)
