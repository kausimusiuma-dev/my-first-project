import json,re
shots=json.load(open('shots.json'))
FIX={'5,5 миллиардов':'пять с половиной миллиардов','В 1859 году':'В тысяча восемьсот пятьдесят девятом году','А в 2021-м':'А в две тысячи двадцать первом','Правило №1':'Правило номер один','Правило №2':'Правило номер два','9999 уведомлений':'Девять тысяч девятьсот девяносто девять уведомлений','СМС':'эсэмэс','Дзынь!':'Дзынь!'}
def clean(t):
    t=t.replace('*','')
    letters=[c for c in t if c.isalpha()]
    if letters and sum(c.isupper() for c in letters)/len(letters)>.6: t=t.lower()
    t=re.sub(r'\b[А-ЯЁ]{2,}\b',lambda m:m.group(0).lower(),t)
    for a,b in FIX.items(): t=t.replace(a,b)
    t=re.sub(r'^(\w)',lambda m:m.group(1).upper(),t)
    return t
TAG={'shock':'[shocked]','whisper':'[whispers]','happy':'[excited]'}
parts=[];segs=[];prev=None
for sh in shots:
    if sh['P']: parts.append(sh['P']);prev=None
    subs=sh['subs'] or [[None,None,'big',sh['v']]]
    for j,(a,b,st,tx) in enumerate(subs):
        txt=clean(tx)
        if st in TAG: tag=TAG[st]
        elif st=='big': tag='[excited]' if txt.rstrip().endswith('!') else '[serious]'
        else: tag='[curious]' if txt.rstrip().endswith('?') else ('[playfully]' if prev!='[playfully]' else '')
        segs.append({'part':len(parts)-1,'shot':sh['i'],'sub':j,'style':st,'tag':tag,'text':txt});prev=tag or prev
OVR={(0,0):'[curious]',(1,0):'[shocked]',(2,0):'[excited]',(32,0):'[sad]',(81,0):'[curious]'}
for s in segs:
    if (s['shot'],s['sub']) in OVR: s['tag']=OVR[(s['shot'],s['sub'])]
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
for s in segs: print(s['part'],s['shot'],s['tag'],s['text'])
print([len(t) for t in texts],sum(map(len,texts)))
