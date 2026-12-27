#!/usr/bin/env python3
"""Make the icons of this theme anew, in batches: the ones it had and the missing ones.

Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

Usage (from the repository root; BATCH is an ID such as R01, N02, D03 or A01):
    icon-batches.py build [--force]          write instructions/missing-icons.md from the installed IDEs
    icon-batches.py show  BATCH              lines of the batch that are still open
    icon-batches.py refs  BATCH -o SHEET.png picture of the IDE's own icons (reference only), each followed by
                                             the theme's image (the old one from git until there is a new one)
                                             and the sister's version where there is one
    icon-batches.py parts WORD... -o SHEET.png  picture of this theme's icons whose path contains a word
    icon-batches.py map   BATCH [--to NAME=IMAGE ...] [--skip NAME ...] [-n]
                                             add the mappings. R, N and A lines go to the image they name; D lines,
                                             [check] and [choose] lines only with --to. NAME is the first path
                                             (or, on an A line, any path) of the line and stands for the whole
                                             line; IMAGE is a path under images/ without .svg.
                                             Never changes an existing mapping. -n = dry run
    icon-batches.py done  BATCH              tick the lines whose paths are all mapped to images with a
                                             "Source: KDE-plasma-luna" line

IDEs are read from the JetBrains Toolbox folder, or from $JETBRAINS_APPS.
Needs: inkscape and Pillow for refs and parts. See instructions/batch-icons.md.
"""
import argparse, collections, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
RES = ROOT / 'src/main/resources'
THEME = RES / 'theme/luna.theme.json'
LIST = ROOT / 'instructions/missing-icons.md'
SISTER = ROOT.parent / 'KDE-plasma-luna/icons-svg'
OLD = '51e9832'        # last commit with the old icons and their mappings
MATCHES = ROOT / 'instructions/sister-matches.json'  # {image here: same picture in the sister}, confirmed by eye
APPS = pathlib.Path(os.environ.get('JETBRAINS_APPS', pathlib.Path.home() / '.local/share/JetBrains/Toolbox/apps'))
MAX_SIZE = 24          # px; larger pictures are illustrations
R_SIZE, N_SIZE, D_SIZE, A_SIZE = 40, 35, 45, 60  # most lines per batch

# Not listed: (title, pattern on the path)
LEFT_OUT = [
    ('Window buttons, check boxes, shadows and other parts of the look and feel',
     r'^/(themes/|linux/theme/|windows/|expui/windows/|mac/|ide/(shadow|roundShadow)/|com/intellij/ide/ui/laf/)'),
    ('Promotion, "what\'s new", surveys and onboarding',
     r'^/(DULPromo|trial|com/intellij/platform/whatsNew|expui/(survey|meetNewUi)|ai-onboarding)/|/promo/|Promo\.svg$|/bundledSkills/'),
    ('Logos of IDEs and editors',
     r'^/(artwork|ideIcons|visualStudio|vscode|windsurf|cursor)/|/icons/products/|^/(idea|gateway|rider/rider)[-_]\w+\.svg$'),
    ('Logos of databases, browsers, CI services, issue trackers and AI providers',
     r'^/(providers|xml/browsers|icons/ci)/|resharper/Browsers/|^/icons/(claude|codex\w*|copilot|cursor|gemini|mistral|openai|asana|assembla|bugzilla|fogbugz|forgejo|gitlab|jira|mantis|pivotal|redmine|sprintly|trac|trello|youtrack|lighthouse)\.svg$'),
    ('Godot engine node types', r'/godot_editor/'),
    ('Icon set for the branding of GitHub Actions', r'^/icons/action/'),
    ('Internal tools of the IDE developers', r'^/com/intellij/internal/'),
]
# Batches of drawings in order of priority: (title, pattern on path or "jar:" + plugin folder)
TOPICS = [
    ('Editor, actions and general controls', r'^/(expui/)?(actions|general|icons/tools|inline|codeInsight|codeStyle|duplicates|toolbar|toolbarDecorator|graph|image|table|cursor)/|^/expui/[^/]+\.svg$'),
    ('Tool windows, notifications and status', r'^/(expui/)?(toolwindows?|ide|status|process|welcome|plugins|scope|ultimate|build)/'),
    ('Gutter, hierarchy and code symbols', r'^/(expui/)?(gutter|nodes|hierarchy|objectBrowser|modifiers|modules|webreferences|json|javaee|xml)/'),
    ('Run, debug, test and profile', r'^/(expui/)?(run|runConfigurations|breakpoints|debugger|profiler)/|jar:(cidr-debugger|javascript-debugger|debugger-streams|remoteRun)'),
    ('Version control, diff and review', r'^/(expui/)?(vcs|diff)/|/icons/(new|review)/|jar:(vcs-|platform-vcs|azureDevops)|vcs\.(dvcs|log)|collaborationTools'),
    ('File types and languages', r'^/(expui/)?(fileTypes|language)/|/icons/(expui/)?fileTypes/'),
    ('Code With Me', r'^/(expui/)?codeWithMe/|jar:cwm'),
    ('Databases', r'jar:(DatabaseTools|grid-plugin|rider-plugins-sqlproj)'),
    ('Terminal, web, markup and built-in tools', r'jar:(terminal|markdown|grazie|webDeployment|builtInBrowser|emojipicker|charts|swagger|restClient|xpath|xml|css|less|sass|postcss|tailwind|handlebars|jade|editorconfig|ini|properties|mermaid|qodana|platform-problemView|tasks|platform-|uml|protoeditor|serial-monitor|dts|velocity|freemarker|completionMlRanking|featuresTrainer|station|remdev|gateway|openRewrite)'),
    ('AI Assistant and Air', r'jar:(air-plugin|fullLine|rider-plugins-appender)|resharper/(expui/)?AIChat/'),
    ('Rider', r'^/(expui/)?rider/|^/expui/resharper/|jar:rider-(?!unity|godot|cpp|theme)'),
    ('ReSharper: symbols, projects and files', r'resharper/(expui/)?(Psi|ProjectModel|LiveTemplates|AssemblyExplorer|ExternalSources|Databases|DatabaseProjects|FSharp|Cpp|YamlFileType|Unreal|Unity|ColorIcon|FileLayout|Templates|CppClassLayout)'),
    ('ReSharper: common, inspections and services', r'resharper/(expui/)?(Common/|Features|Services|SolutionAnalysis|UnitTesting|Unit|Vs?Test|CodeInsights|Diagramming|ErrorStripe|StructuralSearch|CallHierarchy|TodoItems|RegExp|Debugger|TreeProgress|Bulb|Altering|Refactorings|QuickFixes|Intentions|RunMarkers|Dfa|Daemon|JavaScript|Grammar|ReSpeller|LocalHistory|SystemModule)'),
    ('Docker, Kubernetes and cloud', r'jar:(clouds|aspire)'),
    ('C, C++ and embedded', r'jar:(clion|cidr|cmake|makefile|rider-cpp|qt|qml|UnrealLink)'),
    ('JavaScript, TypeScript and Node.js', r'jar:(javascript|nodeJS|vuejs|angular|karma|nextjs|vitejs|figma)'),
    ('Python and notebooks', r'jar:(python|notebooks|jupyter|kotlin-jupyter)'),
    ('Go, Rust, Kotlin, Groovy and other languages', r'jar:(go-|intellij-rust|Kotlin|Groovy|gherkin)'),
    ('Java and build tools', r'jar:(java|maven|gradle|lombok|aopCommon|JavaEE|micronaut|quarkus|ktor|microservices|reactivestreams)'),
    ('Spring', r'jar:spring'),
    ('JPA', r'jar:JPA'),
    ('Unity, Godot and game development', r'jar:rider-(unity|godot)|jar:rider-plugins-godot'),
    ('dotMemory, dotTrace and dotCover', r'resharper/(expui/)?(RiderDotMemory|DotTrace|DotMemory|DotProfiler|DpaCore|DotCover)'),
    ('ReSharper: options, Visual Studio and product UI', r'/resharper/|jar:rider-theme'),
    ('Other platform icons', r'.'),
]


def die(msg):
    sys.exit(msg)


def theme():
    return json.loads(THEME.read_text(encoding='utf-8'))['icons']


def git(*args):
    r = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True)
    if r.returncode:
        die(f'git {" ".join(args)}: {r.stderr.decode().strip()}')
    return r.stdout


def old_theme():
    """The mappings of the old icons, without those of theme/ (not icons, still here)."""
    d = json.loads(git('show', f'{OLD}:{THEME.relative_to(ROOT).as_posix()}'))['icons']
    return {k: v for k, v in d.items() if not v.startswith('/images/theme/') and k == k.strip()}


def old_images():
    d = (RES / 'images').relative_to(ROOT).as_posix() + '/'
    names = git('ls-tree', '-r', '--name-only', OLD, d).decode().splitlines()
    return [n[len(d):-4] for n in names if n.endswith('.svg') and not n.startswith(d + 'theme/')]


def image(name):
    return RES / f'images/{name}.svg'


def replaced(name):
    """Is this image here, brought from the sister?"""
    return image(name).is_file() and '<!-- Source: KDE-plasma-luna ' in image(name).read_text(encoding='utf-8')


def sister_svg(name):
    """The sister's 16 px version if it has one, else its master."""
    f = SISTER / f'{name}.16.svg'
    return f if f.is_file() else SISTER / f'{name}.svg'


def jars():
    if not APPS.is_dir():
        die(f'no IDEs in {APPS}; set JETBRAINS_APPS')
    # newest build first, so that its version of an icon is the reference
    apps = []
    for info in APPS.glob('*/product-info.json'):
        d = json.loads(info.read_text(encoding='utf-8'))
        apps.append(([int(x) for x in re.findall(r'\d+', d['buildNumber'])], d['name'], d['version'], info.parent))
    for build, name, version, path in sorted(apps, reverse=True):
        for jar in sorted(path.rglob('*.jar')):
            try:
                yield f'{name} {version}', jar.relative_to(path).as_posix(), zipfile.ZipFile(jar)
            except zipfile.BadZipFile:
                pass


def norm(path):
    """Comparable name: no folder, extension, size suffix, case or separators."""
    n = re.sub(r'(@20x20)?\.svg$', '', path.rsplit('/', 1)[-1])
    return re.sub(r'[^a-z0-9]', '', re.sub(r'_?(\d+x\d+|1[2346]|20)$', '', n).lower())


def scan():
    """({path: {jar, size, hash}}, {(path, path) pairs of the IDE's mapping files}, [IDE names], {blank icons})"""
    icons, pairs, ides, blank = {}, set(), [], set()

    def walk(node, pre):
        for k, v in node.items():
            if isinstance(v, dict):
                walk(v, f'{pre}/{k}')
            else:
                for old in [v] if isinstance(v, str) else v:
                    pairs.add((f'{pre}/{k}', '/' + old.lstrip('/')))

    for ide, jar, z in jars():
        if ide not in ides:
            ides.append(ide)
        for n in z.namelist():
            if n.endswith('.json') and re.search(r'Icons?Mappings?\.json$', n):
                walk(json.loads(z.read(n)), '')
            if not n.endswith('.svg') or n.endswith(('_dark.svg', '_stroke.svg')) or '@' in n.replace('@20x20.svg', ''):
                continue
            if '/' + n in icons:
                continue
            t = z.read(n).decode('utf-8', 'replace')
            head = (re.search(r'<svg\b[^>]*>', t, re.S) or [''])[0]
            size = [re.search(rf'\s{a}="([\d.]+)(?:px)?"', head) for a in ('width', 'height')]
            box = re.search(r'viewBox="([^"]+)"', head)
            wh = [float(m[1]) for m in size] if all(size) else \
                 [float(x) for x in re.split('[ ,]+', box[1].strip())[2:]] if box else [0, 0]
            if not re.search(r'<(path|rect|circle|ellipse|line|poly\w+|use|image|text)\b', t):
                blank.add('/' + n)
                continue
            body = re.sub(r'<!--.*?-->|\s+', '', t, flags=re.S)
            icons['/' + n] = dict(jar=jar, size=wh, hash=hashlib.md5(body.encode()).hexdigest())
    return icons, pairs, ides, blank - set(icons)


def sheet(items, out, width=6):
    """items: [(label, svg path)]; each at 64 and 16 px (enlarged)"""
    from PIL import Image, ImageDraw
    with tempfile.TemporaryDirectory() as tmp:
        cmds = []
        for i, (_, svg) in enumerate(items):
            for px in (64, 16):
                cmds.append(f'file-open:{svg}; export-width:{px}; export-height:{px}; export-filename:{tmp}/{i}-{px}.png; export-do; file-close')
        subprocess.run(['inkscape', '--shell'], input='\n'.join(cmds) + '\nquit\n', text=True, capture_output=True)
        im = Image.new('RGB', (width * 230, (len(items) + width - 1) // width * 100), '#ece9d8')
        d = ImageDraw.Draw(im)
        for i, (label, _) in enumerate(items):
            x, y = i % width * 230, i // width * 100
            for j, px in enumerate((64, 16)):
                f = pathlib.Path(tmp, f'{i}-{px}.png')
                if f.exists():
                    q = Image.open(f).convert('RGBA').resize((64, 64), Image.NEAREST)
                    im.paste(q, (x + 20 + j * 90, y + 2), q)
                else:
                    d.text((x + 20 + j * 90, y + 20), str(items[i][1]) if items[i][1] == 'not installed' else 'failed', fill='red')
            for j, part in enumerate(label.rsplit('/', 1) if '/' in label else ['', label]):
                d.text((x + 4, y + 69 + j * 12), part[-36:], fill='black')
        im.save(out)
    print(f'{len(items)} icons -> {out}')


# ---------------------------------------------------------------- build

def build(a):
    if LIST.exists() and not a.force:
        die(f'{LIST.name} exists. Building again renumbers the batches; use --force')
    icons, pairs, ides, blank = scan()
    now, old = theme(), old_theme()
    mapped = {**old, **now}
    parent = {p: p for p in set(icons) | set(mapped)}

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def join(x, y):
        if x in parent and y in parent:
            parent[find(x)] = find(y)

    for x, y in pairs:
        join(x, y)
    same = {}
    for p, e in icons.items():
        join(p, p.replace('@20x20', ''))
        join(p, p.replace('/expui/', '/', 1))
        join(p, p.replace('/newui/', '/', 1))
        join(p, same.setdefault(e['hash'], p))
    groups = collections.defaultdict(list)
    for p in sorted(parent, key=lambda p: ('@' in p, len(p), p)):
        groups[find(p)].append(p)

    by_name = collections.defaultdict(collections.Counter)
    for k, v in mapped.items():
        by_name[norm(k)][v[8:-4]] += 1
    for v in set(mapped.values()):
        by_name[norm(v)][v[8:-4]] += 1
    sister = collections.defaultdict(set)
    for f in SISTER.rglob('*.svg'):
        n = re.sub(r'\.\d\d$', '', f.stem)
        sister[norm(n)].add(f'{f.relative_to(SISTER).parent.as_posix()}/{n}')

    left, sure, check, draw = collections.Counter(), [], [], collections.defaultdict(list)
    big, twins = 0, collections.defaultdict(list)
    for g in groups.values():
        new = [p for p in g if p in icons and p not in mapped]
        if not new:
            continue
        targets = collections.Counter(mapped[p][8:-4] for p in g if p in mapped)
        if targets:
            only = next(iter(targets))
            if len(targets) == 1 and not replaced(only):
                twins[only] += new                       # done together with the image
            else:
                sure.append((targets.most_common(), new))
            continue
        if min(max(icons[p]['size']) for p in new) > MAX_SIZE:
            big += len(new)
            continue
        out = next((t for t, r in LEFT_OUT if any(re.search(r, p) for p in new)), None)
        if out:
            left[out] += len(new)
            continue
        names = {norm(p) for p in new}
        hits = sum((by_name[n] for n in sorted(names) if n in by_name), collections.Counter())
        if hits:
            check.append((hits.most_common(), new))
            continue
        plug = [p for p in new] + ['jar:' + icons[p]['jar'].split('/')[1] if icons[p]['jar'].startswith('plugins/') else icons[p]['jar'] for p in new]
        topic = next(i for i, (_, r) in enumerate(TOPICS) if any(re.search(r, p) for p in plug))
        draw[topic].append((new, sorted(set().union(*(sister[n] for n in names if n in sister)))))

    # icons of one topic with the same name share a line
    for t, rows in draw.items():
        one = {}
        for new, sis in rows:
            k = norm(new[0])
            if k in one:
                one[k][2].append(new)
            else:
                one[k] = [new, sis, []]
        draw[t] = sorted(one.values(), key=lambda r: r[0][0].replace('/expui/', '/').lower())

    def chunks(rows, size):
        n = -(-len(rows) // size)
        return [rows[len(rows) * i // n:len(rows) * (i + 1) // n] for i in range(n)]

    q = lambda ps: ', '.join(f'`{p}`' for p in ps)
    table, body, dl, dn = [], [], 0, 0

    # images to replace: R from the sister, N to be designed in the sister first
    users = collections.defaultdict(list)
    for k, v in sorted(mapped.items(), key=lambda x: (x[0] not in icons, len(x[0]), x[0])):
        if not v.startswith('/images/theme/'):
            users[v[8:-4]].append(k)
    match = json.loads(MATCHES.read_text(encoding='utf-8'))
    images = sorted(set(old_images()) | set(users))
    unused = [n for n in images if n not in users]
    open_ = {n: [p for p in users[n] if p not in now] for n in users}
    todo = [n for n in images if open_.get(n)]
    ready = len(users) - len(todo)
    owner, count = {}, {}
    for n in sorted(todo, key=lambda n: -len(users[n])):
        if n in match:
            owner.setdefault(match[n], n)                # the most used one keeps its name
    for kind, size, title in (('R', R_SIZE, 'Bring from the sister'), ('N', N_SIZE, 'Design in the sister')):
        folders = collections.defaultdict(list)
        for n in todo:
            if (n in match) == (kind == 'R'):
                folders[n.rsplit('/', 1)[0]].append(n)
        seen = lambda n: sum(p in icons for p in open_[n] + twins[n])
        order = sorted(folders, key=lambda d: -sum(map(seen, folders[d])))
        rows = sorted((n for d in order for n in folders[d]), key=lambda n: not seen(n))  # not in these IDEs: last
        paths = 0
        for no, part in enumerate(chunks(rows, size) if rows else [], 1):
            lines, names = [], 0
            for n in part:
                l = f'- [ ] `{n}` <- {q(open_[n])}'
                if twins[n]:
                    l += f'; new: {q(twins[n])}'
                if not seen(n):
                    l += ' **[other IDE]**'
                if n in match:
                    s, _, corner = match[n].partition(' ')
                    l += f'; sister: {s}' + (' **[corner]**' if corner else '')
                    l += '' if sister_svg(s).name.endswith('.16.svg') else ' **[no 16]**'
                    if owner[match[n]] != n:
                        l += f' **[merge]** into {owner[match[n]]}'
                lines.append(l)
                names += len(open_[n]) + len(twins[n])
            t = f'{title}: ' + ', '.join(dict.fromkeys(n.rsplit('/', 1)[0].replace('actions/', '') for n in part))
            table.append(f'| {kind}{no:02} | {t} | {len(part)} | {names} |')
            body.append(f'## {kind}{no:02}: {t}\n\n' + '\n'.join(lines) + '\n')
            paths += names
        count[kind] = (len(rows), paths)
    no = 0
    for i, (title, _) in enumerate(TOPICS):
        parts = chunks(draw[i], D_SIZE) if draw[i] else []
        for j, rows in enumerate(parts):
            no += 1
            t = title + (f' ({j + 1} of {len(parts)})' if len(parts) > 1 else '')
            lines, names = [], 0
            for new, sis, more in rows:
                s = icons[new[0]]['size']
                px = '' if s == [16, 16] or not s[0] else f' ({s[0]:g}×{s[1]:g})'
                l = f'- [ ] `{new[0]}`{px}'
                if new[1:]:
                    l += f'; also: {q(new[1:])}'
                if more:
                    l += f'; same name: {q(p for m in more for p in m)}'
                if sis:
                    l += f'; sister: {", ".join(sis)}'
                lines.append(l)
                names += len(new) + sum(map(len, more))
            table.append(f'| D{no:02} | {t} | {len(rows)} | {names} |')
            body.append(f'## D{no:02}: {t}\n\n' + '\n'.join(lines) + '\n')
            dl += len(rows)
            dn += names
    an = cn = no = 0
    for rows, tag, title in ((sure, 'choose', 'Known twins'), (check, 'check', 'Same name, to be checked')):
        rows.sort(key=lambda r: (r[0][0][0], r[1][0]))
        parts = chunks(rows, A_SIZE) if rows else []
        for j, part in enumerate(parts):
            no += 1
            t = f'{title} ({j + 1} of {len(parts)})'
            lines, names = [], 0
            for tg, new in part:
                l = f'- [ ] `{tg[0][0]}` <- {q(new)}'
                if tag == 'check' or len(tg) > 1:
                    l += f' **[{tag}]**' + (f' or: {", ".join(x for x, _ in tg[1:6])}' if len(tg) > 1 else '')
                lines.append(l)
                names += len(new)
            table.append(f'| A{no:02} | {t} | 0 | {names} |')
            body.append(f'## A{no:02}: {t}\n\n' + '\n'.join(lines) + '\n')
            if tag == 'check':
                cn += names
            else:
                an += names
    left['Pictures larger than 24 px (illustrations and large logos)'] = big
    left['Blank icons'] = len(blank - set(mapped))
    import datetime
    LIST.write_text(f'''# Icon work list

> Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

Work list for the clean slate: the old icons were removed, and every icon now comes
from KDE-plasma-luna, first those the theme had, then the missing ones. Made by
`python3 instructions/icon-batches.py build` on {datetime.date.today()}, which compares
the icons inside the installed IDEs with the old and the current `luna.theme.json`. It does not update itself.

IDEs compared: {', '.join(ides)}.

| Batches | Icons | Designs to make in the sister | IDE paths |
|---|---|---|---|
| **R**: the theme had it, the sister has the picture | {count['R'][0]} | 0 | {count['R'][1]} |
| **N**: the theme had it, the sister doesn't have it yet | {count['N'][0]} | {count['N'][0]} | {count['N'][1]} |
| **D**: new picture for missing IDE icons | {dl} | {dl} | {dn} |
| **A**: only mappings, to be checked | 0 | 0 | {an + cn} |

Already done: {ready}. The number of D designs is an upper limit: many lines can
share a picture with another line or with an existing icon.

## How to use it

- Ask for a batch by its ID, for example "do D03". Follow [batch-icons.md](batch-icons.md).
- Do the **R** batches first, then **N**, then **D** and **A**. In R and N the most used
  folders come first; in D first what every IDE shows, then single languages and
  products. Skip those of IDEs you don't use.
- An **R** or **N** line is an icon the theme had: `image` <- the IDE paths that used it.
  Save the new image under that name. `refs` shows the old one, from commit {OLD}.
  - **new**: IDE paths that aren't mapped yet and are twins of these.
  - **sister**: the same picture in KDE-plasma-luna, confirmed by eye.
  - **[corner]**: a small mark in a corner here, but a full icon there. Keep the corner
    and the size of the old mark.
  - **[no 16]**: the sister has only the master. Draw the 16 px version here.
  - **[other IDE]**: none of the installed IDEs has these paths. They come last.
  - **[merge]**: another image has the same picture. Map to that one, with `--to`.
- A **D** line is one picture to make: the IDE path, its size if it isn't
  16×16, then more paths for the same picture.
  - **also**: the IDE's own twins (New UI, `@20x20`, identical files).
  - **same name**: other icons with that name in the same topic. Check that
    they mean the same; leave them out if not.
  - **sister**: KDE-plasma-luna has an SVG with that name. Look at it first.
- An **A** line needs no drawing: `existing image` <- IDE paths to map to it. The image
  must be made before.
  - **[choose]**: the twins are mapped to different images today.
  - **[check]**: only the name matches. Look at both pictures first.

## Unused images

No IDE path used these {len(unused)} old images, so no batch makes them again:

{chr(10).join(f'- {n}' for n in unused)}

## Left out

| What | IDE paths |
|---|---|
{chr(10).join(f'| {t} | {n} |' for t, n in left.items())}

Dark versions (`_dark.svg`) are not counted. {len(set(mapped) - set(icons))} paths in the theme are in none of these
IDEs, for example those of Android Studio or older versions; they do no harm.

## Batches

| Batch | Contents | Icons | IDE paths |
|---|---|---|---|
{chr(10).join(table)}

{chr(10).join(body)}''', encoding='utf-8')
    print(f'{LIST.relative_to(ROOT)}: {len(table)} batches; old ones: {count["R"]} from the sister, {count["N"]} designed there; '
          f'{dl} new; {dn} + {an + cn} paths; {len(unused)} dropped; left out {sum(left.values())}')


# ---------------------------------------------------------------- batches

def section(batch):
    s = LIST.read_text(encoding='utf-8')
    m = re.search(rf'^## {re.escape(batch)}: .*?(?=^## |\Z)', s, re.S | re.M) or die(f'{LIST.name} has no batch {batch}')
    return s, m


def parse(batch):
    """[{line, done, target or None, tag, names}]"""
    out = []
    for l in section(batch)[1][0].splitlines():
        m = re.match(r'- \[(.)\] ', l)
        if m:
            target = re.match(r'- \[.\] `([^`]+)` <- ', l)
            tag = re.search(r'\*\*\[(check|choose)\]\*\*', l)
            sis = re.search(r'; sister: (\S+)', l) if not l.startswith('- [ ] `/') else None
            out.append(dict(line=l, sister=sis and sis[1], done=m[1] == 'x', target=target and target[1], tag=tag and tag[1],
                            names=re.findall(r'`(/[^`]+\.svg)`', l)))
    return out


def show(a):
    for r in parse(a.batch):
        if not r['done']:
            print(r['line'])


def refs(a):
    want = {r['names'][0]: r for r in parse(a.batch) if not r['done']}
    old = set(old_images())
    with tempfile.TemporaryDirectory() as tmp:
        files, items = {}, []
        for _, _, z in jars():
            if len(files) == len(want):
                break
            for n in set(z.namelist()) & {p[1:] for p in want if p not in files}:
                files['/' + n] = pathlib.Path(tmp, f'{len(files)}.svg')
                files['/' + n].write_bytes(z.read(n))
        for p, r in want.items():
            items.append((p[1:-4], files.get(p, 'not installed')))
            if r['target']:
                f = image(r['target'])
                if not f.is_file() and r['target'] in old:
                    f = pathlib.Path(tmp, f'old{len(items)}.svg')
                    f.write_bytes(git('show', f'{OLD}:{image(r["target"]).relative_to(ROOT).as_posix()}'))
                items.append(('-> ' + r['target'], f))
            if r['sister']:
                items.append(('sister: ' + r['sister'], sister_svg(r['sister'])))
        if items:
            sheet(items, a.out)


def parts(a):
    d = RES / 'images'
    fs = sorted(f for f in d.rglob('*.svg') if any(w.lower() in f.relative_to(d).as_posix().lower() for w in a.words))
    sheet([(f.relative_to(d).as_posix()[:-4], f) for f in fs], a.out) if fs else die('nothing found')


def map_(a):
    to = dict(x.split('=', 1) for x in a.to)
    have, new, used = theme(), {}, set()
    for r in parse(a.batch):
        key = next((n for n in r['names'] if n in to), None)
        target = to[key] if key else None if r['tag'] else r['target']
        used.add(key)
        for n in r['names'] if target else []:
            if n not in have and n not in a.skip:
                new[n] = target
    if set(to) - used:
        die(f'not in {a.batch}: {sorted(set(to) - used)}')
    lost = sorted({t for t in new.values() if not (RES / f'images/{t}.svg').is_file()})
    if lost:
        die(f'no such image: {lost}')
    for n, t in new.items():
        print(f'{n} -> {t}')
    print(f'{len(new)} mappings' + (' (dry run)' if a.n else ''))
    if a.n or not new:
        return
    s = THEME.read_bytes().decode('utf-8')
    i = re.search(r'"icons"\s*:\s*\{', s).end()
    end = i + re.search(r'\s*\}', s[i:]).start()  # the icons object holds only strings
    lines = ''.join(f',\n    "{n}": "/images/{t}.svg"' for n, t in new.items())
    s = s[:end] + (lines if have else lines[1:]) + ('' if have else '\n  ') + s[end:]
    assert json.loads(s)['icons'] == {**have, **{n: f'/images/{t}.svg' for n, t in new.items()}}
    THEME.write_bytes(s.encode('utf-8'))


def done(a):
    have, (s, m) = theme(), section(a.batch)
    text, left = m[0], 0
    for r in parse(a.batch):
        if all(n in have and replaced(have[n][8:-4]) for n in r['names']):
            text = text.replace(r['line'], r['line'].replace('- [ ]', '- [x]', 1))
        else:
            left += 1
    s = s[:m.start()] + text + s[m.end():]
    if not left:
        s = s.replace(f'| {a.batch} |', f'| {a.batch} (done) |')
    LIST.write_text(s, encoding='utf-8')
    print(f'{a.batch}: {left} lines open')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    c = p.add_subparsers(dest='cmd', required=True)
    for name, fn in dict(build=build, show=show, refs=refs, parts=parts, map=map_, done=done).items():
        q = c.add_parser(name)
        q.set_defaults(fn=fn)
        if name == 'build':
            q.add_argument('--force', action='store_true')
        elif name == 'parts':
            q.add_argument('words', nargs='+')
        else:
            q.add_argument('batch')
        if name in ('refs', 'parts'):
            q.add_argument('-o', '--out', required=True)
        if name == 'map':
            q.add_argument('--to', nargs='+', action='extend', default=[])
            q.add_argument('--skip', nargs='+', action='extend', default=[])
            q.add_argument('-n', action='store_true')
    a = p.parse_args()
    a.fn(a)


if __name__ == '__main__':
    main()
