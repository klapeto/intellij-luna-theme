# Agent instructions

> Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

IntelliJ Platform theme recreating the Windows XP "Luna" look. Icons are
replaced through the `icons` section of
`src/main/resources/theme/luna.theme.json`.

## Icons: sister rules plus exceptions

Icon work follows the rules of the sister repository **KDE-plasma-luna**,
expected next to this one at `../KDE-plasma-luna`
(<https://github.com/klapeto/KDE-plasma-luna>). If it isn't there, stop and
ask. Write to it only to add a new design, see "New designs".

- Rulebook: `../KDE-plasma-luna/instructions/icon-generation.md`
- Procedure: `../KDE-plasma-luna/instructions/create-icon.md`

This repository's rules **extend** the sister rules. Only where the table below
differs does it win. Everything not listed applies unchanged: concept, Luna
palette, outlines, internal shadows (section 5, rule 8), light from the upper
left, XP perspective, reuse of existing artwork, 16 px stroke widths, the review
questions.

| Topic | Rule in this repository |
|---|---|
| Canvas | Here, one SVG per icon, `width="16" height="16" viewBox="0 0 16 16"`. Follow the sister rules for 16 px variants. The 48 px master and the `.16.svg` stay in the sister repository. |
| Output | The SVG itself is what the IDE loads. No PNGs, no Krita, no `render-icon.sh`. |
| Outer shadow | Built into the SVG, as JetBrains themes need it, except for line icons, see below. The internal shadows follow the sister rules. |
| Size | Long side of the artwork 15 px, in the box 0..15, centred on (7.5, 7.5). The shadow is not counted and uses the rest of the canvas. |
| Names | Descriptive kebab-case (`folder-opened.svg`) in a topic folder of `src/main/resources/images/`, see "Folders". |
| Aliases | More lines in `luna.theme.json` pointing to the same SVG. No symlinks and no copies. |
| Dark variants | None. No `_dark.svg` files. |
| Records | This repository's own log and disclosure files, see "Disclosing AI usage". |

The sister's batch lists, `index.theme` and removal script don't apply here.

### Clean slate

The old icons and their mappings were removed on 2026-12-27. **Every icon now comes
from the sister repository.** Until a batch adds an icon, the IDE shows its own.
Each icon names its source in the sister, in a
line below `<svg>`, next to the AI marker:

```xml
<!-- Source: KDE-plasma-luna icons-svg/<path>.svg -->
```

The AI marker is `modified by` if the sister's file has no
AI marker, because then the drawing is the maintainer's; otherwise copy the sister's
markers and add your own line.

- **The icons this repository had before are not a basis for anything**: not for artwork,
  not for which picture an IDE icon gets, not for names or work lists. Don't look them
  up in git. The picture follows from the **IDE's own icon and its name**. This is only about the
  old icons of this repository: the drawings in KDE-plasma-luna, also the maintainer's, are the source.
- Work in batches ("do D01"): follow
  [instructions/batch-icons.md](instructions/batch-icons.md), from the list in
  [instructions/missing-icons.md](instructions/missing-icons.md). One batch per
  session.

### New designs: sister first, then here

A new design is made **for the sister repository and added there**, and only
then brought here. A design is new if the sister doesn't have that picture yet, also
when it combines existing parts.

1. **Search both repositories** for a fitting picture. Found here: map it. Found in the sister: go to step 4.
2. **Make it in the sister**, by its own rules only: 48 px master, `.16.svg`
   (always, since this theme needs one), its checks and review questions, no
   drop shadow. The exceptions in this file don't count there.
3. **Add it to the sister** with its procedure to the end: SVGs in
   `icons-svg/`, rendered PNGs, its log, disclosure and README. If no
   application requests such an icon by name, use the SVG's name as the icon
   name, and say so in its log.
4. **Bring it here** from the `.16.svg` with the exceptions above: keep the
   internal shadows, drawn as described under "Shadows", check it, add the
   outer shadow, save, map and log it. If an older sister icon has no
   `.16.svg`, draw the 16 px version here from its master. Same picture and, where the
   folders match, the same name. The log names the sister's file under "Based on".

- Look at `git status` in the sister before starting. Leave changes that aren't
  yours alone; if they touch files you need, stop and ask.
- If a step in the sister fails, such as the rendering, stop and report. Don't
  add the icon only here.
- To change the design later, change it in the sister first.
- Each repository gets its own commit, and only when asked.
- Only mappings and corrections stay in this repository alone.

### Folders

Icons are sorted by topic like the sister's `icons-svg/`: `actions/<topic>/`,
`apps/`, `devices/`, `emblems/`, `mime/` (files), `network/`, `objects/`,
`places/` (folders), `preferences/`, `status/<topic>/`, and `theme/` for controls (check boxes, window buttons) and
images that aren't icons.

- Use the folder the sister uses for the same icon. Exceptions: `build`,
  `run`, `step`, `test`, `vcs` and `objects/project` have their own folders
  here, because this theme has many icons of each.
- Name the picture, not the place in the IDE that shows it.
- Each file name exists only once in `images/`, whatever the folder.
- No loose icons directly in `images/` or `actions/`, and no symlinks: a
  mapping line does the same job.
- Before adding a file, look for one that already shows the same thing. Hover,
  inline and focused versions are mapped to the main icon, not drawn separately.
- When a file moves, update every mapping to it in the same change.

### Shadows

There are two kinds. Don't mix them up:

- The **outer shadow** lies under the whole icon. The sister adds it to its PNGs;
  here it must be in the SVG. The maintainer's settings for it are in
  `src/main/resources/images/Values.txt`: blur 35, opacity 75, X +0.5, Y +0.5.
- An **internal shadow** lies under an object that is on top of another one. The
  sister rules decide where there is one and how it looks (section 5, rule 8, the
  values for 16 px). If the sister's icon has none in any size, there is none here.

`icon_port.py` draws both: `lift()` or `inner=` for the internal ones.

**Outer shadow:** one per icon, below everything else, **but none where it blurs
the icon** (sister rules, section 7.3). At 16 px that means icons made of:

- thin lines, dashes or line arrows, and rows of text lines (`step-out`, `text-wrap`)
- flat letters and signs (`regex`, `grammar-inspection`, `character-set`, `refresh-arrows`)
- small nodes joined by black lines (`git`, `merge`)

Treat a family alike: all icons in `actions/step/` have none. Solid objects (a
page, box, disc, window, glossy tile) keep it. If in doubt, compare both versions
at 16 px.

If lines stand beside a solid object, only the object has a shadow, as in
`select-all` (dashed frame, pointer) and `class` (lines, tiles): mark the lines with `line()`. If the icon
is still blurry at 16 px, leave the shadow out altogether, as in `text-wrap`.

How to draw it:

- It is a copy of the icon's **outer silhouette, including its
  strokes**, filled `#000000`, at `opacity:0.75`, moved by (0.5, 0.5).
- Inkscape's blur of 35 % depends on the size of the icon. In the SVG it is
  `stdDeviation = 0.030625 × (width + height)` of that silhouette in px,
  e.g. 0.8575 for 15 × 13.
- Make the filter region large enough: `x`/`y` = −2.4 × stdDeviation ÷
  width/height, and `width`/`height` = 1 + twice that margin.
- Only a Gaussian blur, no `feOffset` or `feDropShadow`.
- The soft edge of the shadow may be cut off by the canvas; the artwork may not.

**Internal shadow on a file page**, in every folder here, also in `actions/`, where
the sister's generated icons have the blurred one: the sister's `mime/` icons use black with
`mix-blend-mode:soft-light`. **The IDE can't draw that and shows solid black**, so
never use it here. Soft light with black squares each colour channel of what lies below,
so draw the same sharp silhouette, moved by (0.5, 0.5) and clipped to the page,
with the page's gradient squared: `#5ca3ff` to `#ffffff`.

**On the side where it shows:** an object in the lower right usually sticks out on the right of
the object below, so its shadow must fall to the lower **left** (`left=True`); on the right
it would lie outside and not be seen. The same side in every size, also in the sister, and in
the `.16.svg` as well as in the 48 px master. `icon_port.py` prints `HIDDEN SHADOW` when the side is
wrong. If hardly anything shows on either side, leave the shadow out.

**Never two internal shadows:** some of the sister's 16 px drawings contain their own,
a pale blue (`#99ccff`) copy of the object behind it (`actions/network/link`). Keep
that one and add none.

### The sister's 16 px drawing stays as it is

If the sister has a `.16.svg`, the icon here must look the same at 16 px, apart from the
shadows. Being built from that file isn't enough: `icon_port.py` limits strokes to 1 px, and
that once turned the bold arrows of `go-first` and `go-last` into thin ones.

- Keep the strokes of the `.16.svg`. A `luna: stroke-exception` line in it is taken over by
  itself; if it has none but its lines are thicker than 1 px, pass `glyph='<reason>'`.
- `icon_port.py` prints `THINNED` when it makes a line of a `.16.svg` thinner. Don't ignore
  it: keep the stroke, or say in the log why the thinner line is right.
- Enlarge both at 16 px, the sister's `.16.svg` and the final icon, and compare them side by
  side. The same goes for variants made from such a drawing, such as a grey one, also in the sister.

**Exception, folders:** the IDE enlarges the icons above 100 %, and the sister's 16 px folder,
drawn in whole-pixel steps, then looks blocky. So folders here have the smooth outline of the
maintainer's earlier `folder.svg`. After bringing in an icon with a folder, run
`python3 instructions/smooth-folders.py`. The sister keeps its own drawing.

**Symbols on a file page** stay inside its border, 1.5–2 px from the page's outer edge
(sister rules, section 6.4); their internal shadow may fall onto the border. If the sister's `.16.svg` breaks this, correct it there first.

### Checking

The sister's `check-icon.py` counts the outer shadow as artwork and reports false
size and clipping errors. So check the drawing **before adding it**,
as `<scratch>/<name>.16.svg` in a scratch directory outside the repository
(the `.16` makes it apply the 16 px rules):

```bash
python3 -B ../KDE-plasma-luna/instructions/check-icon.py --ai <scratch>/<name>.16.svg
python3 -B ../KDE-plasma-luna/instructions/preview-icon.py <scratch>/<name>.16.svg --sibling <scratch>/<sibling>.png -o <scratch>/review.png
```

`--sibling` needs a PNG: export one from an icon here with
`inkscape <icon>.svg -w 48 -h 48 -o <scratch>/<sibling>.png`.

Then add the outer shadow, save as `src/main/resources/images/<folder>/<name>.svg`, export
the final SVG at 16 and 64 px and look at both next to existing icons.

### Mappings

- Map the classic path and its New UI twin (`/general/x.svg` and
  `/expui/general/x.svg`), and `@20x20` where the IDE has one.
- Look at the picture before mapping it; names can mislead.
- Edit only the lines you need. Every target must exist, with exact case:

```bash
python3 - <<'PY'
import json, pathlib
r = pathlib.Path('src/main/resources')
have = {'/' + p.relative_to(r).as_posix() for p in r.rglob('*.svg') if p.is_file()}
icons = json.load(open(r / 'theme/luna.theme.json'))['icons']
print([(k, v) for k, v in icons.items() if v not in have] or 'all targets exist')
PY
```

## Disclosing AI usage

All AI usage must be disclosed, **always naming the tool and the exact
model**. Follow [AI-DISCLOSURE.md](AI-DISCLOSURE.md). In short:

- **SVGs** created or edited by AI carry the `<!-- AI: … -->` marker.
- **Icon log:** every AI icon creation, change, mapping, rename or deletion
  gets an entry in [instructions/ai-icon-log.md](instructions/ai-icon-log.md).
  A task isn't done until its entry exists.
- **Other files** get a "Written with AI assistance" line and a row in
  `AI-DISCLOSURE.md`.
- **Commits** end with a trailer naming the model; **pull requests** say so
  in the description.

Do not commit unless asked.
