# Parses ../script.txt into shots (shots.json) and Lumean texts per part (segs.json).
import json,re
shots=[];parts=[]
for line in open('../script.txt',encoding='utf-8'):
    line=line.rstrip('\n')
    if not line.strip() or line.startswith('#'): continue
    if line.startswith('P:'): parts.append(line[2:]); pend=True; continue
    sc,st,tx=line.split('|',2)
    if sc=='=': shots[-1]['subs'].append([None,None,st,tx]); continue
    m=re.match(r'(\w+)(\{.*\})?$',sc)
    shots.append({'i':len(shots),'scene':m.group(1),'o':m.group(2) or '{}','P':parts[-1] if pend else None,'part':len(parts)-1,'subs':[[None,None,st,tx]]}); pend=False
json.dump(shots,open('shots.json','w'),ensure_ascii=False)
FIX={'1 — 10 — 1':'один — десять — один','15–20 метров':'пятнадцать-двадцать метров','15 сантиметров':'пятнадцать сантиметров','всего 3':'всего три','7 сантиметров':'семи сантиметров','10 и больше':'десять и больше','12 сантиметров':'двенадцати сантиметров','112':'сто двенадцать','*':''}
def clean(t):
    for a,b in FIX.items(): t=t.replace(a,b)
    return t
TAG={'shock':'[shocked]','whisper':'[whispers]','happy':'[excited]'}
segs=[];prev=None
for sh in shots:
    for j,(a,b,st,tx) in enumerate(sh['subs']):
        txt=clean(tx)
        if st in TAG: tag=TAG[st]
        elif st=='big': tag='[excited]' if txt.rstrip().endswith('!') else '[serious]'
        else: tag='[curious]' if txt.rstrip().endswith('?') else ''
        segs.append({'part':sh['part'],'shot':sh['i'],'sub':j,'style':st,'tag':tag,'text':txt})
texts=[]
for pi in range(len(parts)):
    txt=''
    for s in segs:
        if s['part']!=pi: continue
        piece=(s['tag']+' ' if s['tag'] else '')+s['text']
        if txt: txt+=' '
        s['off']=len(txt); s['toff']=len(txt)+(len(s['tag'])+1 if s['tag'] else 0); txt+=piece
    texts.append(txt)
json.dump({'parts':parts,'segs':segs,'texts':texts},open('segs.json','w'),ensure_ascii=False,indent=0)
print(len(shots),'shots',[len(t) for t in texts],sum(map(len,texts)))
print(texts[0])
