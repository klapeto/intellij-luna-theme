# Do one batch of icons: procedure

> Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

For one batch of [missing-icons.md](missing-icons.md), e.g. "do R01". The
rules are in [AGENTS.md](../AGENTS.md) and, through it, in the sister's
rulebook; read both first. Do **one batch per session**.

`B` below is `python3 instructions/icon-batches.py` (its docstring lists every
option), and `<scratch>` a temporary directory outside the repository.

| Batch | What | Steps |
|---|---|---|
| **R** | the theme had this icon, the sister has the picture | "Old icons" |
| **N** | the theme had this icon, the sister doesn't have it yet | "Old icons", with step 4 of "Drawing batches" |
| **D** | new picture for missing IDE icons | "Drawing batches" |
| **A** | only mappings | "Mapping batches" |

## Old icons (R and N)

1. **Look.** `B show R01`, then `B refs R01 -o <scratch>/refs.png` and view it. It
   shows the IDE's icon, the theme's old image (from git) and the sister's version of each line. If the
   sister's picture means something else, treat the line as **N**. If an IDE path
   doesn't suit the picture at all, note it for the report.
2. **N only: design in the sister first**, steps 3 and 4 of "Drawing batches". The
   old image shows the idea; don't copy its artwork.
3. **Bring it here**, step 5 of "Drawing batches", under the
   name in the list. Add the `Source: KDE-plasma-luna` line and the AI
   marker as AGENTS.md says under "Clean slate". Tags:
   - **[corner]**: place the sister's picture in the corner and size of the old mark.
   - **[no 16]**: draw the 16 px version here from the sister's master.
   - **[merge]**: make only the image it names and map this line to it with
     `--to <path>=<image>` in step 4. If one picture doesn't suit both, treat the
     line as **N**.
   - **[other IDE]**: only for IDEs that aren't installed here, such as Android Studio.
4. **Map.** `B map R01 -n`, read it, then `B map R01`. It adds all paths of the lines.
5. **Verify, record and report**, steps 7 to 9 of "Drawing batches", with `B done R01`.
   It ticks a line only if all its paths are mapped to images with a `Source` line.

## Drawing batches (D)

1. **Look.** `B show D03`, then `B refs D03 -o <scratch>/refs.png` and view it.
   The IDE's icons show the **meaning** only: never copy their shapes, and
   never put their files in the repository.
2. **Reuse.** For each line, first look for a picture that already fits:
   `B parts folder clock -o <scratch>/parts.png` here, then the sister's
   `icons-svg/`. Lines with the same meaning share one picture. If one here
   fits, go straight to step 6; if one in the sister fits, to step 5.
3. **Concept.** At most 3 objects per icon, from existing Luna artwork where
   possible, and one consistent badge per meaning across the batch. Check that
   the **same name** paths really mean the same.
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

## Mapping batches (A)

The image must exist. If it doesn't yet, bring it from the sister first.

No drawing: `B show A01`, `B refs A01 -o <scratch>/refs.png` (each IDE icon is
followed by the image it would get), view it, then `B map A01`.

- Plain lines are mapped as listed. Leave one out with `--skip` if the picture
  is wrong.
- **[choose]** and **[check]** lines are mapped only with
  `--to <path>=<image>`. If no image fits, say so in the report; the icon then
  needs a drawing.

Then steps 7 to 9.

## Building the list again

`B build --force` compares the installed IDEs with the theme again, for example
after an IDE update. It drops what is mapped by now and **renumbers the
batches**, so do it between batches, not during one.
