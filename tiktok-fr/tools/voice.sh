#!/bin/bash
# Usage: tools/voice.sh <project>  : build -> order -> fetch -> timing -> speed x1.12
set -e; D=/home/user/my-first-project/tiktok-fr/$1; cd $D/voice
python3 build.py | head -1; python3 shotsdata.py >/dev/null
python3 order.py > order.log 2>&1; sleep 20
timeout 900 python3 fetch.py > fetch.log 2>&1
python3 timing.py > /dev/null
cd $D && python3 - <<PY
import json
p='episode/voice-timing.js';s=open(p).read();v=json.loads(s[s.index('=')+1:].strip().rstrip(';'));f=1.12
v['d']=[round(d/f,3) for d in v['d']]
v['subs']=[[[round(a/f,3),round(b/f,3),st,tx] for a,b,st,tx in ss] for ss in v['subs']]
v['hook']=round(v['hook']/f,3); v['k']={k:round(t/f,3) for k,t in v['k'].items()}
open(p,'w').write('// voice-timing (sped up x1.12 for TikTok)\nwindow.VOICE='+json.dumps(v,ensure_ascii=False)+';\n')
print('$1 total',round(sum(v['d'])+.8,2))
PY
ffmpeg -v error -y -i voice/voice.wav -af atempo=1.12 voice/voice-fast.wav
