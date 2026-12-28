"""Bring icons from KDE-plasma-luna into this theme: 16 px, with the outer shadow built in.

Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

A library for throwaway scripts in a scratch directory (see instructions/batch-icons.md):

    import sys; sys.dont_write_bytecode = True
    sys.path.insert(0, '<repo>/instructions')
    from icon_port import *
    out = Port('<scratch>', agent='<tool> (<model> / <model id>)')

    out.icon('mime/json', 'mime/json')                       # the sister's .16.svg as it is
    out.icon('mime/html', 'mime/html', top=['g1529'], drop=['path42'], inner='soft')
                                                             # g1529 lies on the page and gets an internal shadow;
                                                             # path42, the sister's own one, is left out
    out.compose('mime/x', ['mime/y'], fit('mime/file', PAGE, 'page'), lift(fit('mime/y', (4, 6, 8, 8), 'ball', keep=['g3']), 'soft'))
                                                             # drawn here from parts, back to front
    out.no_shadow('mime/x')                                  # only for icons made of thin lines or letters
    # line(obj)                                              an object of thin lines beside solid ones: no outer shadow
    out.finish()                                             # checks, shadows, review sheet

`finish` writes <scratch>/flat/<name>.16.svg (no shadow, checked with the sister's
check-icon.py), <scratch>/new/<name>.svg (the final icon) and <scratch>/sheet.png.
It changes nothing in either repository. Needs: inkscape, Pillow, numpy.
"""
import copy, datetime, os, pathlib, re, subprocess, sys
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

sys.dont_write_bytecode = True
ROOT = pathlib.Path(__file__).resolve().parent.parent
SISTER = ROOT.parent / 'KDE-plasma-luna'
sys.path.insert(0, str(SISTER / 'instructions'))
import icon_parts as ip                                                    # noqa: E402
from icon_parts import lg, rg, path, group, define, recolour, silver       # noqa: E402,F401
import numpy as np                                                         # noqa: E402
from PIL import Image, ImageDraw                                           # noqa: E402

BLUR, OPACITY, OFFSET = .030625, .75, .5     # images/Values.txt, see AGENTS.md "Shadow"
GLYPH = (.3, 2.5)                            # strokes of a very simple icon, see compose(glyph=)
PAGE = (1.5, 0, 12, 15)                      # where a file page sits
SHEET = 'M2.5,1 h7.76 l2.24,2.8 V14 h-10 z'  # its surface, inside the border
_picked = [0]


def source(name):
    """Name of the sister's 16 px version if it has one, else of its master."""
    return ip._variant(name)


def _shapes(e):
    """Drawn shapes below e, without definitions."""
    for c in e:
        if not isinstance(c.tag, str) or c.tag.split('}')[-1] in ('defs', 'clipPath', 'mask'):
            continue
        if c.tag.split('}')[-1] in ip.SHAPES + ('use',):
            yield c
        yield from _shapes(c)


def pick(name, keep=(), drop=()):
    """Copy of a sister icon with only the elements `keep` (ids; all if empty) and without `drop`."""
    r, vb = ip.load(name, drop)
    if keep:
        wanted = {e for k in r.iter() if k.get('id') in keep for e in k.iter()}

        def prune(e):
            for c in list(e):
                if c.tag == ip._q('defs') or c in wanted:
                    continue
                prune(c)
                if not len(c):
                    e.remove(c)
        prune(r)
    _picked[0] += 1
    f = os.path.join(ip._tmp, f'pick{_picked[0]}')
    r.set('viewBox', ' '.join(map(str, vb)))
    ET.ElementTree(r).write(f + '.svg')
    return f


def fit(name, box, id, keep=(), drop=(), **kw):
    """Part of a sister icon scaled into box=(x, y, w, h); options as in icon_parts.part()."""
    kw.setdefault('strokes', ip.STROKES_16)
    return ip.part(name if name in ip._drawn else pick(name, keep, drop), box, id, **kw)


def named(name):
    """Copy of a sister icon where elements without an id are called e0, e1, ... in document order."""
    r, vb = ip.load(name)
    for i, e in enumerate(e for e in r.iter() if isinstance(e.tag, str) and not e.get('id')):
        e.set('id', f'e{i}')
    _picked[0] += 1
    f = os.path.join(ip._tmp, f'named{_picked[0]}')
    r.set('viewBox', ' '.join(map(str, vb)))
    ET.ElementTree(r).write(f + '.svg')
    return f


def split(name, front, box=(0, 0, 15, 15), drop=()):
    """A master as two objects: the elements `front` before the rest, both where the master has them."""
    x, y, w, h = ip.bbox(pick(name, drop=drop))
    k = min(box[2] / w, box[3] / h)
    ox, oy = box[0] + (box[2] - k * w) / 2, box[1] + (box[3] - k * h) / 2
    out = []
    for id, f in (('back', pick(name, drop=[*drop, *front])), ('front', pick(name, keep=front, drop=drop))):
        a, b, c, d = ip.bbox(f)
        out.append(ip.part(f, (ox + k * (a - x), oy + k * (b - y), k * c, k * d), id, strokes=ip.STROKES_16))
    return out


def _report_thinned(g, name, limit):
    """Say so when the stroke limit makes lines of the sister's 16 px drawing thinner (AGENTS.md)."""
    found = []

    def walk(e, k, width, stroke):
        if not isinstance(e.tag, str) or e.tag == ip._q('defs'):
            return
        k *= ip._scale(e.get('transform'))
        d = ip._style(e)
        width = d.get('stroke-width') or e.get('stroke-width') or width
        stroke = d.get('stroke') or e.get('stroke') or stroke
        if e.tag.split('}')[-1] in ip.SHAPES and stroke not in (None, 'none'):
            w = float(re.match(r'[\d.eE+-]+', width or '1')[0]) * k
            if w > limit * 1.1:
                found.append(w)
        for c in e:
            walk(c, k, width, stroke)
    walk(g, 1, None, None)
    if found:
        print(f'THINNED {os.path.basename(name)} ({g.get("id")}): {len(found)} line(s), up to {max(found):.2f} px, cut to {limit} px; '
              'compare with the .16.svg at 16 px, keep them with glyph=')


def whole(name, id, keep=(), drop=(), strokes=ip.STROKES_16):
    """A 16 px sister icon, or some elements of it, exactly where they are."""
    r, vb = ip.load(pick(name, keep, drop))
    assert vb[2] == vb[3] == 16, f'{name} is not a 16 px drawing'
    ip._count[0] += 1
    r = ip._prefix(r, f'{id}{ip._count[0]}-')
    g = ET.Element(ip._q('g'), {'id': id})
    g.extend(list(r))
    _report_thinned(g, name, strokes[1])
    ip._clamp(g, 1, *strokes)
    return g


def grow(*objects, strokes=ip.STROKES_16):
    """The objects enlarged together to the full 15 px, for sister icons that are a bit small."""
    f = os.path.join(ip._tmp, f'grow{ip._count[0]}')
    pathlib.Path(f + '.svg').write_text(Port._svg(None, objects))
    x, y, w, h = ip.bbox(f)
    k = 15 / max(w, h)
    out = []
    for o in objects:
        g = ET.Element(ip._q('g'), {'id': o.get('id')})
        i = ET.SubElement(g, ip._q('g'), {'transform': f'translate(7.5,7.5) scale({k:.5f}) translate({-(x + w / 2):.4f},{-(y + h / 2):.4f})'})
        i.append(copy.deepcopy(o))
        i[0].attrib.pop('id')
        ip._clamp(g, 1, *strokes)
        out.append(g)
    return out


def lift(obj, style, left=False, page=None):
    """Mark an object that lies on another one: it gets the sister's internal shadow.

    style  'soft' on a file page (in every folder, see AGENTS.md), 'blur' on everything else;
           see rule 8 in section 5 of the sister's icon-generation.md. Only where the sister's
           icon has one too, and not if the drawing already contains its own (a pale blue
           #99ccff copy of the object behind it, as in actions/network/link).
    left   for an object that sticks out on the right of the one below
    page   for 'soft': the left edge of the page; normally found by itself. Give it if the object
           lies on another page than the leftmost one
    """
    assert style in ('soft', 'blur')
    obj.set('data-inner', style + ('-left' if left else '') + f'@{"" if page is None else page}')
    return obj


def line(obj):
    """Mark an object made of thin lines or plain letters in an icon that also has solid ones:
    it gets no outer shadow, the others do. For icons of lines only, use Port.no_shadow()."""
    obj.set('data-line', '1')
    return obj


def _render(files, px):
    """Render many SVGs at once: [(svg, png)]"""
    def run(k):
        cmd = ''.join(f'file-open:{s}; export-width:{px}; export-height:{px}; export-filename:{p}; export-do; file-close\n' for s, p in files[k::3])
        subprocess.run(['inkscape', '--shell'], input=cmd + 'quit\n', text=True, capture_output=True)
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(run, range(3)))
    for s, p in files:
        for _ in range(3):                   # Inkscape fails now and then under load
            if os.path.exists(p):
                break
            subprocess.run(['inkscape', s, '-w', str(px), '-h', str(px), '-o', p], capture_output=True)


class Port:
    def __init__(self, scratch, agent, date=None):
        if not re.search(r'\(.+/.+\)', agent):
            raise ValueError('agent must be "<tool> (<model> / <model id>)"')
        self.dir, self.agent = pathlib.Path(scratch), agent
        self.date = date or datetime.date.today().isoformat()
        self.icons, self.badges, self.flat = [], {}, set()

    def icon(self, name, sister, top=(), drop=(), then=(), full=False, inner=None, left=False, glyph=None):
        """The sister's 16 px icon. top, then: ids that form a second and a third object in front.
        full: enlarge it to 15 px. inner, left: internal shadow of these objects, see lift().
        glyph: see compose(); a stroke-exception line in the sister's drawing is taken over by itself."""
        src = source(sister)
        ids = [e.get('id') for e in ip.load(src)[0].iter()]
        for i in [*top, *drop, *then]:
            assert i in ids, f'{src} has no {i}'
        if inner:                            # its own internal shadow gives way to the one drawn here
            drop = [*drop, *(f'{i}-shadow' for i in [*top, *then] if f'{i}-shadow' in ids)]
        if not glyph:                        # strokes over 1 px that the sister allows in this drawing stay
            m = re.search(r'luna: stroke-exception: (.*?) -->', (SISTER / f'icons-svg/{src}.svg').read_text(encoding='utf-8'))
            glyph = m and m[1]
        w = GLYPH if glyph else ip.STROKES_16
        objs = [whole(src, 'back', drop=[*drop, *top, *then], strokes=w)]
        objs += [whole(src, n, keep=k, drop=drop, strokes=w) for n, k in (('front', top), ('top', then)) if k]
        objs = grow(*objs, strokes=w) if full else objs
        if inner:
            objs = [objs[0]] + [lift(q, inner, left) for q in objs[1:]]
        self.compose(name, [sister], *objs, glyph=glyph)

    def compose(self, name, sisters, *objects, badge=None, glyph=None):
        """An icon from <g> parts, back to front; sisters: where they come from
        ('x.svg' if it is the master although a 16 px version exists).
        badge: corner of a small overlay mark, such as 'top-right'; it may be smaller than 15 px.
        glyph: reason why a very simple icon keeps strokes over 1 px, such as 'single arrow glyph';
        fit() its parts with strokes=GLYPH (guide 6.4)."""
        self.icons.append((name, sisters, objects))
        if glyph:
            self.badges[name] = f'<!-- luna: stroke-exception: {glyph} -->'
        if badge:
            self.badges[name] = f'<!-- luna: size-exception: overlay badge, {badge} -->'

    def no_shadow(self, *names):
        """Icons without the outer shadow: thin lines, letters, line arrows (AGENTS.md, "Shadows")."""
        self.flat.update(names)

    def _svg(self, objects, head=()):
        r = ET.Element(ip._q('svg'), dict(width='16', height='16', viewBox='0 0 16 16', version='1.1'))
        defs = ET.SubElement(r, ip._q('defs'))
        r.extend(copy.deepcopy(list(objects)))
        for p in list(r.iter()):
            for c in list(p):
                if c.tag == ip._q('defs') and c is not defs:
                    defs.extend(list(c))
                    p.remove(c)
        used = set(re.findall(r'#([^\s")\'&;]+)', ET.tostring(r, encoding='unicode')))
        for _ in range(3):
            for c in list(defs):
                if c.get('id') not in used:
                    defs.remove(c)
            used = set(re.findall(r'#([^\s")\'&;]+)', ET.tostring(r, encoding='unicode')))
        if not len(defs):
            r.remove(defs)
        ET.indent(r, ' ')
        s = ET.tostring(r, encoding='unicode')
        i = s.index('>') + 1
        return s[:i] + ''.join('\n' + h for h in head) + s[i:] + '\n'

    @staticmethod
    def _black(obj):
        """Copy of the object with everything drawn in black."""
        g = copy.deepcopy(obj)
        g.attrib.pop('data-inner', None)
        faint = {e.get('id') for e in g.iter() for s in e
                 if s.tag == ip._q('stop') and re.search(r'stop-opacity:\s*0?\.?[0-8]?\d*(;|$)', s.get('style') or '')
                 and float(re.search(r'stop-opacity:\s*([\d.]+)', s.get('style'))[1]) < .5}
        refs = {e.get('id'): re.sub('.*#', '', e.get(f'{{{ip.XLINK}}}href') or '') for e in g.iter()}

        def paint(e, stroke, fill):
            d = ip._style(e)
            f, s = d.get('fill') or e.get('fill') or fill, d.get('stroke') or e.get('stroke') or stroke
            keep = {k: d.get(k) or e.get(k) for k in ('stroke-width', 'stroke-linejoin', 'stroke-linecap', 'stroke-dasharray', 'fill-rule')
                    if d.get(k) or e.get(k)}
            for a in ('fill', 'stroke', 'style', 'filter', 'opacity', 'mask', *keep):
                e.attrib.pop(a, None)
            shape = e.tag.split('}')[-1] in ip.SHAPES + ('use',)
            if shape:
                keep = {'fill': 'none' if f == 'none' else '#000000', **({'stroke': '#000000'} if s and s != 'none' else {}), **keep}
                ink = s if f == 'none' else f
                ref = re.search(r'url\(["\']?#([^)"\']+)', ink or '')
                if ref and (ref[1] in faint or refs.get(ref[1]) in faint):
                    keep['opacity'] = '0.5'                       # fades out, such as speed lines
            if keep:
                ip._set_style(e, keep)
            for c in e:
                if c.tag != ip._q('defs'):
                    paint(c, s, f)
        paint(g, None, None)
        return g

    def _outlines(self, groups):
        """The silhouette of each group (made by _black) as the data of one path, strokes included."""
        tmp, out = pathlib.Path(ip._tmp), []
        for n, g in enumerate(groups):
            flat = ET.Element(ip._q('svg'), dict(width='16', height='16', viewBox='0 0 16 16'))

            def walk(e, tr, st):
                tr = f'{tr} {e.get("transform") or ""}'.strip()
                st = {**st, **{k: v for k, v in ip._style(e).items() if k not in ('display', 'opacity')}}
                point = re.fullmatch(r'\s*[Mm][\s\d.,-]*[Zz]?\s*', e.get('d') or '-')   # an empty path stops the union
                if e.tag.split('}')[-1] in ip.SHAPES and not point:
                    c = copy.deepcopy(e)
                    c.set('transform', tr)
                    ip._set_style(c, st)
                    flat.append(c)
                for c in e:
                    if c.tag.split('}')[-1] not in ('defs', 'clipPath', 'mask'):
                        walk(c, tr, st)
            walk(g, '', {})
            f = tmp / f'union{n}'
            f.with_suffix('.svg').write_text(ET.tostring(flat, encoding='unicode'))
            f.with_suffix('.out.svg').unlink(missing_ok=True)
            out.append(f)

        def run(f):
            for _ in range(3):                                    # Inkscape fails now and then under load
                subprocess.run(['inkscape', str(f) + '.svg', '--actions', 'select-all;object-stroke-to-path;select-all;selection-ungroup;'
                                'select-all;path-union', '--export-plain-svg', '-o', str(f) + '.out.svg'], capture_output=True)
                if os.path.exists(str(f) + '.out.svg'):
                    break
        with ThreadPoolExecutor(6) as ex:
            list(ex.map(run, out))
        res, pics = [], []
        for f in out:
            r = ET.parse(str(f) + '.out.svg').getroot()
            up, p = {c: q for q in r.iter() for c in q}, [e for e in r.iter() if e.tag == ip._q('path')]
            assert len(p) == 1, f'{f}: union gave {len(p)} paths'
            e, tr = p[0], []
            while e is not None:
                tr.insert(0, e.get('transform') or '')
                e = up.get(e)
            d = re.sub(r'\d+\.\d+', lambda m: f'{float(m[0]):.3f}'.rstrip('0').rstrip('.'), p[0].get('d'))
            res.append((d, ' '.join(x for x in tr if x)))
            f.with_suffix('.one.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 16 16"><path d="{d}" transform="{res[-1][1]}"/></svg>')
            pics += [(f'{f}.svg', f'{f}.a.png'), (f'{f}.one.svg', f'{f}.b.png')]
        _render(pics, 128)
        for f in out:                                             # the outline must cover what the object covers
            a, b = (np.asarray(Image.open(f'{f}.{k}.png').convert('RGBA'), float)[..., 3] / 255 for k in 'ab')
            if np.abs(a - b).sum() > .03 * a.sum():
                print(f'{f.name}: outline differs from the object by {np.abs(a - b).sum() / a.sum():.1%}')
        return res

    def _inner(self, id, style, shape, below):
        """Internal shadow: shape and below are (path data, transform); values from the sister."""
        style, page = style.split('@')
        dx = -.5 if style.endswith('left') else .5
        tr = lambda p, x=0, y=0: f'{f"translate({x},{y})" if x or y else ""} {p[1] or ""}'.strip()
        at = lambda s: f' transform="{s}"' if s else ''
        if style.startswith('soft'):
            # The IDE can't draw mix-blend-mode. Black in soft light squares each colour
            # channel of what lies below, so this is the page's own gradient, squared.
            g = group(f'{id}-inner', '', f'<linearGradient id="{id}-soft" gradientUnits="userSpaceOnUse" x1="12.249" y1="13.628" x2="2.708" y2="1.537">'
                      '<stop offset="0" stop-color="#5ca3ff"/><stop offset="1" stop-color="#ffffff"/></linearGradient>'
                      f'<clipPath id="{id}-on"><path d="{shape[0]}"{at(tr(shape, dx, .5))}/></clipPath>')
            move = float(page) - PAGE[0]
            g.append(ET.fromstring(f'<g xmlns="http://www.w3.org/2000/svg" clip-path="url(#{id}-on)"><path d="{SHEET}"{at(f"translate({move:g})" if move else "")} fill="url(#{id}-soft)"/></g>'))
            return g
        g = group(f'{id}-inner', f'<path d="{shape[0]}"{at(tr(shape, dx, .4))} style="opacity:0.5;filter:url(#{id}-lift)"/>',
                  f'<filter id="{id}-lift" x="-.2" y="-.2" width="1.4" height="1.4"><feGaussianBlur stdDeviation="0.25"/></filter>'
                  f'<clipPath id="{id}-on"><path d="{below[0]}"{at(below[1])}/></clipPath>')
        g.set('clip-path', f'url(#{id}-on)')
        return g

    def finish(self, width=6):
        tmp = pathlib.Path(ip._tmp)
        jobs, plan, inner = [], [], []
        for name, _, objs in self.icons:
            lines = [o.attrib.pop('data-line', None) for o in objs]
            black = [self._black(o) for o in objs]
            solid = [q for q, l in zip(black, lines) if not l]
            assert solid, f'{name} has only lines: use no_shadow()'
            b = solid[0]
            if len(objs) > 1:                                     # one outer shadow for the whole icon
                b = ET.Element(ip._q('g'))
                b.extend(copy.deepcopy(solid))
            for i, o in enumerate(objs):
                if o.get('data-inner'):
                    low = ET.Element(ip._q('g'))
                    low.extend(copy.deepcopy([q for q, l in zip(black[:i], lines) if not l] or black[:i]))
                    inner += [(o, black[i]), (None, low)]
            n, k = len(list(_shapes(b))), len(plan)
            plan.append((objs[0], b, n))
            for i in [None, *range(n)]:                           # all shapes, then each one alone
                c = copy.deepcopy(b)
                if i is not None:
                    up = {x: p for p in c.iter() for x in p}
                    for j, x in enumerate(list(_shapes(c))):
                        if j != i:
                            up[x].remove(x)
                f = tmp / f'sil{k}-{"all" if i is None else i}'
                f.with_suffix('.svg').write_text(self._svg([c]))
                jobs.append((f.with_suffix('.svg'), str(f) + '.png'))
        _render(jobs, 128)
        lines = self._outlines([g for _, g in inner])
        under = {}
        for i, ((o, _), shape, below) in enumerate(zip(inner[::2], lines[::2], lines[1::2])):
            a, b = (np.asarray(Image.open(tmp / f'union{2 * i + j}.b.png').convert('RGBA'), float)[..., 3] / 255 for j in (0, 1))
            right, left = ((np.roll(a, (3, x), (0, 1)) * (1 - a) * b).sum() for x in (4, -4))    # what shows on each side
            seen, other = (left, right) if o.get('data-inner').split('@')[0].endswith('left') else (right, left)
            if seen < .5 * other:
                print(f'HIDDEN SHADOW: {self.icons[[o in q[2] for q in self.icons].index(True)][0]}, {o.get("id")}: '
                      f'most of it falls beside the object below; use left={seen == right}')
            if o.get('data-inner').startswith('soft') and o.get('data-inner').endswith('@'):
                rows = b[(b > .5).sum(1) > 40]                        # where the page starts, 8 pixels per px
                edge = float(np.median([(r > .5).argmax() + 1 - r[(r > .5).argmax()] for r in rows])) / 8
                if len(rows) < 110:
                    print(f'SMALL PAGE: {self.icons[[o in q[2] for q in self.icons].index(True)][0]}, {o.get("id")}: '
                          "the page-coloured shadow is drawn for a page of 12 x 15 px; look whether it stays on this one")
                o.set('data-inner', o.get('data-inner') + f'{round(edge * 2) / 2 if abs(edge * 2 - round(edge * 2)) < .15 else round(edge, 2):g}')
            under[o] = self._inner(o.get('id'), o.attrib.pop('data-inner'), shape, below)
        shadows = {}
        for k, (o, b, n) in enumerate(plan):
            alpha = lambda i: np.asarray(Image.open(tmp / f'sil{k}-{i}.png').convert('RGBA'), float)[..., 3] / 255
            full, one = alpha('all'), [alpha(i) for i in range(n)]
            keep, have = [], np.zeros_like(full)
            for i in sorted(range(n), key=lambda i: -one[i].sum()):   # the fewest shapes that give the silhouette
                if np.clip(one[i] - have, 0, 1).sum() > .003 * full.sum():
                    keep.append(i)
                    have = 1 - (1 - have) * (1 - one[i])
            up = {x: p for p in b.iter() for x in p}
            for j, x in enumerate(list(_shapes(b))):
                if j not in keep:
                    up[x].remove(x)
            for p in list(b.iter()):
                for c in list(p):
                    if c.tag == ip._q('defs') or (c.tag == ip._q('g') and not list(_shapes(c))):
                        p.remove(c)
            for e in b.iter():
                e.attrib.pop('id', None)
            ys, xs = np.nonzero(full > .15)
            w, h = (np.ptp(xs) + 1) / 8, (np.ptp(ys) + 1) / 8
            sd = BLUR * (w + h)
            mx, my, id = 2.4 * sd / w, 2.4 * sd / h, o.get('id')
            g = group(f'{id}-shadow', '', f'<filter id="{id}-blur" x="{-mx:.4f}" y="{-my:.4f}" width="{1 + 2 * mx:.4f}" '
                      f'height="{1 + 2 * my:.4f}"><feGaussianBlur stdDeviation="{sd:.4f}"/></filter>')
            g.set('transform', f'translate({OFFSET},{OFFSET})')
            g.set('style', f'opacity:{OPACITY};filter:url(#{id}-blur)')
            g.extend(list(b) if b.tag == ip._q('g') and not b.attrib else [b])
            shadows[k] = (g, sd)

        files, self.blur = [], {}
        for k, (name, sisters, objs) in enumerate(self.icons):
            srcs = [s[:-4] if s.endswith('.svg') else source(s) for s in sisters]
            marks = [m for s in srcs for m in re.findall(r'<!-- AI: .*?-->', (SISTER / f'icons-svg/{s}.svg').read_text(encoding='utf-8'))]
            head = [self.badges[name]] if name in self.badges else []
            head += [f'<!-- Source: KDE-plasma-luna icons-svg/{s}.svg -->' for s in srcs] + list(dict.fromkeys(marks))
            head.append(f'<!-- AI: modified by {self.agent} on {self.date}; see instructions/ai-icon-log.md -->')
            layers = [] if name in self.flat else [shadows[k][0]]
            for o in objs:
                layers += [under[o], o] if o in under else [o]
            self.blur[name] = round(shadows[k][1], 3)
            for sub, text in (('flat/' + name + '.16', self._svg(objs, head)), ('new/' + name, self._svg(layers, head))):
                f = self.dir / (sub + '.svg')
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(text, encoding='utf-8')
                files.append(f)
        with ThreadPoolExecutor(2) as ex:                         # independent of each other
            for job in (ex.submit(self._check), ex.submit(self._sheet, width)):
                job.result()

    def _check(self):
        def run(name):
            for _ in range(3):
                t = subprocess.run([sys.executable, '-B', str(SISTER / 'instructions/check-icon.py'), '--ai', str(self.dir / f'flat/{name}.16.svg')],
                                   capture_output=True, text=True).stdout
                if 'could not measure' not in t:
                    break
            return name, [l.strip() for l in t.splitlines() if re.match(r'\s+(ERROR|warn)', l)], '0 error(s)' in t
        with ThreadPoolExecutor(min(6, os.cpu_count() or 1)) as ex:
            res = list(ex.map(run, [i[0] for i in self.icons]))
        for name, lines, ok in res:
            for l in lines:
                if 'ERROR' in l or 'could not' in l or 'stroke' in l:
                    print(f'{name}: {l[:230]}')
        print(f'{sum(ok for *_, ok in res)} of {len(res)} icons without errors')

    def _sheet(self, width):
        tmp, names = pathlib.Path(ip._tmp), [i[0] for i in self.icons]
        for px in (16, 64):
            for i in range(len(names)):
                (tmp / f'sheet{i}-{px}.png').unlink(missing_ok=True)
            _render([(self.dir / f'new/{n}.svg', str(tmp / f'sheet{i}-{px}.png')) for i, n in enumerate(names)], px)
        im = Image.new('RGB', (width * 176, -(-len(names) // width) * 86), '#ece9d8')
        d = ImageDraw.Draw(im)
        for i, n in enumerate(names):
            x, y = i % width * 176, i // width * 86
            a, b = (Image.open(tmp / f'sheet{i}-{px}.png').convert('RGBA') for px in (16, 64))
            for q, at in ((a, 4), (a.resize((64, 64), Image.NEAREST), 28), (b, 100)):
                im.paste(q, (x + at, y + 3), q)
            d.text((x + 4, y + 70), n[-28:], fill='black')
        im.save(self.dir / 'sheet.png')
        print(f'sheet: {self.dir / "sheet.png"}')
