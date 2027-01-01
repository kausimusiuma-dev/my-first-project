import json,urllib.request,time,os
B='https://api.lumean.app/api/public'
def req(m,p,body=None):
    for k in range(6):
        try:
            r=urllib.request.Request(B+p,method=m,data=json.dumps(body).encode() if body else None,headers={'Accept':'application/json','Content-Type':'application/json'})
            return json.load(urllib.request.urlopen(r))
        except urllib.error.HTTPError as e:
            if e.code==429: time.sleep(15); continue
            raise
def dl(path,out):
  for k in range(5):
   try:
    u=req('POST','/storage/url',{'path':path,'download':True})['data']['url']
    urllib.request.urlretrieve(u,out); return
   except Exception as e: print('retry',e); time.sleep(5)
orders=json.load(open('orders.json'))
done={i for i in orders if os.path.exists(f'audio/p{int(i):02d}.align.0.json')}
while len(done)<len(orders):
    for i,oid in orders.items():
        if i in done: continue
        d=req('GET','/orders/'+oid)['data']
        st=d['status']
        if st in('failed','compensated','cancelled','partially_completed'): print('FAIL',i,st); done.add(i); continue
        if st in('completed','result_delivered') and not d.get('stitching'):
            res=d['result']; json.dump(res,open(f'audio/p{int(i):02d}.res.json','w'))
            dl(res['files'][0],f'audio/p{int(i):02d}.mp3')
            for sf in res.get('service_files',[]):
                if sf.endswith('result.json'): dl(sf,f'audio/p{int(i):02d}.align.{sf.split("/chunks/")[1].split("/")[0] if "/chunks/" in sf else 0}.json')
            print(i,'ok',len(res['files']),len(res.get('service_files',[])),flush=True); done.add(i)
        time.sleep(2)
    time.sleep(10)
