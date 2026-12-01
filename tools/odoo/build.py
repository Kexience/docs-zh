#!/usr/bin/env python3
import json, os, re, sys, datetime, hashlib
W = '/opt/data/cache/scratch/.work'
OUT = '/opt/data/docs-zh/docs/odoo.com/19.0'
PAGES = json.load(open(W + '/pages.json'))
UNITS = json.load(open('/opt/data/cache/scratch/units.json'))
SITE = 'https://www.odoo.com/documentation/19.0'

def fence(text, lang):
    f = '```'
    while f in text:
        f += '`'
    return f + (lang or '') + '\n' + text + '\n' + f

def build_page(pkey, check=False, rkey=None):
    us = [u for u in UNITS if u['page'] in (pkey, rkey)]
    seen = set(); uniq = []
    for u in us:
        if u['unit'] in seen: continue
        seen.add(u['unit']); uniq.append(u)
    us = uniq
    us.sort(key=lambda u: u['idx'])
    parts = []
    for u in us:
        zf = os.path.join(W, 'zh', u['unit'] + '.md')
        ef = os.path.join(W, 'parts', u['unit'] + '.md')
        if os.path.exists(zf):
            parts.append(open(zf, encoding='utf-8').read().rstrip('\n'))
        elif check:
            raise SystemExit('MISSING ' + zf)
        else:
            parts.append(open(ef, encoding='utf-8').read().rstrip('\n'))
    md = '\n\n'.join(parts)
    codes = json.load(open(os.path.join(W, 'blocks', pkey, '_codes.json')))
    def rep(m):
        i = int(m.group(1))
        c = codes[i - 1]
        return fence(c['text'], c['lang'])
    md = re.sub(r'@@CODE_(\d+)@@', rep, md)
    md = re.sub(r'!\[([^\]]*)\]', lambda m: '![' + re.sub(r'\s+', ' ', m.group(1)).strip() + ']', md)
    url = PAGES[[k for k, v in PAGES.items() if v['key'] == pkey][0]]['url']
    md = md.rstrip() + '\n\n---\n\n本文档译自 Odoo 19.0 官方开发者文档：%s\n' % url
    src = '\n\n'.join(open(os.path.join(W, 'parts', u['unit'] + '.md'), encoding='utf-8').read() for u in us)
    h = hashlib.sha256(src.encode()).hexdigest()
    fm = ('---\nsource_url: %s\nsource_hash: sha256:%s\ntranslated_at: %s\ntranslation_version: 1\n---\n\n'
          % (url, h, NOW))
    return fm + md, h, url

def main():
    check = '--check' in sys.argv
    files = 0
    chars = 0
    recs = []
    for k, v in PAGES.items():
        md, h, url = build_page(v['key'], check, k)
        dest = os.path.join(OUT, v['local'])
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, 'w', encoding='utf-8').write(md)
        files += 1
        chars += len(md)
        recs.append((v['local'], url, h))
    print('written', files, 'chars', chars)
    return recs

def manifest(recs):
    m = {
        'host': 'odoo.com',
        'doc_version': '19.0',
        'upstream_version': '19.0',
        'translation_version': 1,
        'updated_at': NOW,
        'source': 'https://www.odoo.com/documentation/19.0/developer.html',
        'counts': {'total': len(recs), 'translated': len(recs), 'failed': 0},
        'pages': [{'url': u, 'local_path': lp, 'status': 'translated',
                   'source_hash': 'sha256:' + h, 'translation_version': 1} for lp, u, h in recs],
    }
    json.dump(m, open(os.path.join(OUT, '_manifest.json'), 'w'), ensure_ascii=False, indent=2)

NOW = datetime.datetime.now().astimezone().strftime('%Y-%m-%dT%H:%M:%S%z')
NOW = NOW[:-2] + ':' + NOW[-2:]

if __name__ == '__main__':
    manifest(main())
