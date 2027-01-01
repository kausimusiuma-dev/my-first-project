# Sound-effects track for ep09 (lost in the forest): library SFX (vidIQ sound library, saved as wav) + synthesized originals
# (birds, owl, crickets, whistle blasts, leaf rustle, branch snaps, dog barks). Usage: python3 sfx.py <sfxdir> <out.wav> <timeline.json>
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
def chirp(f0=3200):
    t=tt(.12); fr=f0+1600*np.sin(np.pi*t/.12); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.sin(np.pi*t/.12)
def birds(d):
    x=np.zeros(int(SR*d))
    for k in range(int(d*1.3)):
        i=int(rng.uniform(0,max(.1,d-.5))*SR); c=chirp(rng.uniform(2600,3800))
        for j in range(rng.integers(2,4)):
            ii=i+j*int(SR*.15); jj=min(len(x),ii+len(c)); x[ii:jj]+=c[:jj-ii]*.5
    return x
def owl():
    x=np.zeros(int(SR*1.6))
    for st,dd in ((0,.35),(.6,.25),(.95,.55)):
        t=tt(dd); s=np.sin(2*np.pi*(400-40*t/dd)*t)*np.sin(np.pi*t/dd)**.6; i=int(st*SR); x[i:i+len(s)]+=s
    return x
def crickets(d):
    t=tt(d); g=(np.sin(2*np.pi*30*t)>.2)*(np.sin(2*np.pi*1.1*t)>-.2); return np.sin(2*np.pi*4300*t)*g*.4
def whistle(d=.5):
    t=tt(d); fr=2800+60*np.sin(2*np.pi*28*t); return np.sin(2*np.pi*np.cumsum(fr)/SR)*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.05).clip(0)
def rustle(d): x=noise(d,3,20); g=(.5+.5*np.sin(2*np.pi*2.2*tt(d)))**2; return x*g
def bark():
    t=tt(.22); return (np.sin(2*np.pi*(320-200*t)*t)+.5*noise(.22,4,40)[:len(t)])*env(t,.01,14)
def snap(): t=tt(.08); return noise(.08,1,6)[:len(t)]*env(t,.001,60)
STAMP_CARDS={'stop','myth1b','myth2b','myth3b','myth4b','berries','night','q1a','q2a','q4a','staymove','marks'}
for i,s in enumerate(SH):
    t0,sc,o=s['t0'],s['scene'],s['o']; k=o.get('k',''); d=s['t1']-t0
    if s.get('P') and i>0: put(S['whoosh'],t0-.25,.35)
    elif i>0: put(S['page'] if sc=='card' else S['whoosh'],t0-.05,.10 if sc=='card' else .12)
    if sc=='card':
        if k in STAMP_CARDS: put(S['stamp'],t0+.6,.3)
        if k in ('title','myth','quiz','how','kit'): put(S['boom'],t0+.1,.25)
        if k in ('q1a','q2a','q3a','q4a','score','sub'): put(S['ching'],t0+.3,.3)
        if k=='phone20': [put(S['tick'],t0+j*.5,.2) for j in range(int(d*2))]
        if k=='sub': put(S['click'],t0+.8,.5); put(S['sparkle'],t0+1.2,.3)
        if k=='shout': put(S['whoop'],t0+.2,.2)
        if k=='sos3': [put(whistle(.4),t0+.4+j*.6,.12) for j in range(3)]
        if k=='kitwhistle': put(whistle(.6),t0+.4,.1)
        if k=='searchline': put(crickets(d),t0,.03)
        if k in ('sounds','lines','stream','bright','landmark','charge','geo'): put(S['pop'],t0+.2,.25)
        if k=='stream': put(rustle(d)*.3,t0,.06)
    if sc=='forest':
        night=o.get('night') or o.get('bed') or (o.get('search') and not o.get('dog'))
        if night: put(crickets(d),t0,.025)
        else: put(birds(d),t0,.05)
        if o.get('night'): put(owl(),t0+.8,.2)
        if o.get('run') or o.get('deep'): put(rustle(d),t0,.08)
        if o.get('bed'): [put(snap(),t0+.3+j*.7,.3) for j in range(int(d/.7))]
        if o.get('dog'): [put(bark(),t0+1+j*.35,.25) for j in range(3)]
        if o.get('found'): put(S['sparkle'],t0+.3,.3)
        if o.get('lost') or o.get('dusk'): put(S['lost'],t0+.2,.1)
    if sc=='lost':
        if o.get('phase')=='whistle': [put(whistle(.45),t0+.3+j*.5,.12) for j in range(3)]
        if o.get('phase')=='phone': put(S['click'],t0+.5,.3)
        put(birds(d),t0,.03)
    if sc=='list' and o.get('n',1)>1: put(S['pop'],t0+.1,.3)
    if sc=='room' and o.get('phase') in ('cozy','morning') and i>5: put(S['sparkle'],t0+.3,.2)
out=out[:int(SR*DUR)]; out=out/max(1,np.abs(out).max()/.9)
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close(); print('ok',OUT,DUR)
