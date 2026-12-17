import json,urllib.request,os,sys
B='https://api.lumean.app/api/public'
def req(m,p,body=None):
    r=urllib.request.Request(B+p,method=m,data=json.dumps(body,ensure_ascii=False).encode() if body else None,headers={'Accept':'application/json','Content-Type':'application/json'})
    return json.load(urllib.request.urlopen(r))
d=json.load(open('segs.json'))
T='01a27fd6-cc5a-712f-b66b-c5474567f7ed'
orders=json.load(open('orders.json')) if os.path.exists('orders.json') else {}
for i,t in enumerate(d['texts']):
    if str(i) in orders: continue
    r=req('POST','/orders',{'template_id':T,'input_text':t,'name':f'internet-part{i:02d}'})
    orders[str(i)]=r['data']['id']; print(i,r['data']['status'])
    import time;time.sleep(12)
    json.dump(orders,open('orders.json','w'))
