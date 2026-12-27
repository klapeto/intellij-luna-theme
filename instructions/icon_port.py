"""Bring icons from KDE-plasma-luna into this theme: 16 px, one built-in shadow per object.

Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

A library for throwaway scripts in a scratch directory (see instructions/batch-icons.md):

    import sys; sys.dont_write_bytecode = True
    sys.path.insert(0, '<repo>/instructions')
    from icon_port import *
    out = Port('<scratch>', agent='<tool> (<model> / <model id>)')

    out.icon('mime/json', 'mime/json')                       # the sister's .16.svg as it is
    out.icon('mime/html', 'mime/html', top=['g1529'], drop=['path42'])
                                                             # g1529 is an object of its own; path42 is left out
    out.compose('mime/x', ['mime/y'], fit('mime/file', PAGE, 'page'), fit('mime/y', (4, 6, 8, 8), 'ball', keep=['g3']))
                                                             # drawn here from parts, back to front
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
PAGE = (1.5, 0, 12, 15)                      # where a file page sits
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


def whole(name, id, keep=(), drop=()):
    """A 16 px sister icon, or some elements of it, exactly where they are."""
    r, vb = ip.load(pick(name, keep, drop))
    assert vb[2] == vb[3] == 16, f'{name} is not a 16 px drawing'
    ip._count[0] += 1
    r = ip._prefix(r, f'{id}{ip._count[0]}-')
    g = ET.Element(ip._q('g'), {'id': id})
    g.extend(list(r))
    ip._clamp(g, 1, *ip.STROKES_16)
    return g


def grow(*objects):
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
        ip._clamp(g, 1, *ip.STROKES_16)
        out.append(g)
    return out


def _render(files, px):
    """Render many SVGs at once: [(svg, png)]"""
    def run(k):
        cmd = ''.join(f'file-open:{s}; export-width:{px}; export-height:{px}; export-filename:{p}; export-do; file-close\n' for s, p in files[k::3])
        subprocess.run(['inkscape', '--shell'], input=cmd + 'quit\n', text=True, capture_output=True)
    with ThreadPoolExecutor(3) as ex:
        list(ex.map(run, range(3)))
    for s, p in files:
        if not os.path.exists(p):            # Inkscape fails now and then under load
            subprocess.run(['inkscape', s, '-w', str(px), '-h', str(px), '-o', p], capture_output=True)


class Port:
    def __init__(self, scratch, agent, date=None):
        if not re.search(r'\(.+/.+\)', agent):
            raise ValueError('agent must be "<tool> (<model> / <model id>)"')
        self.dir, self.agent = pathlib.Path(scratch), agent
        self.date = date or datetime.date.today().isoformat()
        self.icons, self.badges = [], {}

    def icon(self, name, sister, top=(), drop=(), then=(), full=False):
        """The sister's 16 px icon. top, then: ids that form a second and a third object in front.
        full: enlarge it to 15 px."""
        src = source(sister)
        ids = [e.get('id') for e in ip.load(src)[0].iter()]
        for i in [*top, *drop, *then]:
            assert i in ids, f'{src} has no {i}'
        objs = [whole(src, 'back', drop=[*drop, *top, *then])]
        objs += [whole(src, n, keep=k, drop=drop) for n, k in (('front', top), ('top', then)) if k]
        self.compose(name, [sister], *(grow(*objs) if full else objs))

    def compose(self, name, sisters, *objects, badge=None):
        """An icon from <g> parts, back to front; sisters: where they come from.
        badge: corner of a small overlay mark, such as 'top-right'; it may be smaller than 15 px."""
        self.icons.append((name, sisters, objects))
        if badge:
            self.badges[name] = f'<!-- luna: size-exception: overlay badge, {badge} -->'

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

    def finish(self, width=6):
        tmp = pathlib.Path(ip._tmp)
        jobs, plan = [], []
        for name, _, objs in self.icons:
            for o in objs:
                b = self._black(o)
                n = len(list(_shapes(b)))
                k = len(plan)
                plan.append((o, b, n))
                for i in [None, *range(n)]:                       # all shapes, then each one alone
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
            g.append(b)
            shadows[k] = (g, sd)

        k, files, self.blur = 0, [], {}
        for name, sisters, objs in self.icons:
            srcs = [source(s) for s in sisters]
            marks = [m for s in srcs for m in re.findall(r'<!-- AI: .*?-->', (SISTER / f'icons-svg/{s}.svg').read_text(encoding='utf-8'))]
            head = [self.badges[name]] if name in self.badges else []
            head += [f'<!-- Source: KDE-plasma-luna icons-svg/{s}.svg -->' for s in srcs] + list(dict.fromkeys(marks))
            head.append(f'<!-- AI: modified by {self.agent} on {self.date}; see instructions/ai-icon-log.md -->')
            layers = []
            for o in objs:
                layers += [shadows[k][0], o]
                self.blur.setdefault(name, []).append(round(shadows[k][1], 3))
                k += 1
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
