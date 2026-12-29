# Do one batch of icons: procedure

> Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

For one batch of [missing-icons.md](missing-icons.md), e.g. "do D01". The
rules are in [AGENTS.md](../AGENTS.md) and, through it, in the sister's
rulebook; read both first. Do **one batch per session**.

`B` below is `python3 instructions/icon-batches.py` (its docstring lists every
option), and `<scratch>` a temporary directory outside the repository.

| Batch | What | Steps |
|---|---|---|
| **D** | new picture for missing IDE icons | "Drawing batches" |
| **A** | only mappings | "Mapping batches" |

## Drawing batches (D)

1. **Look.** `B show D03`, then `B refs D03 -o <scratch>/refs.png` and view it.
   The IDE's icon and its name decide the **meaning**, nothing else does, least of all
   the icons this theme had before. Never copy the IDE's shapes, and
   never put their files in the repository.
2. **Reuse.** For each line, first look for a picture that already fits:
   the spare images in the list, `B parts folder clock -o <scratch>/parts.png` here, then the sister's
   `icons-svg/`. Lines with the same meaning share one picture. If one here
   fits, go straight to step 6; if one in the sister fits, to step 5.
3. **Concept.** At most 3 objects per icon, from existing Luna artwork where
   possible, and one consistent badge per meaning across the batch. Check that
   the **same name** paths really mean the same.
   An **[overlay]** line is a small mark in a corner of another icon: draw only the mark,
   in the IDE's corner and about its size, with `badge=` in `icon_port.py`.
4. **Draw in the sister first**, as AGENTS.md says under "New designs": all new
   icons of the batch with 48 px master and `.16.svg`, by steps 3 to 5 of the
   sister's `instructions/batch-icons.md` and with its `icon_parts.py`, then
   rendered, checked and recorded there. Its commands that take a batch name
   (`B render D03`, `B link`, `B done`) are for its own list: use
   `check-icon.py` and `render-icon.sh` from its `create-icon.md` instead. Run
   nothing else with Inkscape or Krita while it renders.
5. **Bring them here.** Use the library [icon_port.py](icon_port.py) from a
   throwaway script; its docstring has an example. It leaves out what you name in
   `drop`, runs the checks, adds the shadows and makes a review sheet. In detail:
   Copy each `.16.svg` to `<scratch>/svg/<name>.16.svg`,
   keep the internal shadows as AGENTS.md describes ("Shadows"), and check it as described in
   AGENTS.md ("Checking"). Add the outer shadow, except to line icons ("Shadows"), look at the final SVGs at 16 and 64 px next to
   existing icons, and copy them to `src/main/resources/images/<folder>/<name>.svg`
   with `cp -n`, after making sure that no file has that name.
   Compare every icon that has a `.16.svg` with it at 16 px, side by side, and act on each
   `THINNED` line the library prints (AGENTS.md, "The sister's 16 px drawing stays as it is").
   Sizes: a line with a size, such as (12×12), is drawn smaller by the IDE. The
   theme's icons are 16×16; use the smaller size only if the maintainer asks.
6. **Map.** `B map D03 --to /expui/actions/addLink.svg=actions/edit/add-link … -n`,
   read it, then again without `-n`. One `--to` covers all paths of the line;
   leave out those that don't fit with `--skip`.
7. **Verify** with the mapping check in AGENTS.md.
8. **Record.** One entry for the batch in [ai-icon-log.md](ai-icon-log.md), the
   summaries in `AI-DISCLOSURE.md` and `README.md`, then `B done D03`, which
   ticks the lines whose paths are all mapped. The sister has its own entry
   from step 4.
9. **Report** the concept, what needs the maintainer's eye and what was
   skipped, for both repositories. Don't commit unless asked; each repository
   gets its own commit.

## Logos and controls (D120 to D130)

- **Logos** keep their own shape and colours, so that they are recognised at once. Only the
  finish is Luna: gradient, outline and light. Don't combine or reinterpret them. They are new designs
  like any other and are made in the sister first.
- **Check boxes and radio buttons:** a check box from this theme works in a running IDE (tried by
  the maintainer on 2026-12-29). Map only `/com/intellij/ide/ui/laf/icons/intellij/…`: the theme inherits from
  "IntelliJ" and is light, so the `darcula` and `themes/expUI` paths are never asked for. They keep the
  IDE's size, not 16 px: a 14 px box at (3, 2) on a 19 × 19 canvas, no outer shadow, in `images/theme/`.
- **Window buttons:** work too (the maintainer saw the red close button on KDE on 2026-12-29). Canvas 20 px for
  `/linux/theme/kde/`, 24 px for `gnome/`, 16 px for `windows/`; one file per size and state.
- **All controls:** compare the canvas with the IDE's own file; the tree arrows are 9 × 11 and 11 × 9
  (our plus and minus boxes are both 11 × 11, so that they stay in place when a node opens).
  All states of a control (normal, focused, disabled, selected) are drawn together.

## Mapping batches (A)

The image must exist. If it doesn't yet, bring it from the sister first.

No drawing: `B show A01`, `B refs A01 -o <scratch>/refs.png` (each IDE icon is
followed by the image it would get), view it, then `B map A01`.

- Plain lines are mapped as listed. Leave one out with `--skip` if the picture
  is wrong.
- **[choose]** and **[check]** lines are mapped only with
  `--to <path>=<image>`. A line can hold different pictures: decide for each path.
- If no image fits, add the path to [needs-drawing.json](needs-drawing.json) with the reason
  (`overlay`, `logo`, `small arrow` or `other picture`). After the batch, run
  `B build --force`: it puts these paths into the D batches and **renumbers them**, so not
  in the middle of a D batch.

Then steps 7 to 9.

## Building the list again

`B build --force` compares the installed IDEs with the theme again, for example
after an IDE update. It drops what is mapped by now and **renumbers the
batches**, so do it between batches, not during one.
