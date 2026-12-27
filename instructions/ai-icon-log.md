# AI icon log

> Template written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see [AI-DISCLOSURE.md](../AI-DISCLOSURE.md).

Every icon that an AI agent creates, modifies, maps, renames or deletes is
recorded here, **one entry per task, newest first**. The log is append-only:
to correct an entry, add a new one. **One exception:** when an icon that was
never committed is removed, its entries are removed too.

## Entry template

Copy this block to the top of "Entries" and fill it in. Write "none" rather
than deleting a line.

```markdown
### YYYY-MM-DD — <icon-name>[, …] — <new | modified | mapping | renamed | deleted>

- **Agent:** <tool> / <exact model name and ID>
- **Requested by / request:** <who asked, and a one-line summary>
- **Concept:** <metaphor, objects (≤3), perspective; each object's defining shape features and colours>
- **Based on:** <existing SVGs or parts reused, incl. from KDE-plasma-luna, or "drawn from scratch">
- **SVG:** <paths created or changed>
- **Shadow:** <stdDeviation per object, or none and why>
- **Mappings:** <IDE path -> image, …>
- **Verification:** <check-icon.py result before the shadow; review questions with counts; final look at 16 and 64 px; mapping check>
- **Deviations:** <every deviation from AGENTS.md or the sister rules and why>
- **Open issues:** <anything left for a human>
```

## Entries

<!-- New entries go directly below this line, newest first. -->

### 2026-12-27 — 21 icon mappings — mapping

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "Fix mappings first" (19 mappings to images that don't exist, and 2 that looked like slips). Commit `dbbe668`; this entry was written afterwards.
- **Concept:** none, existing images only.
- **Based on:** existing images, chosen by looking at them.
- **SVG:** none
- **Shadow:** none, no image changed
- **Mappings:**
  - `/actions/showViewer.svg` -> `/images/document-preview.svg` (was `/images/actions/showViewer.svg`)
  - `/actions/force_step_over.svg` -> `/images/icons/actions/force_step_over.svg` (was `/images/actions/force_step_over.svg`)
  - `/general/nextOccurence.svg` -> `/images/actions/nextOccurence.svg` (was `/images/general/nextOccurence.svg`)
  - `/general/previousOccurence.svg` -> `/images/actions/previousOccurence.svg` (was `/images/general/previousOccurence.svg`)
  - `/general/startDebugger.svg` -> `/images/run.svg` (was `/images/general/startDebugger.svg`)
  - `/general/zoomin.svg` -> `/images/zoom-in.svg` (was `/images/general/zoomin.svg`)
  - `/general/zoomOut.svg` -> `/images/zoom-out.svg` (was `/images/general/zoomOut.svg`)
  - `/icons/main.svg` -> `/images/main.svg` (was `/images/logo.svg`)
  - `/icons/com/jetbrains/python/pythonPackages.svg` -> `/images/package.svg` (was `/images/rider/toolWindows/toolWindowNuGet.svg`)
  - `/ide/notification/ideUpdate.svg` -> `/images/update.svg` (was `/images/ide/notification/ideUpdate.svg`)
  - `/resharper/UnitTesting/RunFailedTests.svg` -> `/images/rider/unitTesting/RunFailedTests.svg` (was `/images/resharper/UnitTesting/RunFailedTests.svg`)
  - `/resharper/WinForms/UserControl.svg` -> `/images/resharper/WinForms/UserControl.svg` (was `/images/resharper/WinForm/UserControl.svg`)
  - `/toolWindowDotTrace.svg` -> `/images/stopwatch.svg` (was `/images/toolwindows/toolWindowDotTrace.svg`)
  - `/resharper/UnitTestingCoverage/Cover.svg` -> `/images/coverage.svg` (was `/images/cover.svg`)
  - `/resharper/expui/DotCover/UnitTestingAppendToContinuousTestingSession.svg` -> `/images/rerun.svg` (was `/images/run-rerun.svg`)
  - `/general/left.svg` -> `/images/move-back.svg` (was `/images/move-left.svg`)
  - `/expui/general/left.svg` -> `/images/move-back.svg` (was `/images/move-left.svg`)
  - `/general/right.svg` -> `/images/move-forward.svg` (was `/images/move-right.svg`)
  - `/expui/general/right.svg` -> `/images/move-forward.svg` (was `/images/move-right.svg`)
  - `/actions/report.svg` -> `/images/list-file.svg` (was `/images/checkmark.svg`)
  - `/general/chevronDown.svg` -> `/images/expand.svg` (was `/images/export.svg`)
- **Verification:** all 1485 mapping targets exist, compared with exact case. Not checked in a running IDE.
- **Deviations:** none
- **Open issues:** `/icons/main.svg` pointed to `logo.svg`, which was never added; `main.svg` stands in for it. `/actions/showViewer.svg` -> `document-preview.svg` is a guess from the name.
