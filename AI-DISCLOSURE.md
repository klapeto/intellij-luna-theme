# AI usage disclosure

> Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6).

This file lists the recorded uses of AI in this repository and the rules
that keep the list complete. It follows the disclosure rules of the sister
repository [KDE-plasma-luna](https://github.com/klapeto/KDE-plasma-luna).
Recording started on 2026-12-27.

If something here is missing or wrong, that is a bug. Please open an issue.

## Summary

| Area | AI involvement |
|---|---|
| Icon images (`src/main/resources/images/`) | None drawn or edited by AI on record. 241 duplicate files removed and the others sorted into topic folders by AI (Claude Code, Claude Opus 5.6 / `claude-opus-5-6`); listed in the icon log. |
| Icon mappings (`src/main/resources/theme/luna.theme.json`) | 21 mappings corrected, and those of removed or moved files redirected, by AI (Claude Code, Claude Opus 5.6 / `claude-opus-5-6`); listed in [instructions/ai-icon-log.md](instructions/ai-icon-log.md). JSON has no comments, so the file itself carries no marker. |
| Agent instructions and disclosure files | AI-written, directed by the maintainer (see below). |

## AI-authored files

| File | Tool | Model | What the AI did |
|---|---|---|---|
| `AGENTS.md`, `CLAUDE.md` | Claude Code | Claude Opus 5.6 (`claude-opus-5-6`) | Written by AI: agent instructions; the exceptions to the sister rules were confirmed by the maintainer. |
| `AI-DISCLOSURE.md` | Claude Code | Claude Opus 5.6 (`claude-opus-5-6`) | Written by AI: this file, adapted from the sister repository. |
| `instructions/ai-icon-log.md` | Claude Code | Claude Opus 5.6 (`claude-opus-5-6`) | Template written by AI, adapted from the sister repository. Each entry names its own tool and model. |
| `README.md` | Claude Code | Claude Opus 5.6 (`claude-opus-5-6`) | AI added the "AI usage" section only. |

## Rules for all future AI use

These apply to every contributor and every AI tool.

0. **Always name the model.** Every disclosure names the **tool** and the
   **exact model**, with its ID where available, e.g. `Claude Opus 5.6
   (claude-opus-5-6)`. If several models contributed, name each one. If it
   is genuinely unknown, write "model not recorded". Never guess.
1. **Commit trailer.** Every commit with AI-made content ends with
   `Co-Authored-By: <model> <address>` or `Assisted-by: <tool> (<model>)`.
2. **This file.** Any other file written or substantially modified by AI
   gets a row in the table above, in the same change. A model that later
   revises a listed file is added to its row.
3. **Icons.** Every AI icon creation, modification, mapping, rename or
   deletion gets an entry in the icon log. Every SVG an AI creates or edits
   carries this comment as the first child of `<svg>`:

   ```xml
   <!-- AI: created|modified by <tool> (<model>) on YYYY-MM-DD; see instructions/ai-icon-log.md -->
   ```

   Keep existing markers and add new ones below them, also when artwork is
   copied from the sister repository. When icon images are first made or
   changed by AI, update the summary above and the README.
4. **In-file marker.** AI-authored scripts and documents say so near the
   top, with the model.
5. **Pull requests** that include AI work say so, naming tool and model.
6. Never remove or soften an existing disclosure. **Exception:** an icon
   that was never committed and is removed again is treated as never
   created, so its records go with it.
