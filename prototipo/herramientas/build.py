"""Arma el prototipo en un solo archivo HTML que funciona sin conexión.

Uso (desde la raíz del repositorio):
    python prototipo/herramientas/build.py prototipo/fuentes prototipo/index.html

Lee canvas.json y las vistas *.dc.html de la carpeta de fuentes, y las une con
runtime.js y shell.html (de esta misma carpeta).
"""
import json, re, os, sys, html
from html.parser import HTMLParser

SRC = sys.argv[1]
OUT = sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
VOID = {'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr'}

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = ['#root', {}, []]
        self.stack = [self.root]
    def handle_starttag(self, tag, attrs):
        tag = self.fix(tag)
        node = [tag, {self.fixa(k): (v if v is not None else '') for k, v in attrs}, []]
        self.stack[-1][2].append(node)
        if tag not in VOID:
            self.stack.append(node)
    def handle_startendtag(self, tag, attrs):
        tag = self.fix(tag)
        self.stack[-1][2].append([tag, {self.fixa(k): (v if v is not None else '') for k, v in attrs}, []])
    def handle_endtag(self, tag):
        tag = self.fix(tag)
        if tag in VOID: return
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                return
    def handle_data(self, d):
        self.stack[-1][2].append(d)
    # html.parser pone todo en minúsculas: devolvemos las mayúsculas de SVG y de los eventos
    SVG = {t.lower(): t for t in ['viewBox','preserveAspectRatio','foreignObject','linearGradient','radialGradient','clipPath','textPath','markerWidth','markerHeight','refX','refY','gradientUnits','stdDeviation','patternUnits','markerUnits','pathLength','textLength','lengthAdjust','gradientTransform','patternTransform','clipPathUnits','maskUnits','startOffset']}
    def fix(self, t): return self.SVG.get(t, t)
    def fixa(self, k): return self.SVG.get(k, k)

def strip_ws(nodes, pre=False):
    out = []
    for n in nodes:
        if isinstance(n, str):
            if not pre and n.strip() == '':
                if '\n' in n: continue
            out.append(n)
        else:
            n[2] = strip_ws(n[2], pre or n[0] in ('pre', 'textarea'))
            out.append(n)
    return out

def parse(path):
    s = open(path, encoding='utf-8').read().replace('\r\n', '\n')
    m = re.search(r'<x-dc>(.*)</x-dc>', s, re.S)
    body = m.group(1)
    hm = re.search(r'<helmet>(.*?)</helmet>', body, re.S)
    helmet = hm.group(1).strip() if hm else ''
    body = body[:hm.start()] + body[hm.end():] if hm else body
    sm = re.search(r'<script type="text/x-dc" data-dc-script data-props=\'(.*?)\'>(.*?)</script>', s, re.S)
    props = json.loads(html.unescape(sm.group(1))) if sm else {}
    script = sm.group(2) if sm else 'class Component extends DCLogic { renderVals(){ return {}; } }'
    title = re.search(r'<title>(.*?)</title>', s, re.S)
    p = P(); p.feed(body); p.close()
    tree = strip_ws(p.root[2])
    defaults = {k: v.get('default') for k, v in props.items() if isinstance(v, dict) and 'default' in v and not k.startswith('$')}
    return dict(helmet=helmet, script=script, tree=tree, defaults=defaults)

canvas = json.load(open(os.path.join(SRC, 'canvas.json'), encoding='utf-8'))
pages = canvas.get('pages') or [{'id': 'p', 'name': 'Vistas'}]
first = pages[0]['id']
views = []
for f in canvas['order']:
    b = canvas['boards'][f]
    d = parse(os.path.join(SRC, f))
    d.update(file=f, title=b.get('title') or f.replace('.dc.html', ''), w=b['w'], h=b['h'],
             fill=b.get('expand') == 'fill', page=b.get('page') or first, x=b['x'], y=b['y'])
    views.append(d)
order = {p['id']: i for i, p in enumerate(pages)}
views.sort(key=lambda v: (order.get(v['page'], 99), v['y'], v['x']))
notes = [dict(page=n.get('page') or first, text=n['text']) for n in canvas.get('notes', {}).values() if not n.get('kind')]

runtime = open(os.path.join(HERE, 'runtime.js'), encoding='utf-8').read()
shell = open(os.path.join(HERE, 'shell.html'), encoding='utf-8').read()
data = dict(title=canvas.get('title', 'Prototipo'), pages=pages, views=views, notes=notes, runtime=runtime)
js = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/').replace('<!--', '<\\!--')
out = shell.replace('/*__DATA__*/null', js).replace('__TITLE__', html.escape(data['title']))
open(OUT, 'w', encoding='utf-8', newline='\n').write(out)
print('ok', len(views), 'vistas', round(len(out) / 1024), 'KB')
