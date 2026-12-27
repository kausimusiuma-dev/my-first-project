import json,urllib.request,os,sys,time
B='https://api.lumean.app/api/public'
def req(m,p,body=None):
  for k in range(10):
   try:
    r=urllib.request.Request(B+p,method=m,data=json.dumps(body,ensure_ascii=False).encode() if body else None,headers={'Accept':'application/json','Content-Type':'application/json'})
    return json.load(urllib.request.urlopen(r))
   except urllib.error.HTTPError as e:
    if e.code==429: print('429 wait',flush=True); time.sleep(40); continue
    raise
d=json.load(open('segs.json'))
T='01a27fd6-cc5a-712f-b66b-c5474567f7ed'
orders=json.load(open('orders.json')) if os.path.exists('orders.json') else {}
for i,t in enumerate(d['texts']):
    if str(i) in orders: continue
    r=req('POST','/orders',{'template_id':T,'input_text':t,'name':f'lavina-part{i:02d}'})
    orders[str(i)]=r['data']['id']; print(i,r['data']['status'])
    import time;time.sleep(25)
    json.dump(orders,open('orders.json','w'))
