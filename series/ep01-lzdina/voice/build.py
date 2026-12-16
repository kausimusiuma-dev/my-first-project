import json,re
shots=json.load(open('shots.json'))
parts=[];cur=None;k=0
for line in open('../narration.md',encoding='utf8'):
    if line.startswith('## '): cur={'name':line[3:].strip(),'shots':[]};parts.append(cur)
    elif line.startswith('- **'): cur['shots'].append(k);k+=1
assert k==103
def clean(t):
    t=t.replace('*','')
    # caps words -> normal case (so it isn't spelled out)
    t=re.sub(r'\b[А-ЯЁ]{2,}\b',lambda m:m.group(0).lower(),t)
    t=t[0].upper()+t[1:] if t and t[0].isalpha() else t
    return t
TAG={'shock':'[shocked]','whisper':'[whispers]','happy':'[excited]'}
segs=[] # (shot, subidx, tag, text)
for P in parts:
    prev=None
    for si in P['shots']:
        sh=shots[si]
        subs=sh['subs'] or [[None,None,'norm','Что если… ты целый год живёшь на дрейфующей льдине?']]
        for j,(a,b,st,tx) in enumerate(subs):
            txt=clean(tx)
            if st in TAG: tag=TAG[st]
            elif st=='big': tag='[excited]' if txt.rstrip().endswith('!') else '[serious]'
            else: tag='[curious]' if txt.rstrip().endswith('?') else ('[playfully]' if prev!='[playfully]' else '')
            if sh['subs']==[] : tag='[mysterious]'
            segs.append({'part':parts.index(P),'shot':si,'sub':j,'style':st,'tag':tag,'text':txt})
            prev=tag or prev
json.dump({'parts':[p['name'] for p in parts],'segs':segs},open('segs.json','w'),ensure_ascii=False,indent=0)
for s in segs: print(s['part'],s['shot'],s['tag'],s['text'])
