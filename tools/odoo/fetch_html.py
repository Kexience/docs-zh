import json, os, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
W='/opt/data/cache/scratch/.work'
pages=json.load(open(os.path.join(W,'pages.json')))
os.makedirs('/opt/data/cache/scratch/html', exist_ok=True)
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'}
def get(kv):
    k,v=kv
    p='/opt/data/cache/scratch/html/%s.html'%k
    if os.path.exists(p) and os.path.getsize(p)>100000: return (k,'cached')
    for attempt in range(4):
        try:
            req=urllib.request.Request(v['url'], headers=UA)
            with urllib.request.urlopen(req, timeout=60) as r:
                data=r.read()
            if len(data)<20000: raise Exception('short %d'%len(data))
            open(p,'wb').write(data); return (k,'ok %d'%len(data))
        except Exception as e:
            time.sleep(2+attempt*3)
    return (k,'FAIL')
items=list(pages.items())
ok=0
with ThreadPoolExecutor(1) as ex:
    for k,st in ex.map(get, items):
        time.sleep(0.4)
        if st.startswith('ok') or st=='cached': ok+=1
        else: print('FAIL',k,flush=True)
print('done ok=%d/%d'%(ok,len(items)))
