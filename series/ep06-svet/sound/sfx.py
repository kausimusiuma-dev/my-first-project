# Sound-effects track for ep06: library SFX (vidIQ sound library, saved as wav) + synthesized originals
# (storm wind, wire crackle, dripping, knocking, hiss). Usage: python3 sfx.py <sfxdir> <out.wav> <timeline.json>
import numpy as np, subprocess, sys, json, wave
SR=48000; SFXDIR=sys.argv[1]; OUT=sys.argv[2]; SH=json.load(open(sys.argv[3]))
DUR=SH[-1]['t1']+3
def load(n):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'{SFXDIR}/{n}.wav','-f','s16le','-ac','1','-ar',str(SR),'-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,'<i2').astype(float)/32768
S={n:load(n) for n in 'whoosh pop boom stamp sparkle click tick ching page breath lost'.split()}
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
STAMP_CARDS={'flash','card','myth1b','myth2b','q1a','q2a','q3a','q4a','candle','spoiled','lift','gen3','unplug','fridge'}
prevP=None
for i,s in enumerate(SH):
    t0,sc,o=s['t0'],s['scene'],s['o']; k=o.get('k','')
    if s.get('P') and i>0: put(S['whoosh'],t0-.25,.35)
    elif i>0: put(S['page'] if sc=='card' else S['whoosh'],t0-.05,.10 if sc=='card' else .12)
    if sc=='card':
        if k in STAMP_CARDS: put(S['stamp'],t0+(.4 if k!='nogrill' else .4),.35)
        if k=='nogrill': put(S['stamp'],t0+.75,.3); put(S['stamp'],t0+1.1,.3)
        if k in ('title','myth','quiz','112','score','lesson','generator'): put(S['boom'],t0+.1,.25)
        if k=='offline': [put(S['stamp'],t0+.3+j*.3,.3) for j in range(3)]
        if k=='pump': put(S['stamp'],t0+1.25,.35)
        if k=='myth3b': [put(S['click'],t0+.4+j*.6,.5) for j in range(3)]
        if k=='week': [put(S['tick'],t0+.3+j*.25,.25) for j in range(7)]
        if k in ('q1a','q2a','q3a','q4a','score','sub'): put(S['ching'],t0+.3,.3)
        if k in ('fridge4',): [put(S['tick'],t0+j*.5,.2) for j in range(8)]
        if k=='sub': put(S['click'],t0+.8,.5); put(S['sparkle'],t0+1.2,.3)
        if k in ('co','co2','co3'): put(S['lost'],t0+.2,.15)
    if sc=='street':
        put(hiss(s['t1']-t0),t0,.14 if o.get('storm') else .04)
        if o.get('sparks'): put(crackle(1.2),t0+.9,.5); put(S['boom'],t0+1.0,.55)
    
    if sc=='radiator' and o.get('warm'): put(S['sparkle'],t0+.3,.3)
    if sc=='bath':
        if o.get('drip'): [put(drip(),t0+.2+j/1.2,.25) for j in range(int((s['t1']-t0)*1.2))]
        if o.get('burst'): put(S['boom'],t0+.05,.45); put(hiss(2),t0+.1,.3)
    if sc=='stairs' and o.get('knock') and not o.get('door'): [put(knock(),t0+.3+j*.28,.6) for j in (0,1,2)]
    if sc=='kitchen' and o.get('stove') and not o.get('cross'): put(hiss(2.5),t0+.2,.05)
    if sc=='kitchen' and o.get('cross'): put(S['stamp'],t0+.25,.4)
    if sc=='layers' and o.get('n'): put(S['pop'],t0+.2,.3)
    if sc=='list' and o.get('n',1)>1: put(S['pop'],t0+.1,.3)
    if sc=='tent' and o.get('cat'): put(S['pop'],t0+.2,.25)
    if sc=='phone' and o.get('msg'): [put(S['click'],t0+a,.3) for a in (.3,1,1.7)]
    if i==0: put(S['click'],.25,.7)
    if sc=='room' and o.get('mood')=='wow': put(S['click'],t0+.15,.7); put(S['sparkle'],t0+.4,.35)
    if sc=='stairs' and o.get('lift'): put(S['lost'],t0+.3,.12)
out=out[:int(SR*DUR)]; out=out/max(1,np.abs(out).max()/.9)
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close(); print('ok',OUT,DUR)
