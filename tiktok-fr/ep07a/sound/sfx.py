# Sound-effects track for ep07: library SFX (vidIQ sound library, saved as wav) + synthesized originals
# (winter wind, ice crack, splash, water lapping, scraping). Usage: python3 sfx.py <sfxdir> <out.wav> <timeline.json>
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
def splash(d=1.2):
    x=noise(d,2,30); t=tt(d); return x*np.exp(-t*3.5)*np.minimum(1,t/.01)
def lap(d):
    x=noise(d,20,200); t=tt(d); return x*(.6+.4*np.sin(2*np.pi*.7*t))*np.minimum(1,t/.4)*np.minimum(1,(d-t)/.4).clip(0)
def scrape(d):
    x=noise(d,3,12); t=tt(d); return x*(.5+.5*np.abs(np.sin(2*np.pi*1.2*t)))*np.minimum(1,t/.2)*np.minimum(1,(d-t)/.3).clip(0)
STAMP_CARDS={'panic','nostand','help','dog2','myth2b','q1a','q2a','q4a','grey','night','nojump','reach','myth4','walk5','places','back','why3'}
for i,s in enumerate(SH):
    t0,sc,o=s['t0'],s['scene'],s['o']; k=o.get('k',''); d=s['t1']-t0
    if s.get('P') and i>0: put(S['whoosh'],t0-.25,.35)
    elif i>0: put(S['page'] if sc=='card' else S['whoosh'],t0-.05,.10 if sc=='card' else .12)
    if sc=='card':
        if k in STAMP_CARDS: put(S['stamp'],t0+.45,.35)
        if k in ('title','myth','quiz','112','score','mistake','rule','why'): put(S['boom'],t0+.1,.25)
        if k in ('q1a','q2a','q3a','q4a','score','sub'): put(S['ching'],t0+.3,.3)
        if k=='minutes': [put(S['tick'],t0+j*.5,.22) for j in range(int(d*2))]
        if k=='sub': put(S['click'],t0+.8,.5); put(S['sparkle'],t0+1.2,.3)
        if k in ('sound','pole'): put(crackle(.8),t0+(.2 if k=='sound' else 1.0),.4)
        if k in ('rule1','rule10','rule1h','kitbag','color','why4','thick7','thick12'): put(S['pop'],t0+.15,.25)
        if k=='call': put(S['lost'],t0+.2,.12)
    if sc=='lake':
        put(hiss(d),t0,.05)
        if o.get('crack'): put(crackle(1.0),t0+.4,.6); put(S['boom'],t0+.5,.5); put(splash(1.5),t0+1.1,.55)
        if o.get('fisher'): put(S['whoosh'],t0+.8,.3)
        if o.get('crawl'): put(scrape(d-.5),t0+.3,.06)
    if sc=='hole':
        put(lap(d),t0,.10)
        if o.get('phase')=='shock': put(splash(1.2),t0+.05,.45 if i<5 else .3); put(S['breath'],t0+.4,.3)
        if o.get('phase')=='kick': [put(splash(.4),t0+.3+j*.45,.18) for j in range(int(d/.45))]
        if o.get('phase')=='calm': put(S['breath'],t0+.5,.25)
        if o.get('phase')=='crawl': put(scrape(d-.4),t0+.2,.06)
    if sc=='list' and o.get('n',1)>1: put(S['pop'],t0+.1,.3)
    if i==0: put(crackle(.5),.1,.5)
    if sc=='room' and o.get('phase')=='cozy': put(S['sparkle'],t0+.3,.2)
out=out[:int(SR*DUR)]; out=out/max(1,np.abs(out).max()/.9)
w=wave.open(OUT,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out*32767).astype('<i2').tobytes()); w.close(); print('ok',OUT,DUR)
