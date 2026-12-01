#!/usr/bin/env python3
"""Rebuild the 3 index pages (cards / toctree fixes) + their parts + units entries."""
import importlib.util, json, os, re, glob, sys

SCR = '/opt/data/cache/scratch'
W = SCR + '/.work'
MAX = 15000
PAGES = json.load(open(W + '/pages.json'))
BYKEY = PAGES
TARGETS = '''howtos.rst reference.rst howtos/website_themes.rst reference/backend.rst reference/backend/orm.rst reference/frontend.rst reference/frontend/unit_testing.rst reference/standard_modules.rst reference/standard_modules/account.rst reference/standard_modules/payment.rst reference/upgrades.rst reference/user_interface.rst tutorials.rst tutorials/discover_js_framework.rst tutorials/master_odoo_web_framework.rst tutorials/server_framework_101.rst tutorials/website_theme.rst'''.split()

spec = importlib.util.spec_from_file_location('h2m', SCR + '/html2md.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
refids = set(json.load(open(W + '/refids.json')))

units = json.load(open(SCR + '/units.json'))
units = [u for u in units if u['page'] not in TARGETS]
new_units = []


def split_blocks(text):
    blocks = text.split('\n\n')
    chunks, cur = [], []
    size = 0
    for b in blocks:
        if cur and size + len(b) + 2 > MAX:
            chunks.append('\n\n'.join(cur))
            cur, size = [], 0
        cur.append(b)
        size += len(b) + 2
    if cur:
        chunks.append('\n\n'.join(cur))
    return chunks


for key in TARGETS:
    md, codes = m.convert_page(key, refids)
    md = re.sub(r'\n{3,}', '\n\n', md)
    pkey = BYKEY[key]['key']
    open(os.path.join(W, 'en', pkey + '.md'), 'w', encoding='utf-8').write(md)
    bd = os.path.join(W, 'blocks', pkey)
    os.makedirs(bd, exist_ok=True)
    for f in glob.glob(bd + '/*.json'):
        os.remove(f)
    json.dump(codes, open(os.path.join(bd, '_codes.json'), 'w'))
    for f in glob.glob(os.path.join(W, 'parts', pkey + '__p*.md')):
        os.remove(f)
    for f in glob.glob(os.path.join(W, 'zh', pkey + '__p*.md')):
        os.remove(f)
    chunks = split_blocks(md)
    for i, ch in enumerate(chunks, 1):
        open(os.path.join(W, 'parts', '%s__p%d.md' % (pkey, i)), 'w', encoding='utf-8').write(ch)
        new_units.append({'unit': '%s__p%d' % (pkey, i), 'page': key, 'idx': i, 'n': len(chunks),
                          'chars': len(ch), 'local': BYKEY[key]['local'], 'title': BYKEY[key].get('title', '')})
    print(pkey, 'parts', len(chunks), 'chars', len(md))

units.extend(new_units)
json.dump(units, open(SCR + '/units.json', 'w'), ensure_ascii=False, indent=1)
print('units total', len(units))
