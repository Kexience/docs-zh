#!/usr/bin/env python3
import json, os, re, sys
W = '/opt/data/cache/scratch/.work'
UNITS = json.load(open('/opt/data/cache/scratch/units.json'))

def feats(t):
    return {
        'code': sorted(re.findall(r'@@CODE_(\d+)@@', t)),
        'anchors': sorted(re.findall(r'<a id="([^"]+)"', t)),
        'links': len(re.findall(r'\]\(', t)),
        'paths': sorted(re.findall(r'\]\(([^)\s]*)', t)),
        'heads': [len(m.group(1)) for m in re.finditer(r'^(#{1,6}) ', t, re.M)],
        'rows': t.count('\n|'),
    }

bad = 0
missing = 0
for u in UNITS:
    ef = os.path.join(W, 'parts', u['unit'] + '.md')
    zf = os.path.join(W, 'zh', u['unit'] + '.md')
    if not os.path.exists(zf):
        missing += 1
        continue
    e = feats(open(ef, encoding='utf-8').read())
    z = feats(open(zf, encoding='utf-8').read())
    probs = []
    if e['code'] != z['code']:
        probs.append('code %d/%d' % (len(e['code']), len(z['code'])))
    if e['anchors'] != z['anchors']:
        probs.append('anchors %d/%d' % (len(e['anchors']), len(z['anchors'])))
    if e['paths'] != z['paths']:
        miss = [p for p in e['paths'] if p not in z['paths']]
        probs.append('paths miss %d: %s' % (len(miss), miss[:3]))
    if len(e['heads']) != len(z['heads']):
        probs.append('heads %d/%d' % (len(e['heads']), len(z['heads'])))
    if len(z['heads']) and e['heads'] and z['heads'][0] != e['heads'][0]:
        probs.append('headlevel')
    if probs:
        bad += 1
        print(u['unit'], '|', '; '.join(probs))
print('missing', missing, 'bad', bad, 'of', len(UNITS))
