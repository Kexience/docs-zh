#!/usr/bin/env python3
"""Convert Odoo Sphinx rst docs -> structure-preserving English markdown.

Code blocks become @@CODE_n@@ placeholders; internal links become @@A:<page>::<b64heading>@@
anchors resolved after translation.
"""
import os, re, sys, json, base64, glob, csv, io, collections
sys.path.insert(0, '/opt/data/cache/scratch/pylibs')

from docutils import nodes
from docutils.core import publish_doctree
from docutils.parsers.rst import Directive, directives, roles
from docutils.parsers.rst.directives import unchanged

ROOT = '/opt/data/cache/scratch/odoo-doc/content'
DOCROOT = os.path.join(ROOT, 'developer')
WORK = '/opt/data/cache/scratch/.work'
SITE = 'https://www.odoo.com/documentation/19.0'

# ---------------------------------------------------------------- page inventory
def page_key(rel):
    return rel[:-4].replace('/', '__')

def url_for(rel):
    # content/developer/tutorials/backend.rst -> developer/tutorials/backend.html
    p = 'developer/' + rel
    if p.endswith('/index.rst'):
        return SITE + '/' + p[:-len('index.rst')]
    return SITE + '/' + p[:-4] + '.html'

def local_for(rel):
    p = rel[:-4]
    if p.endswith('/index'):
        return 'developer/' + p[:-len('index')] + 'index.md'
    return 'developer/' + p + '.md'

def rel_link(src_rel, tgt_rel):
    """markdown-relative path from src page to tgt page"""
    src = local_for(src_rel).split('/')[:-1]
    tgt = local_for(tgt_rel).split('/')
    common = 0
    while common < len(src) and common < len(tgt) - 1 and src[common] == tgt[common]:
        common += 1
    up = ['..'] * (len(src) - common)
    out = up + tgt[common:]
    s = '/'.join(out)
    return s if s.startswith('.') else './' + s

# ---------------------------------------------------------------- indexes
labels = {}      # label -> (rel, heading text or None)
titles = {}      # rel -> page title
children = {}    # rel -> [rel...] from toctree

PUNCT = set('=-~^"\'`#*+.:_')

def headings_of(raw):
    """[(pos, title)] of section titles in an rst source"""
    lines = raw.split('\n')
    out = []
    i = 0
    n = len(lines)
    def isp(l):
        t = l.strip()
        return len(t) >= 3 and set(t) <= PUNCT and len(set(t)) == 1
    while i < n:
        l = lines[i]
        if isp(l) and i + 2 < n and lines[i+1].strip() and not isp(lines[i+1]) and isp(lines[i+2]):
            out.append((sum(len(x)+1 for x in lines[:i+1]), lines[i+1].strip()))
            i += 3
            continue
        if l.strip() and not isp(l) and i + 1 < n and isp(lines[i+1]) and len(lines[i+1].strip()) >= len(l.strip()) * 0.6:
            out.append((sum(len(x)+1 for x in lines[:i]), l.strip()))
            i += 2
            continue
        i += 1
    return out

def rst_title(text):
    h = headings_of(text)
    return h[0][1] if h else None

INC_RE = re.compile(r'^(\s*)\.\. include::\s*(\S+)\s*$', re.M)

def expand_includes(text, base, depth=0):
    if depth > 6:
        return text
    def rep(m):
        indent, path = m.group(1), m.group(2)
        p = os.path.normpath(os.path.join(base, path))
        if not os.path.exists(p):
            return ''
        try:
            sub = open(p, encoding='utf-8', errors='replace').read()
        except Exception:
            return ''
        sub = expand_includes(sub, os.path.dirname(p), depth + 1)
        return '\n'.join(indent + l if l.strip() else '' for l in sub.split('\n'))
    return INC_RE.sub(rep, text)

def build_index():
    files = sorted(glob.glob(os.path.join(DOCROOT, '**/*.rst'), recursive=True))
    for f in files:
        rel = os.path.relpath(os.path.abspath(f), os.path.abspath(DOCROOT)).replace('\\', '/')
        raw = open(f, encoding='utf-8', errors='replace').read()
        titles[rel] = rst_title(raw) or rel
        # collect labels with the nearest following heading
        pos_labels = [(m.start(), m.group(1)) for m in re.finditer(r'^\.\. _([^:\n]+):\s*$', raw, re.M)]
        head_pos = headings_of(raw)
        for pos, lab in pos_labels:
            nxt = [t for p, t in head_pos if p > pos]
            labels[lab] = (rel, nxt[0] if nxt else None)
        # toctree children
        for m in re.finditer(r'^\.\. toctree::\s*\n((?:[ \t]+.*\n|\n)+)', raw, re.M):
            entries = []
            for line in m.group(1).split('\n'):
                s = line.strip()
                if not s or s.startswith(':'):
                    continue
                entries.append(s)
            d = os.path.dirname(rel)
            kids = []
            for e in entries:
                p = os.path.normpath(os.path.join(d, e)).replace('\\', '/')
                if p == '.':
                    p = ''
                for cand in (p + '.rst', p + '/index.rst'):
                    f2 = glob.glob(os.path.join(DOCROOT, cand))
                    if f2:
                        kids.append(os.path.relpath(f2[0], DOCROOT))
                        break
            children[rel] = kids
    return sorted(titles)

# ---------------------------------------------------------------- role preprocessing
CODE_ROLES = {'file', 'command', 'option', 'samp', 'code', 'mod', 'class', 'meth', 'func',
              'attr', 'data', 'envvar', 'program', 'icon', 'obj', 'exc', 'const', 'var'}
BOLD_ROLES = {'guilabel', 'menuselection', 'term', 'kbd', 'key', 'command-opt'}

ROLE_RE = re.compile(r':([a-zA-Z][a-zA-Z0-9_:+-]*):`([^`]*)`', re.S)

def b64(s):
    return base64.urlsafe_b64encode(s.encode('utf-8')).decode('ascii').rstrip('=')

def resolve_ref(src_rel, target):
    """target may be 'label' or 'text <label>'"""
    tgt = target.strip()
    if '#' in tgt and not tgt in labels:
        tgt = tgt
    if tgt in labels:
        return labels[tgt]
    # dotted / relative doc name
    base = os.path.dirname(src_rel)
    for cand in (tgt, tgt.lstrip('/'), os.path.normpath(os.path.join(base, tgt))):
        c = cand.replace('\\', '/').lstrip('./')
        for suf in ('.rst', '/index.rst'):
            p = c + suf
            if p in titles:
                return (p, None)
    return None

def rewrite_roles(text, src_rel):
    def rep(m):
        role, body = m.group(1), m.group(2)
        mm = re.match(r'^(.*?)\s*<([^<>]+)>$', body, re.S)
        disp, target = (mm.group(1).strip(), mm.group(2).strip()) if mm else ('', body.strip())
        if role in ('ref', 'doc', 'any'):
            t = target if not target.startswith('~') else target[1:]
            if role == 'doc' and not mm:
                t = target.strip()
            r = resolve_ref(src_rel, t.replace('~', ''))
            if r:
                page, head = r
                if not disp:
                    disp = head or titles.get(page, page)
                url = rel_link(src_rel, page) + ('@@A:' + page + '::' + b64(head) + '@@' if head else '')
                return '`%s <%s>`_' % (disp, url)
            return '`%s`' % (disp or target)
        if role == 'abbr':
            return (disp or body.split('(')[0]).strip()
        if role == 'samp':
            return '``%s``' % body.strip()
        if role in ('download', 'literal'):
            return '``%s``' % (disp or body.strip())
        if role in CODE_ROLES:
            t = body.strip().lstrip('~')
            return '``%s``' % (t if not mm else disp or t)
        if role in BOLD_ROLES:
            t = body.strip()
            if role == 'menuselection':
                t = t.replace('-->', '‣').replace('---', '‣')
            return '**%s**' % t
        if role in ('dfn', 'emphasis'):
            return '*%s*' % (disp or body.strip())
        return '`%s`' % (disp or body.strip())
    return ROLE_RE.sub(rep, text)

SUBST_RE = re.compile(r'\|([a-zA-Z0-9_-]+)\|')

def strip_sphinx_pre(text):
    """remove directives we don't want in the doctree"""
    text = re.sub(r'^:[a-z-]+:.*$\n?', '', text, flags=re.M)   # :orphan: :show-content: etc.
    text = re.sub(r'^\.\. (default-domain|highlight|currentmodule|module|rst-class|section-numbering)::.*\n((?:[ \t]+.*\n|\n)*)', '', text, flags=re.M)
    text = re.sub(r'^\.\. raw::\s*html\s*\n((?:[ \t]+.*\n|\n)*)', '', text, flags=re.M)
    text = re.sub(r'^([ \t]*)\.\. raw::.*\n((?:[ \t]+.*\n|\n)*)', '', text, flags=re.M)
    return text

# ---------------------------------------------------------------- stub directives
class Permissive(dict):
    def __missing__(self, key):
        return unchanged
    def __contains__(self, key):
        return True

class GenericDirective(Directive):
    has_content = True
    required_arguments = 0
    optional_arguments = 3
    final_argument_whitespace = True
    option_spec = Permissive()

    def run(self):
        node = nodes.container()
        node['_arg'] = ' '.join(self.arguments)
        if self.content:
            self.state.nested_parse(self.content, self.content_offset, node)
        return [node]

class LabelDirective(GenericDirective):
    """js:function / attribute / method / automethod ... produce a bold signature + body"""
    def run(self):
        node = nodes.container()
        arg = ' '.join(self.arguments).strip()
        if arg:
            p = nodes.paragraph()
            p['_raw_sig'] = arg
            node += p
        if self.content:
            self.state.nested_parse(self.content, self.content_offset, node)
        return [node]

class CalloutDirective(GenericDirective):
    kind = 'example'
    def run(self):
        node = nodes.container()
        node['_callout'] = self.kind
        node['_arg'] = ' '.join(self.arguments).strip()
        if self.content:
            self.state.nested_parse(self.content, self.content_offset, node)
        return [node]
    def __init_subclass__(cls, **kw):
        super().__init_subclass__(**kw)

class ListTableDirective(GenericDirective):
    def run(self):
        node = nodes.container()
        node['_listtable'] = True
        node['_header_rows'] = 1 if str(self.options.get('header-rows', '0')).strip() == '1' else 0
        if self.content:
            self.state.nested_parse(self.content, self.content_offset, node)
        return [node]

class CsvTableDirective(GenericDirective):
    def run(self):
        node = nodes.container()
        body = '\n'.join(self.content)
        try:
            rows = list(csv.reader(io.StringIO(body)))
        except Exception:
            rows = [l.split(',') for l in body.split('\n')]
        node['_csvtable'] = [[c.strip() for c in r] for r in rows if any(c.strip() for c in r)]
        node['_caption'] = ' '.join(self.arguments).strip()
        return [node]

class CardsDirective(GenericDirective):
    pass

class ToctreeDirective(Directive):
    has_content = True
    required_arguments = 0
    optional_arguments = 0
    option_spec = Permissive()
    def run(self):
        return []

def register_stubs():
    names = ['toctree', 'list-table', 'csv-table', 'glossary', 'cards', 'card', 'tabs',
             'group-tab', 'tab', 'rubric', 'include-code', 'graphviz', 'graph',
             'automethod', 'autoclass', 'automodule', 'automodel', 'autoattribute',
             'autofunction', 'autodecorator', 'autodata', 'attribute', 'method', 'class',
             'staticmethod', 'classmethod', 'function', 'data', 'js:function', 'js:method',
             'js:class', 'js:attribute', 'js:data', 'py:method', 'py:function', 'py:class',
             'js:module', 'versionadded', 'versionchanged', 'deprecated', 'literalinclude',
             'spoiler', 'example', 'exercise', 'testsetup', 'highlight']
    for n in names:
        directives.register_directive(n, GenericDirective)
    directives.register_directive('toctree', ToctreeDirective)
    directives.register_directive('list-table', ListTableDirective)
    directives.register_directive('csv-table', CsvTableDirective)
    for n in ['automethod', 'autoclass', 'automodule', 'automodel', 'autoattribute',
              'autofunction', 'autodecorator', 'autodata', 'attribute', 'method', 'class',
              'staticmethod', 'classmethod', 'function', 'data', 'js:function', 'js:method',
              'js:class', 'js:attribute', 'js:data', 'py:method', 'py:function', 'py:class',
              'versionadded', 'versionchanged', 'deprecated', 'rubric', 'graphviz', 'graph']:
        directives.register_directive(n, LabelDirective)
    for n in ['example', 'exercise']:
        k = n
        cls = type('C_' + n, (CalloutDirective,), {'kind': k})
        directives.register_directive(n, cls)
    for n in ['note', 'warning', 'tip', 'danger', 'caution', 'important', 'hint', 'attention', 'error', 'seealso']:
        pass  # docutils builtins cover all but seealso
    directives.register_directive('seealso', type('SeeAlso', (CalloutDirective,), {'kind': 'seealso'}))
    directives.register_directive('spoiler', type('Spoiler', (CalloutDirective,), {'kind': 'spoiler'}))
    for n in ['automethod', 'autoclass', 'automodule']:
        pass
    # register unknown-roles fallback
    for r in ['ref', 'doc', 'any', 'abbr', 'samp', 'download', 'guilabel', 'menuselection',
              'term', 'dfn', 'kbd', 'command', 'option', 'file', 'mod', 'icon', 'envvar',
              'program', 'literal']:
        try:
            roles.register_generic_role(r, nodes.literal)
        except Exception:
            pass

# ---------------------------------------------------------------- walker
class Walker:
    def __init__(self, src_rel):
        self.src = src_rel
        self.key = page_key(src_rel)
        self.out = []
        self.codes = []
        self.headings = []   # (level, text)
        self.sec = 0

    # ---------- inline
    def inline(self, node):
        t = node.tagname
        if isinstance(node, nodes.Text):
            return str(node)
        if t in ('paragraph', 'title', 'term', 'caption', 'rubric'):
            return ''.join(self.inline(c) for c in node.children)
        if t == 'reference':
            txt = ''.join(self.inline(c) for c in node.children)
            uri = node.get('refuri') or ''
            return '[%s](%s)' % (txt, uri) if uri else txt
        if t in ('emphasis',):
            return '*%s*' % ''.join(self.inline(c) for c in node.children)
        if t in ('strong',):
            return '**%s**' % ''.join(self.inline(c) for c in node.children)
        if t in ('literal', 'title_reference'):
            s = ''.join(self.inline(c) for c in node.children)
            return '`%s`' % s.replace('`', '')
        if t in ('subscript', 'superscript'):
            return ''.join(self.inline(c) for c in node.children)
        if t == 'footnote_reference':
            lab = node.get('refid') or ''.join(self.inline(c) for c in node.children)
            return ' [%s]' % ''.join(self.inline(c) for c in node.children)
        if t in ('image',):
            return self.image(node)
        if t == 'problematic':
            return ''.join(self.inline(c) for c in node.children)
        if t in ('inline', 'abbreviation', 'acronym', 'generated'):
            return ''.join(self.inline(c) for c in node.children)
        if isinstance(node, nodes.Inline):
            return ''.join(self.inline(c) for c in node.children)
        return ''.join(self.inline(c) for c in node.children)

    def image(self, node):
        uri = node.get('uri', '')
        alt = node.get('alt') or os.path.splitext(os.path.basename(uri))[0].replace('-', ' ').replace('_', ' ')
        if uri.startswith('http') or uri.startswith('//'):
            src = uri
        else:
            src = SITE + '/_images/' + os.path.basename(uri)
        return '![%s](%s)' % (alt, src)

    # ---------- blocks
    def add(self, s):
        t = s.rstrip()
        if t:
            self.out.append(t)

    def block(self, node, depth=0):
        t = node.tagname
        if t in ('section',):
            self.sec += 1
            lvl = min(self.sec, 6)
            title = ''
            kids = list(node.children)
            if kids and kids[0].tagname == 'title':
                title = self.inline(kids[0]).strip()
                kids = kids[1:]
            self.headings.append((lvl, title))
            self.add('#' * lvl + ' ' + title)
            for c in kids:
                self.block(c, depth + 1)
            self.sec -= 1
            return
        if t == 'container' and node.get('_callout'):
            kind = node['_callout']
            arg = node.get('_arg') or ''
            label = MAP_LABEL.get(kind, kind.capitalize())
            head = '> **%s%s**' % (label, ('：' + arg) if arg else '')
            sub = Walker(self.src)
            sub.codes = self.codes
            for c in node.children:
                if c.get('_raw_sig') or (c.tagname == 'paragraph' and c.get('_raw_sig')):
                    pass
                sub.block(c)
            body = '\n\n'.join(sub.out).strip('\n')
            lines = [head] + ['> ' + l if l else '>' for l in body.split('\n')]
            self.add('\n'.join(lines))
            return
        if t == 'paragraph':
            sig = node.get('_raw_sig')
            txt = re.sub(r'\s*\n\s*', ' ', self.inline(node)).strip()
            if sig:
                self.add('`%s`' % sig)
                if not txt:
                    return
            self.add(txt)
            return
        if t == 'container' and node.get('_arg') and not node.children:
            self.add('`%s`' % node['_arg'])
            return
        if t in ('literal_block', 'doctest_block', 'line_block'):
            body = node.astext()
            self.codes.append(body)
            self.add('@@CODE_%d@@' % len(self.codes))
            return
        if t in ('bullet_list', 'enumerated_list'):
            for i, li in enumerate(node.children):
                marker = '- ' if t == 'bullet_list' else '%d. ' % (i + 1)
                sub = Walker(self.src)
                sub.codes = self.codes
                for c in li.children:
                    sub.block(c, depth + 1)
                body = '\n\n'.join(sub.out).strip('\n')
                if not body:
                    continue
                lines = body.split('\n')
                pad = ' ' * len(marker)
                s = marker + lines[0]
                for l in lines[1:]:
                    s += '\n' + (pad + l if l.strip() else '')
                self.add(s)
            return
        if t == 'definition_list':
            for item in node.children:
                terms = []
                body = ''
                for c in item.children:
                    if c.tagname == 'term':
                        terms.append(self.inline(c).strip())
                    elif c.tagname == 'classifier':
                        terms[-1] += ' : ' + self.inline(c).strip()
                    elif c.tagname == 'definition':
                        sub = Walker(self.src)
                        sub.codes = self.codes
                        for cc in c.children:
                            sub.block(cc, depth + 1)
                        body = '\n\n'.join(sub.out).strip('\n')
                self.add('**%s**\n\n%s' % ('、'.join(terms), body))
            return
        if t == 'table':
            self.table_from_docutils(node)
            return
        if t == 'container' and node.get('_listtable'):
            self.listtable(node)
            return
        if t == 'container' and node.get('_csvtable') is not None:
            rows = node['_csvtable']
            self.add(md_table(rows))
            return
        if t in ('note', 'warning', 'tip', 'danger', 'caution', 'important', 'hint',
                 'attention', 'error', 'admonition'):
            label = MAP_LABEL.get(t, t.capitalize())
            title = ''
            kids = list(node.children)
            if t == 'admonition' and kids and kids[0].tagname == 'title':
                title = '：' + self.inline(kids[0]).strip()
                kids = kids[1:]
            sub = Walker(self.src)
            sub.codes = self.codes
            for c in kids:
                sub.block(c, depth + 1)
            body = '\n\n'.join(sub.out).strip('\n')
            lines = ['> **%s%s**' % (label, title)] + ['> ' + l if l.strip() else '>' for l in body.split('\n')]
            self.add('\n'.join(lines))
            return
        if t == 'container':
            for c in node.children:
                self.block(c, depth + 1)
            return
        if t == 'block_quote':
            sub = Walker(self.src)
            sub.codes = self.codes
            for c in node.children:
                sub.block(c, depth + 1)
            body = '\n\n'.join(sub.out).strip('\n')
            self.add('\n'.join('> ' + l if l.strip() else '>' for l in body.split('\n')))
            return
        if t == 'field_list':
            for f in node.children:
                name = self.inline(f.children[0]).strip()
                sub = Walker(self.src)
                sub.codes = self.codes
                for c in f.children[1:]:
                    sub.block(c, depth + 1)
                self.add('**%s**：%s' % (name, '\n\n'.join(sub.out).strip()))
            return
        if t == 'footnote':
            sub = Walker(self.src)
            sub.codes = self.codes
            for c in node.children:
                if c.tagname == 'label':
                    continue
                sub.block(c, depth + 1)
            self.add('> %s' % '\n\n'.join(sub.out).strip().replace('\n', ' '))
            return
        if t in ('image',):
            self.add(self.image(node))
            return
        if t == 'figure':
            cap = ''
            for c in node.children:
                if c.tagname == 'image':
                    self.add(self.image(c))
                elif c.tagname == 'caption':
                    cap = self.inline(c).strip()
            if cap:
                self.add('*%s*' % cap)
            return
        if t in ('target', 'comment', 'transition', 'system_message', 'raw', 'substitution_definition'):
            return
        if t == 'title':
            self.add('**%s**' % self.inline(node).strip())
            return
        if isinstance(node, nodes.Element):
            for c in node.children:
                self.block(c, depth + 1)

    def table_from_docutils(self, node):
        rows = []
        for row in node.findall(nodes.row):
            cells = ['' for _ in row.children]
            for i, e in enumerate([c for c in row.children if c.tagname == 'entry']):
                sub = Walker(self.src)
                sub.codes = self.codes
                for c in e.children:
                    sub.block(c)
                cells[i] = ' '.join('\n\n'.join(sub.out).split())
            rows.append(cells)
        if rows:
            self.add(md_table(rows))

    def listtable(self, node):
        rows = []
        hdr = node.get('_header_rows', 0)
        for bl in node.findall(nodes.bullet_list):
            for li in bl.children:
                cells = []
                for c in li.children:
                    sub = Walker(self.src)
                    sub.codes = self.codes
                    sub.block(c)
                    cells.append(' '.join('\n\n'.join(sub.out).split()))
                rows.append(cells)
            break
        if rows:
            self.add(md_table(rows, header=hdr))

MAP_LABEL = {'note': '注意', 'warning': '警告', 'tip': '提示', 'danger': '危险',
             'caution': '小心', 'important': '重要', 'hint': '提示', 'attention': '注意',
             'error': '错误', 'admonition': '提示', 'seealso': '另见', 'example': '示例',
             'exercise': '练习', 'spoiler': '展开'}

def md_table(rows, header=1):
    if not rows:
        return ''
    ncol = max(len(r) for r in rows)
    rows = [r + [''] * (ncol - len(r)) for r in rows]
    def esc(s):
        return s.replace('|', '\\|').replace('\n', ' ')
    out = []
    if not rows:
        return ''
    h = rows[0] if header else [''] * ncol
    out.append('| ' + ' | '.join(esc(c) for c in h) + ' |')
    out.append('|' + '|'.join(['---'] * ncol) + '|')
    for r in (rows[1:] if header else rows):
        out.append('| ' + ' | '.join(esc(c) for c in r) + ' |')
    return '\n'.join(out)

# ---------------------------------------------------------------- main convert
def convert(rel):
    f = os.path.join(DOCROOT, rel)
    raw = open(f, encoding='utf-8', errors='replace').read()
    raw = expand_includes(raw, os.path.dirname(f))
    raw = strip_sphinx_pre(raw)
    raw = re.sub(r'^\.\. _([^:\n]+):\s*$', '', raw, flags=re.M)
    raw = re.sub(r'^\s*\.\. \[[^\]]*\]\s.*$', '', raw, flags=re.M)   # citations defs
    raw = rewrite_roles(raw, rel)
    raw = SUBST_RE.sub(lambda m: m.group(0), raw)
    try:
        doctree = publish_doctree(raw, settings_overrides={
            'report_level': 5, 'halt_level': 5, 'warning_stream': open(os.devnull, 'w'),
            'file_insertion_enabled': True, 'raw_enabled': False,
            'syntax_highlight': 'none', 'doctitle_xform': False,
            'sectsubtitle_xform': False, 'embed_stylesheet': False,
            'trim_footnote_reference_space': True,
        })
    except Exception as e:
        print('PARSE FAIL', rel, e, file=sys.stderr)
        return None
    w = Walker(rel)
    for c in doctree.children:
        w.block(c)
    md = '\n\n'.join(w.out)
    md = re.sub(r'\n{3,}', '\n\n', md)
    # md links produced by rewrite_roles end with '_' -> fix
    md = re.sub(r'`([^`]+) <([^>]+)>`_', lambda m: '[%s](%s)' % (m.group(1), m.group(2)), md)
    md = re.sub(r'`([^`<>]+)`', lambda m: '`%s`' % m.group(1), md)
    return md, w.codes, w.headings

def main():
    files = build_index()
    print('pages', len(files))
    os.makedirs(WORK, exist_ok=True)
    meta = {}
    for rel in files:
        r = convert(rel)
        if not r:
            continue
        md, codes, heads = r
        key = page_key(rel)
        d = os.path.join(WORK, 'blocks', key)
        os.makedirs(d, exist_ok=True)
        for i, c in enumerate(codes, 1):
            open(os.path.join(d, '%d.txt' % i), 'w', encoding='utf-8').write(c)
        open(os.path.join(WORK, 'en', key + '.md'), 'w', encoding='utf-8') if os.path.isdir(os.path.join(WORK, 'en')) else None
        meta[rel] = {'url': url_for(rel), 'local': local_for(rel), 'key': key,
                     'codes': len(codes), 'headings': heads,
                     'children': children.get(rel, []),
                     'title': titles.get(rel)}
    os.makedirs(os.path.join(WORK, 'en'), exist_ok=True)
    for rel in files:
        if rel not in meta:
            continue
        p = os.path.join(WORK, 'en', meta[rel]['key'] + '.md')
        md, codes, heads = convert(rel)
        open(p, 'w', encoding='utf-8').write(md)
    json.dump(meta, open(os.path.join(WORK, 'pages.json'), 'w'), ensure_ascii=False, indent=1)
    json.dump(labels, open(os.path.join(WORK, 'labels.json'), 'w'), ensure_ascii=False, indent=1)
    print('done', len(meta))

if __name__ == '__main__':
    register_stubs()
    main()
