#!/usr/bin/env python3
"""Sphinx-rendered HTML -> structured English markdown with placeholders."""
import os, re, json, sys, posixpath
from urllib.parse import urljoin
from lxml import html as LH, etree

W = '/opt/data/cache/scratch/.work'
HTML = '/opt/data/cache/scratch/html'
SITE = 'https://www.odoo.com/documentation/19.0'
PAGES = json.load(open(os.path.join(W, 'pages.json')))

def local_of(key):
    return PAGES[key]['local']

def rel_link(src_key, tgt_key):
    src = local_of(src_key).split('/')[:-1]
    tgt = local_of(tgt_key).split('/')
    common = 0
    while common < len(src) and common < len(tgt) - 1 and src[common] == tgt[common]:
        common += 1
    out = ['..'] * (len(src) - common) + tgt[common:]
    s = '/'.join(out)
    return s if s.startswith('.') else './' + s

IDX = {}
for k, v in PAGES.items():
    IDX[v['local']] = k
    IDX[v['url'].split('/documentation/19.0/')[-1]] = k
    IDX['/' + v['url'].split('/documentation/19.0/')[-1]] = k

URL2KEY = {}
for k, v in PAGES.items():
    URL2KEY[v['url'].rstrip('/')] = k
    if v['url'].endswith('index.html'):
        URL2KEY[v['url'][:-len('index.html')]] = k

LABELS = {'warning': '警告', 'note': '注意', 'tip': '提示', 'important': '重要',
          'example': '示例', 'exercise': '练习', 'see also': '另见', 'danger': '危险',
          'caution': '小心', 'deprecated': '已弃用', 'hint': '提示', 'attention': '注意',
          'error': '错误', 'spoiler': '展开', 'solution': '答案', 'info': '说明',
          'success': '完成', 'primary': '说明', 'secondary': '相关信息'}

ADMON_CLASS = {'alert-warning': '警告', 'alert-danger': '危险', 'alert-info': '说明',
               'alert-success': '完成', 'alert-primary': '说明', 'alert-secondary': '相关信息',
               'alert-light': '注意', 'alert-dark': '说明'}

def lab(text):
    t = re.sub(r'\s+', ' ', text or '').strip()
    return LABELS.get(t.lower(), t)

class H2M:
    def __init__(self, key, refids):
        self.key = key
        self.refids = refids
        self.codes = []
        self.out = []

    # ---------------- inline
    def inline(self, el):
        parts = []
        if el.text:
            parts.append(el.text)
        for c in el:
            if not isinstance(c.tag, str):
                if c.tail:
                    parts.append(c.tail)
                continue
            parts.append(self.one(c))
            if c.tail:
                parts.append(c.tail)
        return ''.join(parts)

    def one(self, c):
        tag = c.tag
        cls = c.get('class') or ''
        if 'headerlink' in cls:
            return ''
        if tag == 'code' or (tag == 'span' and 'pre' in cls.split()):
            return '`%s`' % re.sub(r'\s+', ' ', c.text_content()).strip()
        if tag in ('em', 'i'):
            return '*%s*' % self.inline(c).strip()
        if tag in ('strong', 'b'):
            return '**%s**' % self.inline(c).strip()
        if tag == 'a' and 'o_toctree_card' in cls:
            h = c.find('.//*[@class]')
            ti = ''
            de = ''
            for t in c.iter():
                tc = t.get('class') or ''
                if 'card-title' in tc:
                    ti = re.sub(r'\s+', ' ', t.text_content()).strip()
                elif 'card-text' in tc:
                    de = re.sub(r'\s+', ' ', t.text_content()).strip()
            href = c.get('href') or ''
            head = self.link(ti or href, href)
            return head + ('：' + de if de else '')
        if tag == 'a':
            txt = self.inline(c).strip()
            href = c.get('href') or ''
            if txt in ('[source]', '¶') or 'headerlink' in cls:
                return ''
            if not txt:
                txt = c.get('title') or href
            return self.link(txt, href)
        if tag == 'img':
            return self.img(c)
        if tag == 'br':
            return ' '
        if tag in ('sub', 'sup', 'abbr', 'span', 'div', 'kbd', 'samp', 'var', 'tt'):
            return self.inline(c)
        return self.inline(c)

    def link(self, txt, href):
        href = (href or '').strip()
        if not href or href.startswith('javascript'):
            return txt
        if href.startswith('#'):
            return '[%s](%s)' % (txt, href)
        if href.startswith('http') and 'odoo.com/documentation/19.0/' not in href:
            return '[%s](%s)' % (txt, href)
        base = posixpath.dirname(PAGES[self.key]['url']) + '/' if self.key in PAGES else ''
        full = urljoin(base, href)
        frag = ''
        if '#' in full:
            full, frag = full.split('#', 1)
        key = URL2KEY.get(full) or URL2KEY.get(full.rstrip('/'))
        if key:
            tgt = rel_link(self.key, key)
            return '[%s](%s#%s)' % (txt, tgt, frag) if frag else '[%s](%s)' % (txt, tgt)
        if 'odoo.com/documentation/19.0/' in full and not full.endswith(('.html', '.pdf')):
            return '[%s](%s)' % (txt, full)
        return '[%s](%s%s)' % (txt, full, '#' + frag if frag else '')

    def img(self, c):
        src = c.get('src') or ''
        alt = c.get('alt') or os.path.splitext(os.path.basename(src))[0].replace('-', ' ').replace('_', ' ')
        if not src.startswith('http'):
            src = SITE + '/_images/' + os.path.basename(src)
        return '![%s](%s)' % (alt, src)

    # ---------------- blocks
    def add(self, s):
        s = s.rstrip()
        if s.strip():
            self.out.append(s)

    def paras(self, el):
        return re.sub(r'[ \t]*\n[ \t]*', ' ', self.inline(el)).strip()

    def anchor(self, el):
        i = el.get('id')
        if i and i in self.refids:
            self.add('<a id="%s"></a>' % i)

    def code(self, el):
        pre = el.find('.//pre')
        text = (pre.text_content() if pre is not None else el.text_content())
        text = text.replace('\xa0', ' ').strip('\n')
        lang = ''
        node = el
        while node is not None:
            cls = node.get('class') or ''
            m = re.search(r'highlight-(\w+)', cls)
            if m:
                lang = m.group(1)
                break
            node = node.getparent()
        if lang in ('default', 'none', 'highlight'):
            lang = ''
        if lang == 'console':
            lang = 'bash'
        self.codes.append({'lang': lang, 'text': text})
        self.add('@@CODE_%d@@' % len(self.codes))

    def block(self, el, ind=''):
        tag = el.tag
        if not isinstance(tag, str):
            return
        cls = el.get('class') or ''
        cs = set(cls.split())
        if tag == 'section':
            self.anchor(el)
            for c in el:
                self.block(c, ind)
            return
        if re.fullmatch(r'h[1-6]', tag):
            lvl = int(tag[1])
            self.anchor(el)
            self.add('#' * lvl + ' ' + self.paras(el))
            return
        if 'headerlink' in cs or 'o_git_link' in cs:
            return
        if tag == 'p':
            if 'alert-title' in cs or 'admonition-title' in cs:
                return
            if 'rubric' in cs:
                self.add('**%s**' % self.paras(el))
                return
            t = self.paras(el)
            if t:
                self.add(t)
            return
        if tag == 'pre' or ('highlight' in cls and el.find('.//pre') is not None):
            self.code(el)
            return
        if tag == 'div' and (cs & set(ADMON_CLASS) or 'admonition' in cs):
            title = ''
            for t in el.findall('./p'):
                if 'alert-title' in (t.get('class') or '') or 'admonition-title' in (t.get('class') or ''):
                    title = t.text_content().strip()
                    break
            else:
                for t in el.findall('.//*[@class]'):
                    if 'admonition-title' in (t.get('class') or ''):
                        title = t.text_content().strip()
                        break
            label = ''
            for k, v in ADMON_CLASS.items():
                if k in cs:
                    label = v
                    break
            label = lab(title) if title else (label or '说明')
            sub = H2M(self.key, self.refids)
            sub.codes = self.codes
            for c in el:
                ccls = c.get('class') or ''
                if 'alert-title' in ccls or 'admonition-title' in ccls:
                    continue
                sub.block(c, ind)
            body = '\n\n'.join(sub.out).strip()
            lines = ['> **%s**' % label] + ['> ' + l if l.strip() else '>' for l in body.split('\n')]
            self.add('\n'.join(lines))
            return
        if tag == 'div' and 'o_toctree_card' not in cls and el.xpath('./a[contains(@class,"o_toctree_card")]'):
            lines = []
            for a in el.xpath('./a[contains(@class,"o_toctree_card")]'):
                ti = de = ''
                for t in a.iter():
                    tc = t.get('class') or ''
                    if 'card-title' in tc:
                        ti = re.sub(r'\s+', ' ', t.text_content()).strip()
                    elif 'card-text' in tc:
                        de = re.sub(r'\s+', ' ', t.text_content()).strip()
                href = a.get('href') or ''
                line = '- ' + self.link(ti or href, href)
                if de:
                    line += ' —— ' + de
                lines.append(line)
            if lines:
                self.add('\n'.join(lines))
            return
        if tag == 'div' and 'toctree-wrapper' in cs:
            if getattr(self, 'has_cards', False):
                return
            lines = []

            def walk(ul, depth):
                for li in ul.findall('li'):
                    a = li.find('a')
                    if a is not None:
                        txt = re.sub(r'\s+', ' ', a.text_content()).strip()
                        lines.append('  ' * depth + '- ' + self.link(txt, a.get('href') or ''))
                    sub = li.find('ul')
                    if sub is not None:
                        walk(sub, depth + 1)
            for ul in el.findall('ul'):
                walk(ul, 0)
            if lines:
                self.add('\n'.join(lines))
            return
        if tag in ('ul', 'ol'):
            self.lst(el, ind)
            return
        if tag == 'table':
            self.table(el)
            return
        if tag == 'dl':
            self.dl(el, ind)
            return
        if tag == 'blockquote':
            sub = H2M(self.key, self.refids)
            sub.codes = self.codes
            for c in el:
                sub.block(c, ind)
            body = '\n\n'.join(sub.out).strip()
            self.add('\n'.join('> ' + l if l.strip() else '>' for l in body.split('\n')))
            return
        if tag == 'img':
            self.add(self.img(el))
            return
        if tag == 'figure':
            for c in el:
                self.block(c, ind)
            return
        if tag in ('span', 'a') and set(cls.split()) & {'target', 'o_code'}:
            self.anchor(el)
            return
        if tag in ('div', 'article', 'main', 'li'):
            self.anchor(el)
            for c in el:
                self.block(c, ind)
            return
        if tag in ('span', 'a'):
            t = self.paras(el)
            if t:
                self.add(t)
            return
        # fallback
        for c in el:
            self.block(c, ind)

    def lst(self, el, ind=''):
        items = []
        ordered = el.tag == 'ol'
        for i, li in enumerate(el.findall('./li')):
            sub = H2M(self.key, self.refids)
            sub.codes = self.codes
            for c in li:
                sub.block(c, '')
            body = '\n'.join(sub.out).strip()
            if not body and li.text and li.text.strip():
                body = li.text.strip()
            if not body:
                continue
            marker = ('%d. ' % (i + 1)) if ordered else '- '
            lines = body.split('\n')
            pad = ' ' * len(marker)
            s = marker + lines[0]
            for l in lines[1:]:
                s += '\n' + (pad + l if l.strip() else '')
            items.append(s)
        if items:
            self.add('\n'.join(items))

    def table(self, el):
        rows = []
        for tr in el.iter('tr'):
            cells = []
            for cell in tr:
                if cell.tag not in ('td', 'th'):
                    continue
                sub = H2M(self.key, self.refids)
                sub.codes = self.codes
                for c in cell:
                    sub.block(c, '')
                txt = ' '.join(' '.join(sub.out).split())
                if not txt and cell.text:
                    txt = ' '.join(cell.text.split())
                cells.append(txt)
            if cells:
                rows.append(cells)
        if not rows:
            return
        ncol = max(len(r) for r in rows)
        rows = [r + [''] * (ncol - len(r)) for r in rows]
        def esc(s):
            return s.replace('|', '\\|')
        out = ['| ' + ' | '.join(esc(c) for c in rows[0]) + ' |',
               '|' + '|'.join(['---'] * ncol) + '|']
        for r in rows[1:]:
            out.append('| ' + ' | '.join(esc(c) for c in r) + ' |')
        self.add('\n'.join(out))

    def dl(self, el, ind=''):
        cls = el.get('class') or ''
        if 'field-list' in cls:
            lines = []
            for dt in el.findall('./dt'):
                dd = dt.getnext()
                name = ' '.join(self.inline(dt).split()).strip()
                desc = ''
                if dd is not None and dd.tag == 'dd':
                    sub = H2M(self.key, self.refids)
                    sub.codes = self.codes
                    for c in dd:
                        sub.block(c, '')
                    desc = ' '.join(' '.join(sub.out).split())
                lines.append('- **%s** — %s' % (name, desc) if desc else '- **%s**' % name)
            if lines:
                self.add('\n'.join(lines))
            return
        if 'footnote' in cls or 'citation' in cls:
            for dt in el.findall('./dt'):
                dd = dt.getnext()
                label = dt.text_content().strip().rstrip('.')
                sub = H2M(self.key, self.refids)
                sub.codes = self.codes
                if dd is not None and dd.tag == 'dd':
                    for c in dd:
                        sub.block(c, '')
                body = ' '.join(' '.join(sub.out).split())
                self.add('[%s] %s' % (label, body))
            return
        for child in el:
            if not isinstance(child.tag, str):
                continue
            if child.tag == 'dt':
                self.anchor(child)
                sig = re.sub(r'\s+', ' ', child.text_content()).replace('¶', '').replace('[source]', '').strip()
                dd = child.getnext()
                # if next sibling dt exists the dd may be missing
                if sig:
                    self.add('`%s`' % sig.replace('`', ''))
                if dd is not None and dd.tag == 'dd':
                    sub = H2M(self.key, self.refids)
                    sub.codes = self.codes
                    for c in dd:
                        sub.block(c, '')
                    self.out.extend(sub.out)
            elif child.tag == 'dd':
                continue
            else:
                self.block(child, ind)


def collect_refids():
    ids = set()
    d = '/opt/data/cache/scratch/html'
    for f in os.listdir(d):
        if not f.endswith('.html'):
            continue
        try:
            root = LH.parse(os.path.join(d, f)).getroot()
        except Exception:
            continue
        for a in root.iter('a'):
            href = a.get('href') or ''
            if '#' in href:
                frag = href.split('#', 1)[1]
                if frag:
                    ids.add(frag)
    return ids


def convert_page(key, refids):
    f = os.path.join(HTML, key + '.html')
    root = LH.parse(f).getroot()
    art = root.xpath('//article')
    if not art:
        return None
    art = art[0]
    h = H2M(key, refids)
    h.has_cards = bool(art.xpath('.//a[contains(@class,"o_toctree_card")]'))
    for c in art:
        h.block(c)
    md = '\n\n'.join(h.out)
    md = re.sub(r'\n{3,}', '\n\n', md)
    return md, h.codes


def main():
    refids = collect_refids()
    json.dump(sorted(refids), open(os.path.join(W, 'refids.json'), 'w'))
    print('refids', len(refids))
    os.makedirs(os.path.join(W, 'en'), exist_ok=True)
    ok = 0
    for key in PAGES:
        r = convert_page(key, refids)
        if not r:
            print('SKIP', key)
            continue
        md, codes = r
        pkey = PAGES[key]['key']
        open(os.path.join(W, 'en', pkey + '.md'), 'w', encoding='utf-8').write(md)
        d = os.path.join(W, 'blocks', pkey)
        os.makedirs(d, exist_ok=True)
        json.dump(codes, open(os.path.join(d, '_codes.json'), 'w'), ensure_ascii=False)
        for i, c in enumerate(codes, 1):
            open(os.path.join(d, '%d.txt' % i), 'w', encoding='utf-8').write(c['text'])
        ok += 1
    print('converted', ok)

if __name__ == '__main__':
    main()
