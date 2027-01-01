#!/bin/bash
# Usage: tools/finish.sh <project> '<header html>'  : render 9:16, music+sfx, mix -> <project>/tt-fr-<project>.mp4
set -e; D=/home/user/my-first-project/tiktok-fr/$1; SP=/tmp/claude-0/-home-user-my-first-project/ca693afe-3db3-5c42-bb60-b1da297ceaec/scratchpad; cd $D
TOT=$(python3 -c "
import json;s=open('episode/voice-timing.js').read();v=json.loads(s[s.index('=')+1:].strip().rstrip(';'));print(round(sum(v['d'])+.8,3))")
H=$(python3 -c "import json,sys;print(json.dumps({'h':sys.argv[1],'tag':'','ranges':[[0,float(sys.argv[2])]]}))" "$2" $TOT)
(cd episode && node render-short.js "$H" ../silent.mp4 > ../render.log 2>&1)
python3 - <<'PY'
import json,re
def js(p):
    s=open(p).read(); return json.loads(s[s.index('=')+1:].strip().rstrip(';'))
SH=js('episode/shots-data.js'); V=js('episode/voice-timing.js')
def po(o):
    d={}
    for m in re.finditer(r"(\w+):('([^']*)'|\[[^\]]*\]|[\d.]+)",o.strip('{}')):
        k,v=m.group(1),m.group(2); d[k]=m.group(3) if m.group(3) is not None else (json.loads(v) if v.startswith('[') else float(v) if '.' in v else int(v))
    return d
t=0;tl=[]
for i,sh in enumerate(SH):
    d=V['d'][i]; tl.append({'scene':sh['scene'],'o':po(sh['o']),'P':sh['P'],'t0':round(t,3),'t1':round(t+d,3)}); t+=d
json.dump(tl,open('sound/timeline.json','w'),ensure_ascii=False)
PY
cd sound && python3 music.py $(echo "$TOT+1"|bc) music.wav $(echo "$TOT*0.6"|bc) >/dev/null && python3 sfx.py $SP/sfx3 sfx.wav timeline.json >/dev/null && cd ..
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 silent.mp4); F=$(echo "$DUR-1.2"|bc)
ffmpeg -v error -y -i silent.mp4 -i voice/voice-fast.wav -i sound/sfx.wav -i sound/music.wav -filter_complex "[1:a]aresample=48000,volume=3.5dB,asplit=2[v][k];[3:a]aresample=48000,volume=0.30[m];[m][k]sidechaincompress=threshold=0.05:ratio=6:attack=20:release=400[md];[2:a]volume=0.85,alimiter=limit=0.35:level=false[s];[v][s][md]amix=inputs=3:normalize=0,volume=3.5dB,alimiter=limit=0.8:level=false,atrim=0:$DUR,afade=t=out:st=$F:d=1.2[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k tt-fr-$1.mp4
L=$(ffmpeg -nostats -i tt-fr-$1.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+I:" | tail -1)
echo "$1 dur=$DUR $L"
