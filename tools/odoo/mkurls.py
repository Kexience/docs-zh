#!/usr/bin/env python3
import json, os, subprocess, sys
W='/opt/data/cache/scratch/.work'
pages=json.load(open(os.path.join(W,'pages.json')))
os.makedirs('/opt/data/cache/scratch/html', exist_ok=True)
jobs=[(k,v['url']) for k,v in pages.items()]
with open('/opt/data/cache/scratch/urls.txt','w') as f:
    for k,u in jobs:
        f.write('%s %s\n' % (k,u))
print(len(jobs))
