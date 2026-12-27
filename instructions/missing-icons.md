# Icon work list

> Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

Work list for the clean slate. The icons inside the installed IDEs, their pictures
and their names, are the only basis; every icon is made in or brought from KDE-plasma-luna. Made by
`python3 instructions/icon-batches.py build` on 2026-12-27, which compares
those icons with `luna.theme.json`. It does not update itself.

IDEs compared: JetBrains Rider 2026.3.2, CLion 2026.3.2, WebStorm 2026.2.0.1, IntelliJ IDEA 2025.2, GoLand 2024.3.5.

| Batches | Icons | Designs to make in the sister | IDE paths |
|---|---|---|---|
| **D**: new picture for missing IDE icons | 3720 | 3720 | 6203 |
| **A**: only mappings, to be checked | 0 | 0 | 580 |

Already done: 263 icons for 1801 IDE paths. The number of D designs is an upper limit: many
lines can share a picture with another line, with an existing icon or with one of the sister's.

## How to use it

- Ask for a batch by its ID, for example "do D03". Follow [batch-icons.md](batch-icons.md).
- **D** comes first what every IDE shows, then single languages and
  products. Skip those of IDEs you don't use. Do **A** batches at any time.
- A **D** line is one picture to make: the IDE path, its size if it isn't
  16×16, then more paths for the same picture.
  - **also**: the IDE's own twins (New UI, `@20x20`, identical files).
  - **same name**: other icons with that name in the same topic. Check that
    they mean the same; leave them out if not.
  - **sister**: KDE-plasma-luna has an SVG with that name. Look at it first.
- An **A** line needs no drawing: `existing image` <- IDE paths to map to it.
  - **[choose]**: the twins are mapped to different images today.
  - **[check]**: only the name matches. Look at both pictures first.

## Spare images

No IDE path uses these 16 images now. Look here first when a D line needs a picture:

- actions/alignment/align-horizontal-baseline
- actions/clock/recent
- actions/favourites/favourites-add
- actions/favourites/favourites-remove
- actions/layout/service-layout
- actions/map/coordinate
- actions/refresh/refresh-arrows
- actions/selection/cursor
- actions/shop/cart
- actions/window/window
- actions/window/window-disabled
- apps/visual-studio
- devices/cpu
- devices/keyboard
- mime/symbol-file
- objects/book

## Left out

| What | IDE paths |
|---|---|
| Logos of IDEs and editors | 77 |
| Logos of databases, browsers, CI services, issue trackers and AI providers | 129 |
| Window buttons, check boxes, shadows and other parts of the look and feel | 151 |
| Godot engine node types | 927 |
| Icon set for the branding of GitHub Actions | 287 |
| Promotion, "what's new", surveys and onboarding | 73 |
| Internal tools of the IDE developers | 28 |
| Pictures larger than 24 px (illustrations and large logos) | 321 |
| Blank icons | 41 |

Dark versions (`_dark.svg`) are not counted. 220 paths in the theme are in none of these
IDEs, for example those of Android Studio or older versions; they do no harm.

## Batches

| Batch | Contents | Icons | IDE paths |
|---|---|---|---|
| D01 | Editor, actions and general controls (1 of 5) | 38 | 68 |
| D02 | Editor, actions and general controls (2 of 5) | 38 | 70 |
| D03 | Editor, actions and general controls (3 of 5) | 38 | 67 |
| D04 | Editor, actions and general controls (4 of 5) | 38 | 60 |
| D05 | Editor, actions and general controls (5 of 5) | 39 | 89 |
| D06 | Tool windows, notifications and status (1 of 3) | 30 | 36 |
| D07 | Tool windows, notifications and status (2 of 3) | 30 | 64 |
| D08 | Tool windows, notifications and status (3 of 3) | 31 | 62 |
| D09 | Gutter, hierarchy and code symbols (1 of 4) | 43 | 90 |
| D10 | Gutter, hierarchy and code symbols (2 of 4) | 44 | 59 |
| D11 | Gutter, hierarchy and code symbols (3 of 4) | 44 | 87 |
| D12 | Gutter, hierarchy and code symbols (4 of 4) | 44 | 95 |
| D13 | Run, debug, test and profile (1 of 3) | 37 | 68 |
| D14 | Run, debug, test and profile (2 of 3) | 37 | 69 |
| D15 | Run, debug, test and profile (3 of 3) | 37 | 78 |
| D16 | Version control, diff and review (1 of 3) | 30 | 48 |
| D17 | Version control, diff and review (2 of 3) | 31 | 33 |
| D18 | Version control, diff and review (3 of 3) | 31 | 41 |
| D19 | File types and languages (1 of 2) | 31 | 64 |
| D20 | File types and languages (2 of 2) | 31 | 78 |
| D21 | Code With Me | 37 | 64 |
| D22 | Databases (1 of 4) | 42 | 80 |
| D23 | Databases (2 of 4) | 42 | 68 |
| D24 | Databases (3 of 4) | 42 | 78 |
| D25 | Databases (4 of 4) | 43 | 82 |
| D26 | Terminal, web, markup and built-in tools (1 of 5) | 38 | 57 |
| D27 | Terminal, web, markup and built-in tools (2 of 5) | 39 | 63 |
| D28 | Terminal, web, markup and built-in tools (3 of 5) | 38 | 50 |
| D29 | Terminal, web, markup and built-in tools (4 of 5) | 39 | 58 |
| D30 | Terminal, web, markup and built-in tools (5 of 5) | 39 | 53 |
| D31 | AI Assistant and Air (1 of 5) | 40 | 47 |
| D32 | AI Assistant and Air (2 of 5) | 40 | 48 |
| D33 | AI Assistant and Air (3 of 5) | 41 | 52 |
| D34 | AI Assistant and Air (4 of 5) | 40 | 49 |
| D35 | AI Assistant and Air (5 of 5) | 41 | 52 |
| D36 | Rider (1 of 6) | 41 | 115 |
| D37 | Rider (2 of 6) | 41 | 72 |
| D38 | Rider (3 of 6) | 42 | 71 |
| D39 | Rider (4 of 6) | 41 | 82 |
| D40 | Rider (5 of 6) | 41 | 83 |
| D41 | Rider (6 of 6) | 42 | 90 |
| D42 | ReSharper: symbols, projects and files (1 of 8) | 43 | 75 |
| D43 | ReSharper: symbols, projects and files (2 of 8) | 43 | 61 |
| D44 | ReSharper: symbols, projects and files (3 of 8) | 43 | 61 |
| D45 | ReSharper: symbols, projects and files (4 of 8) | 43 | 86 |
| D46 | ReSharper: symbols, projects and files (5 of 8) | 43 | 72 |
| D47 | ReSharper: symbols, projects and files (6 of 8) | 43 | 66 |
| D48 | ReSharper: symbols, projects and files (7 of 8) | 43 | 90 |
| D49 | ReSharper: symbols, projects and files (8 of 8) | 44 | 82 |
| D50 | ReSharper: common, inspections and services (1 of 11) | 42 | 63 |
| D51 | ReSharper: common, inspections and services (2 of 11) | 42 | 66 |
| D52 | ReSharper: common, inspections and services (3 of 11) | 42 | 53 |
| D53 | ReSharper: common, inspections and services (4 of 11) | 42 | 54 |
| D54 | ReSharper: common, inspections and services (5 of 11) | 42 | 52 |
| D55 | ReSharper: common, inspections and services (6 of 11) | 42 | 75 |
| D56 | ReSharper: common, inspections and services (7 of 11) | 42 | 68 |
| D57 | ReSharper: common, inspections and services (8 of 11) | 42 | 112 |
| D58 | ReSharper: common, inspections and services (9 of 11) | 42 | 91 |
| D59 | ReSharper: common, inspections and services (10 of 11) | 42 | 55 |
| D60 | ReSharper: common, inspections and services (11 of 11) | 43 | 90 |
| D61 | Docker, Kubernetes and cloud (1 of 3) | 30 | 62 |
| D62 | Docker, Kubernetes and cloud (2 of 3) | 31 | 41 |
| D63 | Docker, Kubernetes and cloud (3 of 3) | 31 | 49 |
| D64 | C, C++ and embedded (1 of 3) | 30 | 56 |
| D65 | C, C++ and embedded (2 of 3) | 31 | 48 |
| D66 | C, C++ and embedded (3 of 3) | 31 | 74 |
| D67 | JavaScript, TypeScript and Node.js (1 of 3) | 30 | 38 |
| D68 | JavaScript, TypeScript and Node.js (2 of 3) | 31 | 45 |
| D69 | JavaScript, TypeScript and Node.js (3 of 3) | 31 | 36 |
| D70 | Python and notebooks (1 of 2) | 38 | 55 |
| D71 | Python and notebooks (2 of 2) | 39 | 61 |
| D72 | Go, Rust, Kotlin, Groovy and other languages (1 of 2) | 44 | 80 |
| D73 | Go, Rust, Kotlin, Groovy and other languages (2 of 2) | 45 | 81 |
| D74 | Java and build tools (1 of 3) | 41 | 95 |
| D75 | Java and build tools (2 of 3) | 41 | 89 |
| D76 | Java and build tools (3 of 3) | 41 | 98 |
| D77 | Spring | 21 | 35 |
| D78 | JPA (1 of 2) | 24 | 49 |
| D79 | JPA (2 of 2) | 25 | 53 |
| D80 | Unity, Godot and game development | 40 | 78 |
| D81 | dotMemory, dotTrace and dotCover (1 of 10) | 42 | 57 |
| D82 | dotMemory, dotTrace and dotCover (2 of 10) | 42 | 60 |
| D83 | dotMemory, dotTrace and dotCover (3 of 10) | 43 | 57 |
| D84 | dotMemory, dotTrace and dotCover (4 of 10) | 42 | 43 |
| D85 | dotMemory, dotTrace and dotCover (5 of 10) | 43 | 51 |
| D86 | dotMemory, dotTrace and dotCover (6 of 10) | 42 | 47 |
| D87 | dotMemory, dotTrace and dotCover (7 of 10) | 42 | 83 |
| D88 | dotMemory, dotTrace and dotCover (8 of 10) | 43 | 49 |
| D89 | dotMemory, dotTrace and dotCover (9 of 10) | 42 | 47 |
| D90 | dotMemory, dotTrace and dotCover (10 of 10) | 43 | 49 |
| D91 | ReSharper: options, Visual Studio and product UI (1 of 5) | 38 | 49 |
| D92 | ReSharper: options, Visual Studio and product UI (2 of 5) | 38 | 55 |
| D93 | ReSharper: options, Visual Studio and product UI (3 of 5) | 39 | 42 |
| D94 | ReSharper: options, Visual Studio and product UI (4 of 5) | 38 | 40 |
| D95 | ReSharper: options, Visual Studio and product UI (5 of 5) | 39 | 48 |
| D96 | Other platform icons (1 of 2) | 25 | 42 |
| D97 | Other platform icons (2 of 2) | 25 | 49 |
| A01 | Known twins (1 of 1) | 0 | 147 |
| A02 | Same name, to be checked (1 of 5) | 0 | 102 |
| A03 | Same name, to be checked (2 of 5) | 0 | 71 |
| A04 | Same name, to be checked (3 of 5) | 0 | 91 |
| A05 | Same name, to be checked (4 of 5) | 0 | 74 |
| A06 | Same name, to be checked (5 of 5) | 0 | 95 |

## D01: Editor, actions and general controls (1 of 5)

- [ ] `/expui/actions/addDirectory.svg`
- [ ] `/expui/actions/addLink.svg`; also: `/toolbarDecorator/addLink.svg`
- [ ] `/expui/actions/aiIntentionBulb.svg`
- [ ] `/expui/actions/attach.svg`; also: `/resharper/DotProfiler/AttachAiAnalyses.svg`
- [ ] `/actions/CheckMulticaret.svg`
- [ ] `/actions/close.svg`; also: `/expui/general/closeSmall.svg`
- [ ] `/actions/closeDarkGrey.svg`
- [ ] `/actions/closeHovered.svg`; also: `/expui/general/closeSmallHovered.svg`
- [ ] `/actions/collapseall.svg`; also: `/expui/general/collapseAll.svg`
- [ ] `/actions/colors.svg`
- [ ] `/actions/dependencyAnalyzer.svg`; also: `/expui/build/dependencyAnalyzer.svg`
- [ ] `/actions/diagramDiff.svg`; also: `/expui/actions/diagramDiff.svg`
- [ ] `/actions/diffWithClipboard.svg` (16×17); also: `/expui/actions/diffWithClipboard.svg`
- [ ] `/actions/dynamicUsages.svg`
- [ ] `/actions/enableNewUi.svg`
- [ ] `/actions/enableNewUiSelected.svg`
- [ ] `/actions/expandall.svg`; also: `/expui/general/expandAll.svg`; sister: actions/navigation/expand-all
- [ ] `/actions/findBackward.svg`; also: `/expui/actions/findBackward.svg`
- [ ] `/actions/findEntireFile.svg`; also: `/expui/actions/findEntireFile.svg`
- [ ] `/actions/findForward.svg`; also: `/expui/actions/findForward.svg`
- [ ] `/actions/GroupByClass.svg`; also: `/expui/actions/groupByClass.svg`
- [ ] `/actions/GroupByFile.svg`; also: `/expui/actions/groupByFile.svg`
- [ ] `/actions/groupByMethod.svg`; also: `/expui/actions/groupByMethod.svg`
- [ ] `/actions/GroupByModule.svg`; also: `/expui/actions/groupByModule.svg`
- [ ] `/actions/GroupByModuleGroup.svg`; also: `/expui/actions/groupByModuleGroup.svg`
- [ ] `/actions/GroupByPackage.svg`; also: `/expui/actions/groupByPackage.svg`
- [ ] `/actions/GroupByPrefix.svg`
- [ ] `/actions/groupByTestProduction.svg`; also: `/expui/actions/groupByTestProduction.svg`
- [ ] `/actions/inlayRenameInCommentsActive.svg` (12×12); also: `/expui/codeInsight/inlayRenameInCommentsActive.svg`
- [ ] `/actions/inlayRenameInNoCodeFiles.svg` (12×12); also: `/expui/codeInsight/inlayRenameInNoCodeFiles.svg`
- [ ] `/actions/inlayRenameInNoCodeFilesActive.svg` (12×12); also: `/expui/codeInsight/inlayRenameInNoCodeFilesActive.svg`
- [ ] `/actions/inlaySecuredShield.svg` (12×12); also: `/expui/codeInsight/inlaySecuredShield.svg`
- [ ] `/actions/inlineDropFrameSelected.svg` (12×12)
- [ ] `/actions/inSelection.svg`; also: `/expui/actions/inSelection.svg`
- [ ] `/actions/install.svg`; also: `/expui/actions/install.svg`
- [ ] `/actions/intentionBulb.svg`; also: `/expui/codeInsight/intentionBulb.svg`
- [ ] `/actions/intentionBulbGrey.svg`; also: `/expui/codeInsight/intentionBulbGrey.svg`
- [ ] `/actions/matchCase.svg`; also: `/expui/inline/matchCase.svg`, `/actions/matchCaseHovered.svg`, `/actions/matchCaseSelected.svg`

## D02: Editor, actions and general controls (2 of 5)

- [ ] `/actions/move-to-button.svg` (12×12); also: `/expui/actions/moveToButton.svg`
- [ ] `/actions/moveToBottomRight.svg`; also: `/expui/actions/moveToBottomRight.svg`
- [ ] `/expui/actions/moveToLeft.svg`
- [ ] `/expui/actions/moveToLeftSideBySide.svg`
- [ ] `/actions/moveToLeftTop.svg`; also: `/expui/actions/moveToLeftTop.svg`
- [ ] `/expui/actions/moveToRight.svg`
- [ ] `/actions/moveToRightBottom.svg`; also: `/expui/actions/moveToRightBottom.svg`
- [ ] `/expui/actions/moveToRightSideBySide.svg`
- [ ] `/actions/moveToRightTop.svg`; also: `/expui/actions/moveToRightTop.svg`
- [ ] `/actions/moveToTopLeft.svg`
- [ ] `/actions/moveToTopRight.svg`
- [ ] `/expui/actions/notificationsBottomLeft.svg`
- [ ] `/expui/actions/notificationsBottomRight.svg`
- [ ] `/expui/actions/notificationsTopLeft.svg`
- [ ] `/expui/actions/notificationsTopRight.svg`
- [ ] `/actions/play_back.svg`; also: `/icons/expui/playBack.svg`, `/expui/actions/playBack.svg`
- [ ] `/expui/actions/playSound.svg`
- [ ] `/actions/popFrame.svg`; also: `/expui/actions/popFrame.svg`
- [ ] `/actions/preserveCase.svg`; also: `/actions/preserveCaseHover.svg`, `/expui/inline/preserveCase.svg`, `/actions/preserveCaseSelected.svg`
- [ ] `/actions/previewDetailsVertically.svg`; also: `/expui/general/previewHorizontally.svg`
- [ ] `/actions/profile.svg`; also: `/expui/run/profile.svg`
- [ ] `/actions/profileBlue.svg`; also: `/expui/actions/profileBlue.svg`
- [ ] `/actions/profileCPU.svg`; also: `/expui/actions/profileCPU.svg`
- [ ] `/actions/profileRed.svg`; also: `/expui/actions/profileRed.svg`
- [ ] `/actions/profileYellow.svg`; also: `/expui/actions/profileYellow.svg`
- [ ] `/actions/projectDirectory.svg`; also: `/expui/actions/projectDirectory.svg`
- [ ] `/actions/projectWideAnalysisOff.svg`; also: `/expui/general/projectWideAnalysisOff.svg`
- [ ] `/actions/projectWideAnalysisOn.svg`; also: `/expui/general/projectWideAnalysisOn.svg`
- [ ] `/actions/quickfixBulb.svg`; also: `/expui/codeInsight/quickfixBulb.svg`
- [ ] `/actions/quickfixOffBulb.svg`; also: `/expui/codeInsight/quickfixOffBulb.svg`
- [ ] `/actions/realIntentionBulb.svg`; also: `/expui/actions/realIntentionBulb.svg`
- [ ] `/actions/rebuild.svg`; also: `/expui/build/rebuild.svg`, `/icons/rebuildResource.svg`
- [ ] `/actions/refactoringBulb.svg`; also: `/expui/actions/refactoringBulb.svg`
- [ ] `/actions/reformatCode.svg`; also: `/expui/actions/reformatCode.svg`
- [ ] `/actions/replace.svg`; also: `/expui/actions/replace.svg`
- [ ] `/actions/report.svg` (14×14); also: `/expui/actions/report.svg`; sister: actions/file/report
- [ ] `/actions/rerun.svg`; also: `/expui/run/rerun.svg`, `/icons/restartResourceWithoutDebugger.svg`
- [ ] `/actions/rerunAutomatically.svg`; also: `/expui/actions/rerunAutomatically.svg`

## D03: Editor, actions and general controls (3 of 5)

- [ ] `/actions/restart.svg`; also: `/expui/run/restart.svg`, `/icons/restartResource.svg`
- [ ] `/actions/restartFrame.svg`; also: `/expui/run/restartFrame.svg`
- [ ] `/actions/runAll.svg`; also: `/expui/actions/runAll.svg`, `/tips/images/app.actions.runAll.svg`
- [ ] `/actions/shortcutFilter.svg`; also: `/expui/actions/shortcutFilter.svg`
- [ ] `/actions/showCode.svg`; also: `/actions/toggleVisibility.svg`, `/expui/actions/toggleVisibility.svg`
- [ ] `/actions/showImportStatements.svg`; also: `/expui/actions/showImportStatements.svg`
- [ ] `/actions/startMemoryProfile.svg`; also: `/expui/actions/startMemoryProfile.svg`
- [ ] `/actions/stepOutCodeBlock.svg`; also: `/expui/run/stepOutCodeBlock.svg`
- [ ] `/actions/stopAndRestart.svg`; also: `/expui/actions/restartStop.svg`
- [ ] `/actions/stopRefresh.svg`; also: `/expui/actions/stopRefresh.svg`
- [ ] `/actions/stub.svg`
- [ ] `/actions/suggestedRefactoringBulb.svg`; also: `/expui/actions/suggestedRefactoringBulb.svg`
- [ ] `/actions/syncPanels.svg`
- [ ] `/expui/actions/unshare.svg`
- [ ] `/expui/actions/viewAsImage.svg`
- [ ] `/actions/words.svg`; also: `/actions/wordsHovered.svg`, `/actions/wordsSelected.svg`, `/expui/inline/exactWords.svg`; sister: apps/words
- [ ] `/codeStyle/AddNewSectionRule.svg`
- [ ] `/expui/duplicates/sendToTheLeft.svg`
- [ ] `/expui/duplicates/sendToTheLeftGrayed.svg`
- [ ] `/expui/duplicates/sendToTheRight.svg`
- [ ] `/expui/duplicates/sendToTheRightGrayed.svg`
- [ ] `/general/addJdk.svg`
- [ ] `/general/arrowDownSmall.svg` (9×5)
- [ ] `/general/arrowLeft.svg`; also: `/general/chevron-left.svg`, `/actions/arrowCollapse.svg`, `/expui/general/chevronLeft.svg`
- [ ] `/general/arrowSplitCenterH.svg`
- [ ] `/general/arrowSplitCenterV.svg`
- [ ] `/general/buttonDropTriangle.svg` (8×4)
- [ ] `/expui/general/chevronDownLargeWhite.svg`
- [ ] `/general/debugDisabled.svg`; also: `/expui/general/debugDisabled.svg`, `/rider/general/debugDisabled.svg`, `/rider/expui/general/debugDisabled.svg`
- [ ] `/general/divider.svg` (2×19)
- [ ] `/general/drag.svg`; also: `/expui/general/drag.svg`, `/rider/general/drag.svg`, `/rider/expui/general/drag.svg`
- [ ] `/general/dropdownGutter.svg` (13×13); also: `/expui/general/dropdownGutter.svg`
- [ ] `/general/dropPlace.svg` (2×20)
- [ ] `/expui/general/editorOnly.svg`; also: `/general/layoutEditorOnly.svg`
- [ ] `/expui/general/editorPreview.svg`; also: `/general/layoutEditorPreview.svg`
- [ ] `/expui/general/editorPreviewVertical.svg`
- [ ] `/general/ellipsis.svg` (9×9)
- [ ] `/general/exclMark.svg`

## D04: Editor, actions and general controls (4 of 5)

- [ ] `/general/greenCheckmark.svg`; also: `/expui/general/greenCheckmark.svg`
- [ ] `/expui/general/groups.svg`
- [ ] `/expui/general/hashtag.svg`
- [ ] `/expui/general/indentDetected.svg`
- [ ] `/general/inlineClose.svg`; also: `/expui/inline/inlineClose.svg`, `/general/inlineCloseHover.svg`
- [ ] `/general/inspectionsMixed.svg`; also: `/expui/general/inspections/inspectionsMixed.svg`
- [ ] `/general/inspectionsOKEmpty.svg`; also: `/expui/general/inspections/inspectionsOKEmpty.svg`
- [ ] `/general/inspectionsPause.svg`; also: `/expui/general/inspections/inspectionsPause.svg`
- [ ] `/general/inspectionsTrafficOff.svg`; also: `/expui/general/inspections/inspectionsTrafficOff.svg`
- [ ] `/general/inspectionsWarningEmpty.svg`; also: `/expui/general/inspections/inspectionsWarningEmpty.svg`
- [ ] `/expui/general/keyboard.svg`; sister: devices/keyboard
- [ ] `/general/locate.svg`; also: `/expui/general/locate.svg`
- [ ] `/expui/general/lockedUltimate.svg`
- [ ] `/expui/general/menu.svg`; sister: actions/menu/menu
- [ ] `/general/modified.svg` (13×13); also: `/expui/fileTypes/modified.svg`; sister: emblems/modified
- [ ] `/general/modifiedSelected.svg` (13×13)
- [ ] `/general/moreTabs.svg`
- [ ] `/general/overridenMethod.svg`; also: `/expui/general/overriddenMethod.svg`
- [ ] `/general/overridingMethod.svg`; also: `/expui/general/overridingMethod.svg`
- [ ] `/expui/general/pinHovered.svg`
- [ ] `/expui/general/pinSelected.svg`
- [ ] `/expui/general/pinSelectedHovered.svg`
- [ ] `/expui/general/previewOnly.svg`; also: `/general/layoutPreviewOnly.svg`
- [ ] `/general/projectConfigurable.svg` (9×9); also: `/expui/general/projectConfigurable.svg`
- [ ] `/general/projectStructure.svg`; also: `/expui/general/projectStructure.svg`
- [ ] `/general/readerMode.svg`; also: `/expui/general/readerMode.svg`
- [ ] `/expui/general/refreshAuto.svg`
- [ ] `/general/runWithCoverage.svg`; also: `/expui/run/runWithCoverage.svg`
- [ ] `/expui/general/scrollDown.svg`; also: `/runConfigurations/scroll_down.svg`
- [ ] `/expui/general/scrollUp.svg`; also: `/runConfigurations/scroll_up.svg`
- [ ] `/expui/general/selectIn.svg`
- [ ] `/general/separatorH.svg`; also: `/expui/general/separatorHorizontal.svg`
- [ ] `/general/show_to_implement.svg`; also: `/general/implementingMethod.svg`, `/expui/general/showToImplement.svg`
- [ ] `/expui/general/sortBy.svg`
- [ ] `/general/tbHidden.svg`
- [ ] `/general/tbShown.svg`
- [ ] `/general/todoImportant.svg`
- [ ] `/general/todoQuestion.svg`

## D05: Editor, actions and general controls (5 of 5)

- [ ] `/general/treeHovered.svg`; also: `/expui/general/treeHovered.svg`
- [ ] `/general/treeSelected.svg`; also: `/expui/general/treeSelected.svg`
- [ ] `/expui/Godot.svg`
- [ ] `/graph/layout.svg`; also: `/general/layout.svg`, `/icons/erDiagram.svg`, `/expui/general/layout.svg`, `/expui/general/related.svg`, `/icons/newui/erDiagram.svg`, `/debugger/restoreLayout.svg`, `/expui/graph/graphLayout.svg`, `/rider/toolwindows/toolwindowProjectDiagram.svg`, `/resharper/Diagramming/DiagramProjectDependency.svg`, `/rider/expui/toolwindows/toolwindowProjectDiagram.svg`, `/resharper/expui/Diagramming/DiagramProjectDependency.svg`, `/rider/expui/toolwindows/toolwindowProjectDiagram@20x20.svg`
- [ ] `/graph/nodeSelectionMode.svg`
- [ ] `/graph/snapToGrid.svg`
- [ ] `/icons/associated.svg`; also: `/actions/moreHorizontal.svg`, `/expui/general/moreHorizontal.svg`, `/expui/general/moreHorizontal@20x20.svg`
- [ ] `/Icons/GodotDisconnected.svg`; also: `/expui/GodotDisconnected.svg`, `/icons/GodotDisconnected.svg`
- [ ] `/icons/set.svg`; also: `/json/object.svg`, `/icons/expui/set.svg`, `/icons/mongoField.svg`, `/expui/json/object.svg`, `/actions/prettyPrint.svg`, `/icons/expui/mongoField.svg`, `/toolwindows/toolWindowJsonPath.svg`, `/expui/toolwindows/toolWindowJsonPath.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/codeCell.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/codeCell.svg`, `/expui/toolwindows/toolWindowJsonPath@20x20.svg`
- [ ] `/icons/tools/mcp.svg`
- [ ] `/icons/tools/plan.svg`
- [ ] `/icons/tools/retrieveData.svg`
- [ ] `/icons/tools/skill.svg`
- [ ] `/icons/tools/switchMode.svg`
- [ ] `/icons/tools/thinking.svg`
- [ ] `/ide/pipetteRollover.svg`; also: `/ide/pipette_rollover.svg`, `/expui/image/colorPickerRollover.svg`
- [ ] `/expui/inline/newLine.svg`; also: `/actions/searchNewLine.svg`, `/actions/searchNewLineHover.svg`; sister: actions/edit/newline
- [ ] `/modules/addExcludedRoot.svg`; also: `/expui/actions/addExcludedRoot.svg`
- [ ] `/modules/split.svg`; also: `/expui/actions/split.svg`; sister: actions/vcs/split
- [ ] `/nodes/deploy.svg`; also: `/expui/actions/deploy.svg`
- [ ] `/expui/nodes/generated.svg`; also: `/actions/generatedFolder.svg`, `/expui/actions/generated.svg`, `/modules/generatedFolder.svg`
- [ ] `/nodes/read-access.svg`; also: `/actions/showReadAccess.svg`, `/expui/actions/showReadAccess.svg`
- [ ] `/nodes/undeploy.svg`; also: `/expui/actions/undeploy.svg`
- [ ] `/nodes/write-access.svg`; also: `/actions/showWriteAccess.svg`, `/expui/actions/showWriteAccess.svg`
- [ ] `/expui/run/debug.svg`; also: `/actions/startDebugger.svg`
- [ ] `/expui/run/restartDebug.svg`; also: `/actions/restartDebugger.svg`, `/icons/restartResourceWithDebugger.svg`
- [ ] `/table/pagination.svg`; also: `/expui/table/pagination.svg`
- [ ] `/toolbar/addSlot.svg`
- [ ] `/toolbar/Xcode.svg`
- [ ] `/toolbarDecorator/addBlankLine.svg`
- [ ] `/toolbarDecorator/addClass.svg`
- [ ] `/toolbarDecorator/addFolder.svg`
- [ ] `/toolbarDecorator/addIcon.svg`
- [ ] `/toolbarDecorator/addJira.svg`
- [ ] `/toolbarDecorator/addPattern.svg`
- [ ] `/toolbarDecorator/addRemoteDatasource.svg`
- [ ] `/toolbarDecorator/addYouTrack.svg`
- [ ] `/toolbarDecorator/exportSmall.svg`
- [ ] `/expui/vcs/changes.svg`; also: `/actions/listChanges.svg`

## D06: Tool windows, notifications and status (1 of 3)

- [ ] `/expui/build/completionCloud.svg`
- [ ] `/expui/build/completionLocalCache.svg`
- [ ] `/ide/dislike.svg` (20×20)
- [ ] `/ide/dislikeDimmed.svg` (20×20)
- [ ] `/ide/dislikeSelected.svg` (20×20)
- [ ] `/ide/errorPoint.svg` (6×6)
- [ ] `/ide/externalLinkArrowWhite.svg` (14×14); also: `/expui/ide/externalLinkWhite.svg`
- [ ] `/ide/feedback.svg`
- [ ] `/ide/gift.svg`; also: `/expui/ide/gift.svg`
- [ ] `/ide/grayDot.svg`; also: `/icons/localChanges.svg`, `/icons/expui/localChanges.svg`
- [ ] `/ide/hectorOff.svg`
- [ ] `/ide/hectorOn.svg`
- [ ] `/ide/hectorSyntax.svg`
- [ ] `/ide/like.svg` (20×20)
- [ ] `/ide/likeDimmed.svg` (20×20)
- [ ] `/ide/likeSelected.svg` (20×20)
- [ ] `/ide/localScope.svg`; also: `/expui/ide/localScope.svg`, `/ide/localScopeAction.svg`
- [ ] `/ide/macro/recording_1.svg`
- [ ] `/ide/macro/recording_2.svg`
- [ ] `/ide/macro/recording_3.svg`
- [ ] `/ide/macro/recording_4.svg`
- [ ] `/ide/NavBarSeparator.svg` (5×15)
- [ ] `/ide/notification/dropTriangle.svg`
- [ ] `/ide/rating1.svg` (11×11)
- [ ] `/ide/rating2.svg` (11×11)
- [ ] `/ide/rating3.svg` (11×11)
- [ ] `/ide/rating4.svg` (11×11)
- [ ] `/ide/runAnything/openRecentProject.svg`
- [ ] `/expui/ide/sharedScope.svg`
- [ ] `/ide/statusbar_arrows.svg` (7×10)

## D07: Tool windows, notifications and status (2 of 3)

- [ ] `/ide/upDown.svg`
- [ ] `/images/expui/transfer.svg`; also: `/images/transferToolWindow.svg`, `/expui/toolwindows/dataflow.svg`, `/toolwindows/toolWindowAnalyzeDataflow.svg`, `/images/expui/transfer@20x20.svg`, `/expui/toolwindows/dataflow@20x20.svg`
- [ ] `/images/expui/webServer.svg`; also: `/images/webServerToolWindow.svg`, `/expui/toolwindows/webServer.svg`, `/toolwindows/toolWindowServer.svg`, `/images/expui/webServer@20x20.svg`, `/expui/toolwindows/webServer@20x20.svg`
- [ ] `/process/progressPauseHover.svg` (14×14); also: `/expui/progress/pauseHovered.svg`, `/process/progressPauseSmallHover.svg`
- [ ] `/process/progressResumeHover.svg` (14×14); also: `/expui/progress/resumeHovered.svg`, `/process/progressResumeSmallHover.svg`
- [ ] `/process/step_1.svg`
- [ ] `/process/step_2.svg`
- [ ] `/process/step_3.svg`
- [ ] `/process/step_4.svg`
- [ ] `/process/step_5.svg`
- [ ] `/process/step_6.svg`
- [ ] `/process/step_7.svg`
- [ ] `/process/step_8.svg`
- [ ] `/process/step_mask.svg`
- [ ] `/process/step_passive.svg`
- [ ] `/process/stopHovered.svg` (14×14); also: `/process/stopSmallHovered.svg`, `/expui/progress/stopHovered.svg`
- [ ] `/scope/production.svg`; also: `/nodes/configFolder.svg`, `/expui/build/taskGroup.svg`
- [ ] `/scope/scratches.svg`; also: `/expui/fileTypes/scratches.svg`
- [ ] `/status/failedInProgress.svg`; also: `/expui/status/failedInProgress.svg`
- [ ] `/expui/toolwindows/ant.svg`; also: `/toolwindows/toolWindowAnt.svg`, `/expui/toolwindows/ant@20x20.svg`
- [ ] `/expui/toolwindows/changes.svg`; also: `/expui/toolwindows/changes@20x20.svg`
- [ ] `/expui/toolwindows/debug.svg`; also: `/toolwindows/toolWindowDebugger.svg`, `/expui/toolwindows/debug@20x20.svg`
- [ ] `/expui/toolwindows/dependencies.svg`; also: `/expui/toolwindows/dependencies@20x20.svg`
- [ ] `/toolwindows/errorEvents.svg` (13×13); same name: `/ide/notification/errorEvents.svg`
- [ ] `/expui/toolwindows/hierarchy.svg`; also: `/toolwindows/toolWindowHierarchy.svg`, `/expui/toolwindows/hierarchy@20x20.svg`
- [ ] `/toolwindows/infoEvents.svg` (13×13); same name: `/ide/notification/infoEvents.svg`
- [ ] `/expui/toolwindows/meetNewUi.svg`; also: `/expui/toolwindows/meetNewUi@20x20.svg`
- [ ] `/toolwindows/noEvents.svg` (13×13); same name: `/ide/notification/noEvents.svg`
- [ ] `/expui/toolwindows/palette.svg`; also: `/toolwindows/toolWindowPalette.svg`, `/expui/toolwindows/palette@20x20.svg`
- [ ] `/toolwindows/problemsEmpty.svg` (13×13)

## D08: Tool windows, notifications and status (3 of 3)

- [ ] `/expui/toolwindows/profilerAndroid.svg`; also: `/toolwindows/toolWindowProfilerAndroid.svg`, `/expui/toolwindows/profilerAndroid@20x20.svg`
- [ ] `/expui/toolwindows/repositories.svg`; also: `/expui/toolwindows/repositories@20x20.svg`
- [ ] `/expui/toolwindows/task.svg`; also: `/expui/toolwindows/task@20x20.svg`
- [ ] `/toolwindows/toolWindowAskAI.svg` (13×13); also: `/expui/toolwindows/toolWindowAskAI.svg`, `/rider/toolwindows/toolWindowAskAI.svg`, `/rider/expui/toolwindows/toolWindowAskAI.svg`, `/expui/toolwindows/toolWindowAskAI@20x20.svg`, `/rider/expui/toolwindows/toolWindowAskAI@20x20.svg`
- [ ] `/toolwindows/toolWindowCommander.svg` (13×13)
- [ ] `/toolwindows/toolWindowComponents.svg` (13×13); also: `/expui/toolwindows/toolWindowComponents.svg`, `/expui/toolwindows/toolWindowComponents@20x20.svg`
- [ ] `/toolwindows/toolWindowDataView.svg` (13×13); also: `/expui/toolwindows/toolWindowDataView.svg`, `/expui/toolwindows/toolWindowDataView@20x20.svg`
- [ ] `/toolwindows/toolWindowDevMode.svg` (13×13); also: `/expui/toolwindows/toolWindowDevMode.svg`, `/expui/toolwindows/toolWindowDevMode@20x20.svg`
- [ ] `/expui/toolwindows/toolWindowDuplicates.svg`; also: `/expui/toolwindows/toolWindowDuplicates@20x20.svg`
- [ ] `/toolwindows/toolWindowFavorites.svg` (13×13)
- [ ] `/toolwindows/toolWindowInspection.svg` (13×13); also: `/expui/toolwindows/toolWindowInspection.svg`, `/expui/toolwindows/toolWindowInspection@20x20.svg`
- [ ] `/toolwindows/toolWindowModuleDependencies.svg` (13×13)
- [ ] `/toolwindows/toolWindowOverflow.svg` (13×13); also: `/expui/toolwindows/toolWindowOverflow.svg`, `/expui/toolwindows/toolWindowOverflow@20x20.svg`
- [ ] `/toolwindows/toolWindowRunWithCoverage.svg` (13×13); also: `/expui/toolwindows/toolWindowRunWithCoverage.svg`, `/expui/toolwindows/toolWindowRunWithCoverage@20x20.svg`
- [ ] `/toolwindows/toolWindowUIDesigner.svg` (13×13)
- [ ] `/toolwindows/toolWindowVariableView.svg` (13×13); also: `/expui/toolwindows/toolWindowVariableView.svg`, `/expui/toolwindows/toolWindowVariableView@20x20.svg`
- [ ] `/toolwindows/warningEvents.svg` (13×13); same name: `/ide/notification/warningEvents.svg`
- [ ] `/ultimate/lockWhite.svg`
- [ ] `/ultimate/pycharmLock.svg`
- [ ] `/vcs/Unshelve.svg`; also: `/expui/vcs/unshelve.svg`, `/vcs/unshelveSilent.svg`, `/ide/outgoingChangesOn.svg`
- [ ] `/welcome/createNewProjectTab.svg` (24×24); also: `/expui/welcome/createNewProjectTab.svg`
- [ ] `/welcome/createNewProjectTabSelected.svg` (24×24)
- [ ] `/welcome/fromVCSTab.svg` (24×24); also: `/expui/welcome/fromVCSTab.svg`
- [ ] `/welcome/fromVCSTabSelected.svg` (24×24)
- [ ] `/welcome/learnTab/jetBrainsAcademy.svg`
- [ ] `/welcome/open.svg` (24×24); also: `/expui/welcome/open.svg`
- [ ] `/welcome/openSelected.svg` (24×24)
- [ ] `/welcome/recentProjects/remoteProject.svg`
- [ ] `/welcome/recentProjects/remove-hover.svg` (10×10)
- [ ] `/welcome/recentProjects/removeDisabled-hover.svg` (10×10)
- [ ] `/welcome/recentProjects/removeDisabled.svg` (10×10)

## D09: Gutter, hierarchy and code symbols (1 of 4)

- [ ] `/gutter/colors.svg` (12×12); also: `/expui/gutter/colors.svg`
- [ ] `/gutter/extAnnotation.svg` (12×12); also: `/expui/gutter/extAnnotation.svg`
- [ ] `/expui/gutter/fold.svg` (9×9)
- [ ] `/expui/gutter/foldBottom.svg` (9×9)
- [ ] `/gutter/implementedMethod.svg` (12×12); also: `/expui/gutter/implementedMethod.svg`
- [ ] `/gutter/implementingFunctionalInterface.svg` (12×12); also: `/expui/gutter/implementingFunctionalInterface.svg`
- [ ] `/gutter/implementingMethod.svg` (12×12); also: `/expui/gutter/implementingMethod.svg`
- [ ] `/gutter/java9Service.svg` (12×12)
- [ ] `/gutter/overridenMethod.svg` (12×12); also: `/expui/gutter/overridenMethod.svg`
- [ ] `/gutter/overridingMethod.svg` (12×12); also: `/expui/gutter/overridingMethod.svg`
- [ ] `/gutter/readAccess.svg` (12×12); also: `/expui/gutter/readAccess.svg`
- [ ] `/gutter/recursiveMethod.svg` (12×12); also: `/expui/gutter/recursiveMethod.svg`
- [ ] `/expui/gutter/rerun.svg` (14×14); also: `/runConfigurations/testState/run_run.svg`
- [ ] `/expui/gutter/runError.svg` (14×14); also: `/runConfigurations/testState/red2.svg`
- [ ] `/expui/gutter/runFailed.svg` (14×14); also: `/runConfigurations/testState/yellow2.svg`
- [ ] `/expui/gutter/runInQueue.svg` (14×14)
- [ ] `/expui/gutter/runSuccess.svg` (14×14); also: `/runConfigurations/testState/green2.svg`
- [ ] `/gutter/siblingInheritedMethod.svg` (12×12); also: `/expui/gutter/siblingInheritedMethod.svg`
- [ ] `/gutter/suggestedRefactoringBulb.svg` (12×12); also: `/expui/gutter/suggestedRefactoring.svg`
- [ ] `/gutter/suggestedRefactoringBulbDisabled.svg` (13×12); also: `/expui/gutter/suggestedRefactoringDisabled.svg`
- [ ] `/expui/gutter/unfold.svg` (9×9)
- [ ] `/gutter/unique.svg` (8×8)
- [ ] `/gutter/writeAccess.svg` (12×12); also: `/expui/gutter/writeAccess.svg`
- [ ] `/hierarchy/methodDefined.svg` (8×8)
- [ ] `/hierarchy/methodNotDefined.svg` (8×8)
- [ ] `/hierarchy/shouldDefineMethod.svg` (8×8)
- [ ] `/hierarchy/subtypes.svg`; also: `/expui/hierarchy/subtypes.svg`
- [ ] `/hierarchy/supertypes.svg`; also: `/expui/hierarchy/supertypes.svg`
- [ ] `/icons/aggregate.svg`; also: `/expui/nodes/attribute.svg`, `/icons/expui/aggregate.svg`, `/nodes/objectTypeAttribute.svg`
- [ ] `/icons/col.svg`; also: `/icons/column.svg`, `/nodes/dataColumn.svg`, `/icons/expui/column.svg`, `/icons/newui/column.svg`, `/expui/nodes/dataColumn.svg`
- [ ] `/icons/collation.svg`; also: `/icons/expui/collation.svg`, `/objectBrowser/sortByType.svg`, `/expui/objectBrowser/sortByType.svg`
- [ ] `/icons/list.svg`; also: `/json/array.svg`, `/expui/json/array.svg`, `/icons/expui/list.svg`; same name: `/modifiers/list.svg`; sister: actions/file/list
- [ ] `/icons/oas/openapi.svg`; also: `/icons/expui/openApi.svg`, `/webreferences/openapi.svg`, `/expui/webReferences/openApi.svg`
- [ ] `/icons/resourceRoot.svg`; also: `/nodes/templateRoot.svg`, `/icons/virtualFolder.svg`, `/expui/nodes/templateRoot.svg`, `/icons/expui/virtualFolder.svg`
- [ ] `/icons/synonym.svg`; also: `/nodes/related.svg`, `/expui/nodes/related.svg`, `/icons/expui/synonym.svg`
- [ ] `/javaee/persistenceEntity.svg`; also: `/expui/javaee/persistenceEntity.svg`
- [ ] `/javaee/webModuleGroup.svg`; also: `/expui/javaee/webModuleGroup.svg`
- [ ] `/javaee/WebServiceClient.svg`; also: `/expui/javaee/webServiceClient.svg`
- [ ] `/modifiers/arrow.svg`; sister: actions/selection/arrow
- [ ] `/modifiers/asterisk.svg`
- [ ] `/modifiers/bean.svg`
- [ ] `/modifiers/bench.svg`
- [ ] `/modifiers/blocked.svg`

## D10: Gutter, hierarchy and code symbols (2 of 4)

- [ ] `/modifiers/braces.svg`
- [ ] `/modifiers/check.svg`
- [ ] `/modifiers/client.svg`
- [ ] `/modifiers/cloud.svg`; sister: network/cloud
- [ ] `/modifiers/code.svg`
- [ ] `/modifiers/contexts.svg`; also: `/fileTypes/contextsModifier.svg`, `/expui/fileTypes/contextsModifier.svg`
- [ ] `/modifiers/cross.svg`
- [ ] `/modifiers/cup.svg`
- [ ] `/modifiers/data.svg`
- [ ] `/modifiers/db.svg`
- [ ] `/modifiers/debug.svg`; also: `/icons/greenBugOverlap.svg`, `/icons/expui/greenBugOverlap.svg`
- [ ] `/modifiers/dot.svg`
- [ ] `/modifiers/embeddable.svg`
- [ ] `/modifiers/factory.svg`
- [ ] `/modifiers/failed.svg`
- [ ] `/modifiers/flow.svg`
- [ ] `/modifiers/generated.svg`
- [ ] `/modifiers/github.svg`
- [ ] `/modifiers/goTo.svg`
- [ ] `/modifiers/group.svg`
- [ ] `/modifiers/inside.svg`
- [ ] `/modifiers/items.svg`
- [ ] `/modifiers/jetbrains.svg`
- [ ] `/modifiers/js.svg`
- [ ] `/modifiers/kotlin.svg`; also: `/icons/kotlinLayer.svg`
- [ ] `/modifiers/memory.svg`; sister: devices/memory
- [ ] `/modifiers/plug.svg`
- [ ] `/modifiers/plus.svg`
- [ ] `/modifiers/ref.svg`
- [ ] `/modifiers/replay.svg`
- [ ] `/modifiers/resources.svg`
- [ ] `/modifiers/snapshot.svg`
- [ ] `/modifiers/spring.svg`
- [ ] `/modifiers/zip.svg`
- [ ] `/modules/annotation.svg`; also: `/expui/nodes/annotationFolder.svg`; sister: actions/code/annotation
- [ ] `/modules/editFolder.svg`; also: `/expui/nodes/editFolder.svg`
- [ ] `/modules/excludeRoot.svg`; also: `/expui/nodes/excludeRoot.svg`
- [ ] `/modules/generatedTestRoot.svg`; also: `/expui/nodes/generatedTestRoot.svg`
- [ ] `/modules/sourceRootFileLayer.svg`; also: `/expui/nodes/sourceRootFileLayer.svg`
- [ ] `/modules/testRoot.svg`; also: `/expui/nodes/testRoot.svg`
- [ ] `/modules/unloadedModule.svg`; also: `/expui/nodes/unloadedModule.svg`
- [ ] `/modules/unmarkWebroot.svg`; also: `/expui/nodes/unmarkWebRoot.svg`
- [ ] `/nodes/abstractException.svg`; also: `/expui/nodes/abstractException.svg`
- [ ] `/nodes/abstractMethod.svg`; also: `/expui/nodes/methodAbstract.svg`

## D11: Gutter, hierarchy and code symbols (3 of 4)

- [ ] `/nodes/alias.svg`; also: `/expui/nodes/alias.svg`
- [ ] `/nodes/annotationtype.svg`; also: `/expui/nodes/annotation.svg`; sister: actions/code/annotation
- [ ] `/nodes/anonymousClass.svg`; also: `/expui/nodes/classAnonymous.svg`
- [ ] `/nodes/artifact.svg`; also: `/expui/nodes/artifact.svg`
- [ ] `/nodes/aspect.svg`
- [ ] `/nodes/bookmarkGroup.svg`; also: `/expui/bookmarks/bookmarksList.svg`
- [ ] `/nodes/c_plocal.svg`; also: `/nodes/packageLocal.svg`, `/expui/nodes/accessLocal.svg`
- [ ] `/nodes/compiledClassesFolder.svg`; also: `/expui/nodes/compiledClassesFolder.svg`
- [ ] `/nodes/controller.svg`; also: `/expui/nodes/controller.svg`
- [ ] `/nodes/customRegion.svg`
- [ ] `/nodes/cvs_global.svg`
- [ ] `/nodes/cvs_roots.svg`
- [ ] `/nodes/dataSchema.svg`; also: `/expui/nodes/dataSchema.svg`; same name: `/gutter/dataSchema.svg`, `/expui/gutter/dataSchema.svg`
- [ ] `/nodes/doneMark.svg`
- [ ] `/nodes/entryPoints.svg`; also: `/expui/nodes/entryPoints.svg`
- [ ] `/nodes/errorIntroduction.svg`; also: `/expui/nodes/errorIntroduction.svg`
- [ ] `/nodes/exceptionClass.svg`; also: `/expui/nodes/exception.svg`; sister: actions/uml/exception
- [ ] `/nodes/excludedFromCompile.svg`
- [ ] `/expui/nodes/excludedGenerated.svg`; also: `/modules/excludedGeneratedRoot.svg`
- [ ] `/nodes/extractedFolder.svg`; also: `/expui/nodes/extractedFolder.svg`
- [ ] `/nodes/fieldPK.svg`
- [ ] `/nodes/filePrivate.svg`
- [ ] `/expui/nodes/folderGithub.svg`
- [ ] `/expui/nodes/generatedSource.svg`; also: `/modules/generatedSourceRoot.svg`
- [ ] `/nodes/gvariable.svg`; also: `/expui/nodes/gvariable.svg`
- [ ] `/nodes/ideaModule.svg`; also: `/expui/fileTypes/ideaModule.svg`
- [ ] `/nodes/ideaProject.svg`; also: `/expui/nodes/ideaProject.svg`, `/nodes/enterpriseProject.svg`
- [ ] `/nodes/include.svg`; also: `/expui/nodes/include.svg`
- [ ] `/nodes/inspectionResults.svg`
- [ ] `/nodes/j2eeParameter.svg`; also: `/nodes/classInitializer.svg`, `/expui/nodes/classInitializer.svg`
- [ ] `/nodes/jarDirectory.svg`; also: `/expui/nodes/jarDirectory.svg`
- [ ] `/nodes/javaDocFolder.svg`; also: `/expui/nodes/javaDocFolder.svg`
- [ ] `/nodes/javaModule.svg`; also: `/expui/nodes/moduleJava.svg`, `/icons/SingleRunningContainer.svg`, `/icons/expui/singleRunningContainer.svg`, `/icons/newui/singleRunningContainer.svg`
- [ ] `/nodes/jsf/renderer.svg`
- [ ] `/nodes/junitTestMark.svg`; also: `/expui/nodes/junitTestMark.svg`, `/runConfigurations/testMark.svg`, `/expui/runConfigurations/junitTestMark.svg`
- [ ] `/nodes/lambda.svg`; also: `/expui/nodes/lambda.svg`
- [ ] `/nodes/logFolder.svg`; also: `/expui/nodes/logFolder.svg`
- [ ] `/expui/nodes/mcpServer.svg`
- [ ] `/expui/nodes/mcpServerWidget.svg`
- [ ] `/nodes/methodReference.svg`; also: `/expui/nodes/methodReference.svg`
- [ ] `/nodes/mnemonic.svg`; also: `/expui/bookmarks/mnemonic.svg`; same name: `/gutter/mnemonic.svg`, `/expui/gutter/mnemonic.svg`
- [ ] `/nodes/modelClass.svg`; also: `/expui/nodes/modelClass.svg`
- [ ] `/nodes/moduleGroup.svg`; also: `/expui/nodes/moduleGroup.svg`
- [ ] `/nodes/multipleTypeDefinitions.svg`; also: `/expui/nodes/multipleTypeDefinitions.svg`

## D12: Gutter, hierarchy and code symbols (4 of 4)

- [ ] `/nodes/nativeLibrariesFolder.svg`; also: `/expui/nodes/nativeLibrariesFolder.svg`
- [ ] `/nodes/nodePlaceholder.svg`
- [ ] `/nodes/pluginJB.svg`; also: `/expui/nodes/pluginJB.svg`
- [ ] `/nodes/ppInvalid.svg`; also: `/nodes/unknownJdk.svg`, `/expui/nodes/ppInvalid.svg`, `/rider/schemaComparison/elementUnsupported.svg`, `/rider/expui/schemaComparison/elementUnsupported.svg`
- [ ] `/nodes/private.svg`; also: `/nodes/c_private.svg`, `/expui/nodes/accessPrivate.svg`
- [ ] `/nodes/processMark.svg`; also: `/expui/nodes/processMark.svg`
- [ ] `/nodes/property.svg`; also: `/nodes/propertyRead.svg`, `/nodes/propertyWrite.svg`, `/expui/nodes/property.svg`, `/nodes/propertyReadWrite.svg`, `/nodes/propertyReadStatic.svg`, `/nodes/propertyWriteStatic.svg`, `/nodes/propertyReadWriteStatic.svg`
- [ ] `/nodes/protected.svg`; also: `/nodes/c_protected.svg`, `/expui/nodes/accessProtected.svg`
- [ ] `/nodes/public.svg`; also: `/nodes/c_public.svg`, `/expui/nodes/accessPublic.svg`
- [ ] `/nodes/record.svg`; also: `/expui/nodes/record.svg`; same name: `/modifiers/record.svg`
- [ ] `/nodes/resourceBundle.svg`; also: `/expui/nodes/resourceBundle.svg`
- [ ] `/nodes/runnableMark.svg`; also: `/expui/nodes/runnableMark.svg`
- [ ] `/nodes/rw-access.svg`
- [ ] `/nodes/servlet.svg`; also: `/expui/nodes/servlet.svg`
- [ ] `/nodes/shared.svg`; also: `/expui/nodes/shared.svg`; sister: actions/network/shared
- [ ] `/nodes/sortBySeverity.svg`; also: `/expui/nodes/sortBySeverity.svg`
- [ ] `/expui/nodes/starEmpty.svg`; also: `/nodes/notFavoriteOnHover.svg`
- [ ] `/nodes/static.svg`; also: `/expui/nodes/static.svg`; sister: actions/code/static
- [ ] `/nodes/tabAlert.svg`; also: `/expui/nodes/tabAlert.svg`
- [ ] `/nodes/tabPin.svg`
- [ ] `/nodes/target.svg`
- [ ] `/nodes/template.svg`; also: `/expui/nodes/template.svg`
- [ ] `/nodes/test.svg`; also: `/expui/nodes/test.svg`; same name: `/modifiers/test.svg`
- [ ] `/nodes/testGroup.svg`; also: `/expui/nodes/testGroup.svg`
- [ ] `/nodes/testIgnored.svg`; also: `/expui/nodes/testIgnored.svg`
- [ ] `/nodes/testSourceFolder.svg`; also: `/expui/nodes/testSourceFolder.svg`
- [ ] `/nodes/type.svg`; also: `/expui/nodes/type.svg`
- [ ] `/expui/nodes/unloadedProject.svg`
- [ ] `/nodes/upFolder.svg`; also: `/expui/nodes/upFolder.svg`
- [ ] `/nodes/upLevel.svg`; also: `/expui/nodes/upLevel.svg`
- [ ] `/nodes/warningIntroduction.svg`; also: `/expui/nodes/warningIntroduction.svg`
- [ ] `/nodes/weblistener.svg`
- [ ] `/nodes/word.svg`; also: `/expui/nodes/word.svg`; sister: apps/word
- [ ] `/objectBrowser/abbreviatePackageNames.svg`; also: `/expui/objectBrowser/abbreviatePackageNames.svg`
- [ ] `/objectBrowser/compactEmptyPackages.svg`; also: `/expui/objectBrowser/compactEmptyPackages.svg`
- [ ] `/objectBrowser/flattenModules.svg`; also: `/expui/objectBrowser/flattenModules.svg`
- [ ] `/objectBrowser/flattenPackages.svg`; also: `/expui/objectBrowser/flattenPackages.svg`
- [ ] `/objectBrowser/sortedByUsage.svg`; also: `/expui/objectBrowser/sortByUsage.svg`
- [ ] `/objectBrowser/visibilitySort.svg`; also: `/expui/objectBrowser/sortByVisibility.svg`
- [ ] `/webreferences/messageQueue.svg`; also: `/expui/webReferences/messageQueue.svg`
- [ ] `/webreferences/webSocket.svg`; also: `/expui/webReferences/webSocket.svg`
- [ ] `/xml/css_class.svg`; also: `/expui/xml/cssClass.svg`
- [ ] `/xml/html5.svg`
- [ ] `/xml/html_id.svg`; also: `/expui/xml/id.svg`

## D13: Run, debug, test and profile (1 of 3)

- [ ] `/expui/breakpoints/breakpointFieldUnsuspendentDisabled.svg` (14×14)
- [ ] `/expui/breakpoints/breakpointMethodUnsuspendentDisabled.svg` (14×14)
- [ ] `/expui/breakpoints/breakpointUnsuspendentDisabled.svg` (14×14)
- [ ] `/expui/breakpoints/conditionalInstrumentation.svg` (14×14)
- [ ] `/expui/breakpoints/loggingInstrumentation.svg` (14×14)
- [ ] `/debugger/addToWatch.svg`; also: `/expui/debugger/addToWatch.svg`
- [ ] `/debugger/attachToProcess.svg`; also: `/expui/run/attachToProcess.svg`
- [ ] `/debugger/classLevelWatch.svg`; also: `/expui/debugger/classLevelWatch.svg`
- [ ] `/debugger/db_array.svg`; also: `/expui/debugger/dbArray.svg`
- [ ] `/debugger/db_dep_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldDependent.svg`
- [ ] `/debugger/db_dep_line_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointDependent.svg`
- [ ] `/debugger/db_dep_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodDependent.svg`
- [ ] `/debugger/db_disabled_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointDisabled.svg`
- [ ] `/debugger/db_disabled_breakpoint_process.svg`
- [ ] `/debugger/db_disabled_exception_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointExceptionDisabled.svg`
- [ ] `/debugger/db_disabled_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldDisabled.svg`
- [ ] `/debugger/db_disabled_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodDisabled.svg`
- [ ] `/debugger/db_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointField.svg`
- [ ] `/debugger/db_invalid_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointInvalid.svg`
- [ ] `/debugger/db_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethod.svg`
- [ ] `/debugger/db_muted_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMuted.svg`
- [ ] `/debugger/db_muted_dep_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldMutedDependent.svg`
- [ ] `/debugger/db_muted_dep_line_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMutedDependent.svg`
- [ ] `/debugger/db_muted_dep_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodMutedDependent.svg`
- [ ] `/debugger/db_muted_disabled_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMutedDisabled.svg`
- [ ] `/debugger/db_muted_disabled_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldMutedDisabled.svg`
- [ ] `/debugger/db_muted_disabled_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodMutedDisabled.svg`
- [ ] `/debugger/db_muted_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldMuted.svg`
- [ ] `/debugger/db_muted_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodMuted.svg`
- [ ] `/debugger/db_no_suspend_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointUnsuspendent.svg`
- [ ] `/debugger/db_no_suspend_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldUnsuspendent.svg`
- [ ] `/debugger/db_no_suspend_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodUnsuspendent.svg`
- [ ] `/debugger/db_obsolete.svg` (12×12); also: `/expui/breakpoints/breakpointObsolete.svg`
- [ ] `/debugger/db_set_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpoint.svg`
- [ ] `/debugger/db_verified_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointValid.svg`
- [ ] `/debugger/db_verified_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldValid.svg`
- [ ] `/debugger/db_verified_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodValid.svg`

## D14: Run, debug, test and profile (2 of 3)

- [ ] `/debugger/db_verified_no_suspend_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointUnsuspendentValid.svg`
- [ ] `/debugger/db_verified_no_suspend_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldUnsuspendentValid.svg`
- [ ] `/debugger/db_verified_no_suspend_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodUnsuspendentValid.svg`
- [ ] `/debugger/evaluationResult.svg`; also: `/expui/debugger/evaluationResult.svg`
- [ ] `/debugger/forceRunToCursor.svg`; also: `/expui/run/forceRunToCursor.svg`
- [ ] `/debugger/forceStepInto.svg`; also: `/expui/run/forceStepInto.svg`
- [ ] `/debugger/forceStepOver.svg`; also: `/expui/run/forceStepOver.svg`
- [ ] `/debugger/frame.svg`; also: `/expui/debugger/frame.svg`
- [ ] `/debugger/freeze.svg`; also: `/expui/debugger/freeze.svg`
- [ ] `/debugger/freezeAll.svg`; also: `/expui/debugger/freezeAll.svg`
- [ ] `/expui/debugger/inspectionSeverity.svg`
- [ ] `/debugger/LambdaBreakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointLambda.svg`
- [ ] `/debugger/MultipleBreakpoints.svg` (12×12); also: `/expui/breakpoints/multipleBreakpoints.svg`
- [ ] `/debugger/multipleBreakpointsDisabled.svg` (14×14); same name: `/expui/breakpoints/multipleBreakpointsDisabled.svg`
- [ ] `/debugger/multipleBreakpointsMuted.svg` (14×14); same name: `/expui/breakpoints/multipleBreakpointsMuted.svg`
- [ ] `/debugger/muteBreakpoints.svg`; also: `/expui/run/muteBreakpoints.svg`
- [ ] `/debugger/nextStatement.svg` (12×12); also: `/expui/debugger/nextStatement.svg`
- [ ] `/debugger/promptInput.svg`; also: `/expui/debugger/promptInput.svg`
- [ ] `/debugger/promptInputHistory.svg`; also: `/expui/debugger/promptInputHistory.svg`
- [ ] `/debugger/question_badge.svg` (7×9); also: `/expui/breakpoints/questionBadge.svg`
- [ ] `/debugger/selfreference.svg`; also: `/expui/debugger/selfReference.svg`
- [ ] `/debugger/showCurrentFrame.svg`; also: `/expui/run/showCurrentFrame.svg`
- [ ] `/debugger/smartStepInto.svg`; also: `/expui/run/smartStepInto.svg`
- [ ] `/debugger/specialVar.svg`; also: `/expui/debugger/specialVar.svg`
- [ ] `/debugger/stepIntoMyCode.svg`; also: `/expui/debugger/stepIntoMyCode.svg`
- [ ] `/debugger/thaw.svg`; also: `/expui/debugger/thaw.svg`
- [ ] `/debugger/thawAll.svg`; also: `/expui/debugger/thawAll.svg`
- [ ] `/debugger/threadAtBreakpoint.svg`; also: `/expui/debugger/threadAtBreakpoint.svg`
- [ ] `/debugger/threadCurrent.svg`; also: `/expui/debugger/threadCurrent.svg`
- [ ] `/expui/debugger/threadDaemon.svg`
- [ ] `/debugger/threadFrozen.svg`; also: `/expui/debugger/threadFrozen.svg`
- [ ] `/debugger/threadGroupCurrent.svg`; also: `/expui/debugger/threadGroupCurrent.svg`
- [ ] `/debugger/threadRunning.svg`; also: `/expui/debugger/threadRunning.svg`
- [ ] `/debugger/threadStates/daemon_sign.svg`
- [ ] `/debugger/threadStates/socket.svg`
- [ ] `/expui/debugger/threadVirtual.svg`
- [ ] `/debugger/variablesTab.svg`; also: `/expui/debugger/variablesTab.svg`

## D15: Run, debug, test and profile (3 of 3)

- [ ] `/debugger/viewBreakpoints.svg`; also: `/expui/run/viewBreakpoints.svg`
- [ ] `/debugger/watchLastReturnValue.svg`; also: `/expui/debugger/watchLastReturnValue.svg`
- [ ] `/fileTypes/javaScript.svg`; also: `/expui/fileTypes/javaScript.svg`, `/icons/JavaScript_debug_configuration.svg`, `/icons/expui/javaScriptDebugConfiguration.svg`, `/org/jetbrains/kotlin/idea/icons/wizard/js.svg`, `/org/jetbrains/kotlin/idea/icons/expui/wizard/js.svg`
- [ ] `/icons/actions/debuggerSync.svg`; also: `/expui/debugger/debuggerSync.svg`
- [ ] `/icons/expui/breakpointExceptionUnsuspendent.svg` (14×14)
- [ ] `/icons/expui/breakpointExceptionUnsuspendentDisabled.svg` (14×14)
- [ ] `/icons/expui/detach.svg`; also: `/rider/debugger/detach.svg`, `/rider/expui/debugger/detach.svg`
- [ ] `/icons/expui/javaScriptRemote.svg`; also: `/icons/JavaScript_remote_debug_configuration.svg`
- [ ] `/icons/pinToTop/unpinnedItem.svg`; also: `/expui/debugger/pinToTop/unpinnedItem.svg`
- [ ] `/icons/returnValue.svg`; also: `/icons/expui/returnValue.svg`
- [ ] `/icons/expui/sourceMapDisable.svg`
- [ ] `/icons/statusNotRun.svg`; also: `/expui/run/testNotRunYet.svg`, `/runConfigurations/testNotRan.svg`
- [ ] `/icons/stream_debugger.svg`; also: `/icons/expui/traceStream.svg`
- [ ] `/icons/vagrant.svg`
- [ ] `/icons/valueMuted.svg`; also: `/icons/expui/valueMuted.svg`
- [ ] `/profiler/collapseNode.svg` (9×9); also: `/expui/profiler/collapseNode.svg`
- [ ] `/profiler/expandNode.svg` (9×9); also: `/expui/profiler/expandNode.svg`
- [ ] `/profiler/rec.svg` (12×12); also: `/expui/profiler/rec.svg`
- [ ] `/expui/run/restartFailedTests.svg`; also: `/runConfigurations/rerunFailedTests.svg`
- [ ] `/expui/run/testCustom.svg`; also: `/runConfigurations/testCustom.svg`
- [ ] `/expui/run/testFailed.svg`; also: `/runConfigurations/testFailed.svg`, `/runConfigurations/toolbarFailed.svg`
- [ ] `/expui/run/testIgnored.svg`; also: `/runConfigurations/testIgnored.svg`
- [ ] `/expui/run/testPassedIgnored.svg`; also: `/runConfigurations/testPassedIgnored.svg`, `/runConfigurations/toolbarPassedIgnored.svg`
- [ ] `/expui/run/testPaused.svg`; also: `/runConfigurations/testPaused.svg`
- [ ] `/expui/run/testSkipped.svg`; also: `/runConfigurations/testSkipped.svg`, `/runConfigurations/toolbarSkipped.svg`
- [ ] `/expui/run/testTerminated.svg`; also: `/runConfigurations/testTerminated.svg`, `/runConfigurations/toolbarTerminated.svg`
- [ ] `/expui/run/testUnknown.svg`; also: `/runConfigurations/testUnknown.svg`
- [ ] `/expui/run/widget/restart.svg`
- [ ] `/runConfigurations/compound.svg`; also: `/expui/runConfigurations/compound.svg`
- [ ] `/runConfigurations/hidePassed.svg`
- [ ] `/runConfigurations/ignoredTest.svg`; also: `/expui/runConfigurations/ignoredTest.svg`
- [ ] `/runConfigurations/multiLaunch.svg`; also: `/rider/runConfigurations/multiRun.svg`, `/expui/runConfigurations/multiLaunch.svg`, `/rider/expui/runConfigurations/multiRun.svg`
- [ ] `/runConfigurations/remote.svg`; also: `/expui/runConfigurations/applicationRemote.svg`
- [ ] `/runConfigurations/remoteDebug.svg`; also: `/expui/runConfigurations/remoteDebug.svg`
- [ ] `/runConfigurations/tomcat.svg`
- [ ] `/runConfigurations/web_app.svg`; also: `/expui/runConfigurations/webApp.svg`
- [ ] `/runConfigurations/wsl.svg`

## D16: Version control, diff and review (1 of 3)

- [ ] `/diff/applyNotConflicts.svg`; also: `/expui/diff/applyNotConflicts.svg`
- [ ] `/diff/applyNotConflictsLeft.svg`; also: `/expui/diff/applyNotConflictsLeft.svg`
- [ ] `/diff/applyNotConflictsRight.svg`; also: `/expui/diff/applyNotConflictsRight.svg`
- [ ] `/diff/arrow.svg` (12×12); sister: actions/selection/arrow
- [ ] `/diff/arrowLeftDown.svg` (12×12)
- [ ] `/diff/arrowLeftRight.svg`; also: `/expui/diff/arrowLeftRight.svg`
- [ ] `/diff/compare3LeftMiddle.svg`; also: `/expui/diff/compare3LeftMiddle.svg`
- [ ] `/diff/compare3LeftRight.svg`; also: `/expui/diff/compare3LeftRight.svg`
- [ ] `/diff/compare3MiddleRight.svg`; also: `/expui/diff/compare3MiddleRight.svg`
- [ ] `/diff/compare4LeftBottom.svg`; also: `/expui/diff/compare4LeftBottom.svg`
- [ ] `/diff/compare4LeftMiddle.svg`; also: `/expui/diff/compare4LeftMiddle.svg`
- [ ] `/diff/compare4LeftRight.svg`; also: `/expui/diff/compare4LeftRight.svg`
- [ ] `/diff/compare4MiddleBottom.svg`; also: `/expui/diff/compare4MiddleBottom.svg`
- [ ] `/diff/compare4MiddleRight.svg`; also: `/expui/diff/compare4MiddleRight.svg`
- [ ] `/diff/compare4RightBottom.svg`; also: `/expui/diff/compare4RightBottom.svg`
- [ ] `/diff/gutterCheckBox.svg` (12×12)
- [ ] `/diff/gutterCheckBoxIndeterminate.svg` (12×12)
- [ ] `/diff/gutterCheckBoxSelected.svg` (12×12)
- [ ] `/diff/magicResolve.svg` (12×12)
- [ ] `/diff/magicResolveToolbar.svg`; also: `/expui/diff/magicResolveToolbar.svg`
- [ ] `/expui/diff/unified.svg`
- [ ] `/icons/addEmoji.svg`; also: `/icons/expui/addEmoji.svg`
- [ ] `/icons/addEmojiHovered.svg`
- [ ] `/icons/AmendInline.svg`
- [ ] `/icons/AzureDevOps.svg`
- [ ] `/icons/AzureDevOpsToolWindow.svg`; also: `/icons/AzureDevOpsToolWindow@20x20.svg`
- [ ] `/icons/AzureDevOpsWarning.svg`
- [ ] `/icons/comment.svg`; also: `/icons/expui/comment.svg`, `/icons/review/commentUnresolved.svg`; sister: actions/comment/comment
- [ ] `/icons/CommitInline.svg`
- [ ] `/icons/Common.svg`

## D17: Version control, diff and review (2 of 3)

- [ ] `/icons/conflictc.svg`
- [ ] `/icons/conflictcp.svg`
- [ ] `/icons/conflictct.svg`
- [ ] `/icons/conflictctp.svg`
- [ ] `/icons/conflictp.svg`
- [ ] `/icons/conflictt.svg`
- [ ] `/icons/conflicttp.svg`
- [ ] `/icons/deleteHovered.svg`
- [ ] `/icons/incoming.svg`
- [ ] `/icons/incomingLayer.svg`
- [ ] `/icons/incomingOutgoing.svg`
- [ ] `/icons/incomingOutgoingLayer.svg`
- [ ] `/icons/Integrated.svg`
- [ ] `/icons/MarkAsMerged.svg`
- [ ] `/icons/MarkAsNotMerged.svg`
- [ ] `/icons/new/incomingUpdate.svg`
- [ ] `/icons/new/outgoingPush.svg`
- [ ] `/icons/new/resolveContinue.svg`
- [ ] `/icons/new/skipCommit.svg`
- [ ] `/icons/Notintegrated.svg`
- [ ] `/icons/outgoing.svg`
- [ ] `/icons/outgoingLayer.svg`
- [ ] `/icons/perforceP4.svg`
- [ ] `/icons/previewDetailsLeft.svg`
- [ ] `/icons/process/dots_1.svg`
- [ ] `/icons/process/dots_2.svg`
- [ ] `/icons/process/dots_3.svg`
- [ ] `/icons/process/dots_4.svg`
- [ ] `/icons/process/dots_5.svg`
- [ ] `/icons/pullRequestClosed.svg`; also: `/icons/expui/pullRequestClosed.svg`
- [ ] `/icons/pullRequestOpen.svg`; also: `/icons/expui/pullRequestOpen.svg`

## D18: Version control, diff and review (3 of 3)

- [ ] `/icons/review/commentHovered.svg`
- [ ] `/icons/review/commentReadMany.svg`
- [ ] `/icons/review/commentUnread.svg`; also: `/icons/expui/review/commentUnread.svg`
- [ ] `/icons/review/commentUnreadMany.svg`
- [ ] `/icons/review/fileUnread.svg`; also: `/icons/expui/review/fileUnread.svg`
- [ ] `/icons/review/nonMergeable.svg`
- [ ] `/icons/send.svg`
- [ ] `/icons/sendHovered.svg`
- [ ] `/icons/signed.svg`
- [ ] `/icons/UndoIntegrateToBranch.svg`
- [ ] `/icons/verified.svg`
- [ ] `/icons/worktree.svg`; also: `/icons/expui/worktree.svg`
- [ ] `/org/jetbrains/plugins/github/githubWarning.svg`
- [ ] `/org/jetbrains/plugins/github/issueClosed.svg`
- [ ] `/org/jetbrains/plugins/github/issueOpened.svg`
- [ ] `/org/jetbrains/plugins/github/localBranch.svg`
- [ ] `/org/jetbrains/plugins/github/pullRequestMerged.svg`; also: `/org/jetbrains/plugins/github/expui/pullRequestMerged.svg`
- [ ] `/org/jetbrains/plugins/github/review.svg`
- [ ] `/org/jetbrains/plugins/github/reviewAccepted.svg`
- [ ] `/org/jetbrains/plugins/github/reviewRejected.svg`
- [ ] `/org/jetbrains/plugins/github/timeline.svg`
- [ ] `/org/jetbrains/plugins/gitlab/gitLabToolWindow.svg` (13×13); also: `/org/jetbrains/plugins/gitlab/expui/gitLabToolWindow.svg`, `/org/jetbrains/plugins/gitlab/expui/gitLabToolWindow@20x20.svg`
- [ ] `/org/jetbrains/plugins/gitlab/gitLabWarning.svg`
- [ ] `/expui/vcs/abort.svg`
- [ ] `/vcs/arrow_left.svg`; also: `/expui/vcs/arrowLeft.svg`
- [ ] `/vcs/equal.svg`
- [ ] `/vcs/fromVCSDialog.svg` (24×24)
- [ ] `/vcs/ignore_file.svg`; also: `/expui/fileTypes/ignored.svg`
- [ ] `/vcs/not_equal.svg`
- [ ] `/vcs/patch_applied.svg`; also: `/expui/vcs/patchApplied.svg`
- [ ] `/vcs/ShowUnversionedFiles.svg`; also: `/expui/vcs/showUnversionedFiles.svg`

## D19: File types and languages (1 of 2)

- [ ] `/fileTypes/addAny.svg`; also: `/expui/fileTypes/addAny.svg`
- [ ] `/fileTypes/as.svg`; also: `/expui/fileTypes/actionScript.svg`
- [ ] `/fileTypes/aspectj.svg`; also: `/expui/fileTypes/aspectJ.svg`
- [ ] `/expui/fileTypes/bazel.svg`
- [ ] `/fileTypes/contexts.svg`; also: `/expui/fileTypes/contexts.svg`
- [ ] `/expui/fileTypes/cpp.svg`; also: `/icons/fileTypes/cpp.svg`, `/icons/expui/fileTypes/cpp.svg`
- [ ] `/fileTypes/css.svg`; also: `/expui/fileTypes/css.svg`; sister: mime/css
- [ ] `/expui/fileTypes/csv.svg`
- [ ] `/fileTypes/diagram.svg`; also: `/expui/fileTypes/diagram.svg`
- [ ] `/expui/fileTypes/font.svg`
- [ ] `/expui/fileTypes/gitignore.svg`
- [ ] `/expui/fileTypes/graphql.svg`
- [ ] `/expui/fileTypes/groovy.svg`; also: `/icons/groovy/groovyFile.svg`, `/icons/groovy/groovy_16x16.svg`, `/icons/groovy/newui/groovy.svg`, `/icons/groovy/groovy_outsideSources.svg`
- [ ] `/fileTypes/hprof.svg`; also: `/expui/fileTypes/hprof.svg`
- [ ] `/fileTypes/htaccess.svg`
- [ ] `/fileTypes/http.svg`; also: `/expui/fileTypes/http.svg`
- [ ] `/fileTypes/i18n.svg`; also: `/expui/fileTypes/i18n.svg`
- [ ] `/fileTypes/idl.svg`; also: `/expui/fileTypes/idl.svg`
- [ ] `/fileTypes/java.svg`; also: `/expui/fileTypes/java.svg`, `/fileTypes/javaOutsideSource.svg`
- [ ] `/fileTypes/jfr.svg`; also: `/expui/fileTypes/jfr.svg`
- [ ] `/fileTypes/jsonSchema.svg`; also: `/expui/fileTypes/jsonSchema.svg`
- [ ] `/fileTypes/jsp.svg`; also: `/expui/fileTypes/jsp.svg`
- [ ] `/fileTypes/jspx.svg`; also: `/icons/fileTypes/jsx.svg`, `/expui/fileTypes/jspx.svg`, `/icons/expui/fileTypes/jsx.svg`
- [ ] `/fileTypes/jupyter.svg`; also: `/expui/fileTypes/jupyter.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/jupyter.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/jupyter.svg`
- [ ] `/fileTypes/microsoftWindows.svg`; also: `/rider/runConfigurations/uwp.svg`, `/expui/fileTypes/microsoftWindows.svg`, `/rider/expui/runConfigurations/uwp.svg`
- [ ] `/expui/fileTypes/perl.svg`
- [ ] `/fileTypes/regexp.svg`; also: `/expui/fileTypes/regexp.svg`
- [ ] `/expui/fileTypes/rst.svg`
- [ ] `/expui/fileTypes/swiftLang.svg`
- [ ] `/expui/fileTypes/terraform.svg`
- [ ] `/expui/fileTypes/typeScript.svg`; also: `/icons/fileTypes/TypeScriptFile.svg`, `/icons/expui/fileTypes/typeScript.svg`

## D20: File types and languages (2 of 2)

- [ ] `/fileTypes/wsdlFile.svg`; also: `/expui/fileTypes/wsdl.svg`
- [ ] `/fileTypes/xsdFile.svg`; also: `/expui/fileTypes/xsd.svg`
- [ ] `/fileTypes/yaml.svg`; also: `/expui/fileTypes/yaml.svg`, `/images/intellij/python/community/impl/conda/common/expui/yaml.svg`
- [ ] `/icons/cuda.svg`; also: `/icons/expui/cuda.svg`, `/icons/fileTypes/cu.svg`, `/icons/expui/fileTypes/cu.svg`
- [ ] `/icons/fileTypes/asm.svg`; also: `/icons/expui/fileTypes/asm.svg`
- [ ] `/icons/fileTypes/cassandraFileType.svg`; also: `/icons/expui/fileTypes/cassandraFileType.svg`
- [ ] `/icons/fileTypes/cuh.svg`; also: `/icons/expui/fileTypes/cuh.svg`
- [ ] `/icons/fileTypes/eslint.svg`; also: `/icons/expui/fileTypes/eslint.svg`
- [ ] `/icons/fileTypes/hiveFileType.svg`; also: `/icons/expui/fileTypes/hiveFileType.svg`
- [ ] `/icons/fileTypes/jsHint.svg`; also: `/icons/expui/fileTypes/jsHint.svg`
- [ ] `/icons/fileTypes/jsTestFile.svg`; also: `/icons/expui/fileTypes/jsTest.svg`
- [ ] `/icons/expui/fileTypes/jsxTest.svg`; also: `/icons/fileTypes/jsx_test_file.svg`
- [ ] `/icons/fileTypes/m.svg`; also: `/icons/expui/fileTypes/m.svg`
- [ ] `/icons/expui/fileTypes/prettier.svg`
- [ ] `/icons/fileTypes/redisFileType.svg`; also: `/icons/expui/fileTypes/redisFileType.svg`
- [ ] `/icons/fileTypes/stylelint.svg`; also: `/icons/expui/fileTypes/stylelint.svg`
- [ ] `/icons/expui/fileTypes/tsTest.svg`; also: `/icons/fileTypes/TypeScriptTest.svg`
- [ ] `/icons/fileTypes/TSX.svg`; also: `/icons/expui/fileTypes/tsx.svg`
- [ ] `/icons/fileTypes/TsxTest.svg`; also: `/icons/expui/fileTypes/tsxTest.svg`
- [ ] `/icons/go.svg`; also: `/language/go.svg`, `/icons/expui/go.svg`
- [ ] `/icons/gradle.svg`; also: `/icons/gradleFile.svg`, `/icons/expui/gradle.svg`, `/expui/fileTypes/gradle.svg`, `/icons/toolWindowGradle.svg`, `/icons/expui/gradle@20x20.svg`
- [ ] `/icons/jest/jest.svg`; also: `/icons/expui/jest/jest.svg`, `/icons/fileTypes/jestSnapshot.svg`
- [ ] `/icons/MarkdownPlugin.svg`; also: `/icons/expui/markdown.svg`, `/expui/fileTypes/markdown.svg`
- [ ] `/icons/rustMod.svg`; also: `/language/rust.svg`, `/icons/rustFile.svg`, `/icons/rustMain.svg`, `/icons/expui/rustFile.svg`
- [ ] `/icons/toml-file.svg`; also: `/icons/newui/toml.svg`, `/expui/fileTypes/toml.svg`
- [ ] `/icons/vue.svg`; also: `/expui/fileTypes/vue.svg`
- [ ] `/language/kotlin.svg`; also: `/org/jetbrains/kotlin/idea/icons/kotlin.svg`, `/org/jetbrains/kotlin/idea/icons/kotlin_file.svg`, `/org/jetbrains/kotlin/idea/icons/expui/kotlin.svg`, `/org/jetbrains/kotlin/idea/icons/kotlin_launch_configuration.svg`
- [ ] `/language/php.svg`; also: `/expui/language/php.svg`
- [ ] `/language/python.svg`; also: `/icons/com/jetbrains/python/parser/pythonFile.svg`, `/icons/com/jetbrains/python/parser/expui/python.svg`
- [ ] `/language/ruby.svg`
- [ ] `/language/scala.svg`; also: `/expui/language/scala.svg`

## D21: Code With Me

- [ ] `/codeWithMe/cwmAccessDotOff.svg` (12×16)
- [ ] `/codeWithMe/cwmAccessDotOn.svg` (12×16)
- [ ] `/codeWithMe/cwmAccessOff.svg`
- [ ] `/codeWithMe/cwmAccessOn.svg`
- [ ] `/codeWithMe/cwmCamAvatarOff.svg` (11×11); also: `/expui/codeWithMe/cwmCamAvatarOff.svg`
- [ ] `/codeWithMe/cwmCamAvatarOn.svg` (11×11); also: `/expui/codeWithMe/cwmCamAvatarOn.svg`
- [ ] `/codeWithMe/cwmCamOff.svg`; also: `/expui/codeWithMe/cwmCamOff.svg`
- [ ] `/codeWithMe/cwmCamOn.svg`; also: `/expui/codeWithMe/cwmCamOn.svg`
- [ ] `/codeWithMe/cwmDisableCall.svg`; also: `/expui/codeWithMe/cwmDisableCall.svg`
- [ ] `/codeWithMe/cwmFollow.svg`
- [ ] `/codeWithMe/cwmFollowMe.svg`
- [ ] `/codeWithMe/cwmForceFollowMe.svg`
- [ ] `/codeWithMe/cwmFullSync.svg`
- [ ] `/codeWithMe/cwmIconModificator.svg` (17×17); also: `/expui/codeWithMe/cwmIconModificator.svg`, `/expui/codeWithMe/cwmIconModificator@20x20.svg`
- [ ] `/codeWithMe/cwmIconModificatorMenu.svg`; also: `/expui/codeWithMe/cwmIconModificatorMenu.svg`
- [ ] `/codeWithMe/cwmInvite.svg`; also: `/expui/codeWithMe/cwmInvite.svg`
- [ ] `/codeWithMe/cwmJoin.svg`
- [ ] `/codeWithMe/cwmJump.svg`
- [ ] `/codeWithMe/cwmKick.svg`
- [ ] `/codeWithMe/cwmLeaveCall.svg`
- [ ] `/codeWithMe/cwmLogoToolbar.svg`
- [ ] `/codeWithMe/cwmMicAvatarOff.svg` (11×11); also: `/expui/codeWithMe/cwmMicAvatarOff.svg`
- [ ] `/codeWithMe/cwmMicAvatarOn.svg` (11×11); also: `/expui/codeWithMe/cwmMicAvatarOn.svg`
- [ ] `/codeWithMe/cwmMicOff.svg`; also: `/expui/codeWithMe/cwmMicOff.svg`
- [ ] `/codeWithMe/cwmPermissionEdit.svg`; also: `/expui/codeWithMe/cwmPermissionEdit.svg`
- [ ] `/codeWithMe/cwmPermissionFull.svg`; also: `/expui/codeWithMe/cwmPermissionFull.svg`
- [ ] `/codeWithMe/cwmPermissionsDenied.svg`; also: `/expui/codeWithMe/cwmPermissionsDenied.svg`
- [ ] `/codeWithMe/cwmPermissionsGranted.svg`; also: `/expui/codeWithMe/cwmPermissionsGranted.svg`
- [ ] `/codeWithMe/cwmPermissionView.svg`; also: `/expui/codeWithMe/cwmPermissionView.svg`
- [ ] `/codeWithMe/cwmScreenInBrowserOff.svg`; also: `/expui/codeWithMe/cwmScreenInBrowserOff.svg`
- [ ] `/codeWithMe/cwmScreenInBrowserOn.svg`; also: `/expui/codeWithMe/cwmScreenInBrowserOn.svg`
- [ ] `/codeWithMe/cwmScreenOff.svg`; also: `/expui/codeWithMe/cwmScreenOff.svg`
- [ ] `/codeWithMe/cwmShared.svg`; also: `/expui/codeWithMe/cwmShare.svg`
- [ ] `/expui/codeWithMe/cwmSharingAvatarOn.svg` (11×11)
- [ ] `/codeWithMe/cwmVerified.svg` (14×14); also: `/expui/codeWithMe/cwmVerified.svg`
- [ ] `/CodeWithMeProduct_20.svg` (20×20)
- [ ] `/icons/collectionKey.svg`; also: `/icons/dataStructureKey.svg`, `/codeWithMe/cwmPermissions.svg`, `/icons/expui/collectionKey.svg`, `/icons/expui/dataStructureKey.svg`, `/expui/codeWithMe/cwmPermissions.svg`

## D22: Databases (1 of 4)

- [ ] `/icons/access_method.svg`; also: `/icons/expui/accessMethod.svg`
- [ ] `/icons/adapter_script.svg`; also: `/icons/expui/adapterScript.svg`
- [ ] `/icons/add-hover.svg` (10×10)
- [ ] `/icons/expui/assembly.svg`
- [ ] `/icons/audioToAudioBlue.svg`
- [ ] `/icons/body.svg`; also: `/icons/expui/body.svg`
- [ ] `/icons/cellDownload.svg`
- [ ] `/icons/checkConstraint.svg`; also: `/icons/expui/checkConstraint.svg`; sister: actions/table/check-constraint
- [ ] `/icons/class_instance.svg`; also: `/icons/expui/classInstance.svg`
- [ ] `/icons/expui/clearOutputs.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/clearOutputs.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/clearOutputs.svg`
- [ ] `/icons/colBlueKey.svg`; also: `/icons/expui/columnBlueKey.svg`
- [ ] `/icons/colBlueKeyDot.svg`; also: `/icons/expui/columnBlueKeyDot.svg`
- [ ] `/icons/colBlueKeyDotIndex.svg`; also: `/icons/expui/columnBlueKeyDotIndex.svg`
- [ ] `/icons/colBlueKeyIndex.svg`; also: `/icons/expui/columnBlueKeyIndex.svg`
- [ ] `/icons/colDot.svg`; also: `/icons/expui/columnDot.svg`
- [ ] `/icons/colDotIndex.svg`; also: `/icons/expui/columnDotIndex.svg`
- [ ] `/icons/colGoldBlueKey.svg`; also: `/icons/expui/columnGoldBlueKey.svg`
- [ ] `/icons/colGoldBlueKeyDot.svg`; also: `/icons/expui/columnGoldBlueKeyDot.svg`
- [ ] `/icons/colGoldBlueKeyDotIndex.svg`; also: `/icons/expui/columnGoldBlueKeyDotIndex.svg`
- [ ] `/icons/colGoldBlueKeyIndex.svg`; also: `/icons/expui/columnGoldBlueKeyIndex.svg`
- [ ] `/icons/colGoldKey.svg`; also: `/icons/expui/columnGoldKey.svg`
- [ ] `/icons/colGoldKeyDot.svg`; also: `/icons/expui/columnGoldKeyDot.svg`
- [ ] `/icons/colGoldKeyDotIndex.svg`; also: `/icons/expui/columnGoldKeyDotIndex.svg`
- [ ] `/icons/colGoldKeyIndex.svg`; also: `/icons/expui/columnGoldKeyIndex.svg`
- [ ] `/icons/colGreyKey.svg`; also: `/icons/expui/columnGreyKey.svg`
- [ ] `/icons/colIndex.svg`; also: `/icons/expui/columnIndex.svg`
- [ ] `/icons/collection.svg`; also: `/icons/expui/collection.svg`
- [ ] `/icons/collectionType.svg`; also: `/icons/expui/collectionType.svg`
- [ ] `/icons/columnFilter.svg`; also: `/icons/expui/columnFilter.svg`
- [ ] `/icons/connector.svg`; also: `/icons/expui/connector.svg`
- [ ] `/icons/consoleShowPlan.svg`; also: `/icons/expui/consoleShowPlan.svg`
- [ ] `/icons/databaseExternal.svg`; also: `/icons/expui/databaseExternal.svg`
- [ ] `/icons/databaseLink.svg`; also: `/icons/foreign_server.svg`, `/icons/expui/databaseLink.svg`, `/icons/expui/foreignServer.svg`
- [ ] `/icons/databaseObjGroup.svg`; also: `/icons/expui/databaseObjectsGroup.svg`
- [ ] `/icons/dataFile.svg`; also: `/icons/expui/dataFile.svg`
- [ ] `/icons/datagrip.svg`
- [ ] `/icons/dataShare.svg`; also: `/icons/expui/dataShare.svg`
- [ ] `/icons/dataStructure.svg`; also: `/icons/expui/dataStructure.svg`
- [ ] `/icons/dbmsBlue.svg`
- [ ] `/icons/expui/dbmsOutput.svg`
- [ ] `/icons/ddlDataSourceOverlay.svg`; also: `/icons/expui/ddlDataSourceOverlay.svg`
- [ ] `/icons/ddlDbms.svg`; also: `/icons/expui/ddlDbms.svg`

## D23: Databases (2 of 4)

- [ ] `/icons/defaultConstraint.svg`; also: `/icons/expui/defaultConstraint.svg`
- [ ] `/icons/driverBlue1.svg`
- [ ] `/icons/driverBlue2.svg`
- [ ] `/icons/driverBlue3.svg`
- [ ] `/icons/driverBlue4.svg`
- [ ] `/icons/driverGreen1.svg`
- [ ] `/icons/driverGreen2.svg`
- [ ] `/icons/driverGreen3.svg`
- [ ] `/icons/driverGreen4.svg`
- [ ] `/icons/driverPink1.svg`
- [ ] `/icons/driverPink2.svg`
- [ ] `/icons/driverPink3.svg`
- [ ] `/icons/driverPink4.svg`
- [ ] `/icons/driverRed1.svg`
- [ ] `/icons/driverRed2.svg`
- [ ] `/icons/driverRed3.svg`
- [ ] `/icons/driverRed4.svg`
- [ ] `/icons/editData.svg`; also: `/icons/expui/editData.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/importDataCell.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/importDataCell.svg`
- [ ] `/icons/editorOutput.svg`; also: `/icons/expui/editorOutput.svg`
- [ ] `/icons/extension.svg`; also: `/icons/expui/extension.svg`
- [ ] `/icons/expui/externalSchema.svg`; also: `/icons/external_schema_object.svg`
- [ ] `/icons/fileFormat.svg`; also: `/icons/expui/fileFormat.svg`
- [ ] `/icons/expui/folderTemplate.svg`
- [ ] `/icons/foreign_datawrapper.svg`; also: `/icons/expui/foreignDatawrapper.svg`
- [ ] `/icons/foreign_table.svg`; also: `/icons/expui/foreignTable.svg`
- [ ] `/icons/expui/foreignPartionTable.svg`
- [ ] `/icons/functionExternal.svg`; also: `/icons/expui/functionExternal.svg`
- [ ] `/icons/functionRun.svg`; also: `/icons/expui/functionRun.svg`
- [ ] `/icons/funnel-gray.svg`; also: `/icons/funnel-hover.svg`, `/icons/funnel-selected.svg`, `/icons/expui/funnelRegular.svg`
- [ ] `/icons/fx.svg`
- [ ] `/icons/goldKeyAlt.svg`; also: `/icons/expui/greyKey.svg`
- [ ] `/icons/expui/goToTable.svg`
- [ ] `/icons/hashCluster.svg`; also: `/icons/expui/hashCluster.svg`
- [ ] `/icons/hashTable.svg`; also: `/icons/expui/hashTable.svg`
- [ ] `/icons/hashTableKey.svg`; also: `/icons/expui/hashTableKey.svg`
- [ ] `/icons/index.svg`; also: `/icons/expui/index.svg`
- [ ] `/icons/indexCluster.svg`; also: `/icons/expui/indexCluster.svg`
- [ ] `/icons/indexFun.svg`; also: `/icons/expui/indexFun.svg`
- [ ] `/icons/indexUnique.svg`; also: `/icons/expui/indexUnique.svg`
- [ ] `/icons/indexUniqueFun.svg`; also: `/icons/expui/indexFunUnique.svg`
- [ ] `/icons/jsonDocument.svg`; also: `/icons/expui/jsonDocument.svg`
- [ ] `/icons/jsonDocumentKey.svg`; also: `/icons/expui/jsonDocumentKey.svg`

## D24: Databases (3 of 4)

- [ ] `/icons/level1.svg` (12×16)
- [ ] `/icons/level1_declared.svg`; also: `/icons/expui/levelOneDeclared.svg`
- [ ] `/icons/level1_details.svg`; also: `/icons/expui/levelOneDetails.svg`
- [ ] `/icons/level1_inherited.svg`; also: `/icons/expui/levelOneInherited.svg`
- [ ] `/icons/level2.svg` (12×16)
- [ ] `/icons/level2_declared.svg`; also: `/icons/expui/levelTwoDeclared.svg`
- [ ] `/icons/level2_details.svg`; also: `/icons/expui/levelTwoDetails.svg`
- [ ] `/icons/level2_inherited.svg`; also: `/icons/expui/levelTwoInherited.svg`
- [ ] `/icons/level3.svg` (12×16)
- [ ] `/icons/level3_declared.svg`; also: `/icons/expui/levelThreeDeclared.svg`
- [ ] `/icons/level3_details.svg`; also: `/icons/expui/levelThreeDetails.svg`
- [ ] `/icons/level3_inherited.svg`; also: `/icons/expui/levelThreeInherited.svg`
- [ ] `/icons/levelAuto.svg`; also: `/icons/expui/levelAuto.svg`
- [ ] `/icons/levelAutoInherited.svg`; also: `/icons/expui/levelAutoInherited.svg`
- [ ] `/icons/levelZeroDetails.svg`
- [ ] `/icons/listKey.svg`; also: `/icons/expui/listKey.svg`
- [ ] `/icons/lockUltimate.svg`; also: `/icons/expui/lockUltimate.svg`
- [ ] `/icons/expui/logOverlap.svg`
- [ ] `/icons/macro.svg`; also: `/icons/expui/macro.svg`
- [ ] `/icons/manageDataSources.svg`; also: `/icons/expui/manageDataSources.svg`
- [ ] `/icons/materializedLog.svg`; also: `/icons/expui/materializedLog.svg`
- [ ] `/icons/materializedView.svg`; also: `/icons/expui/materializedView.svg`
- [ ] `/icons/mongoFieldGoldKey.svg`; also: `/icons/expui/mongoFieldGoldKey.svg`
- [ ] `/icons/expui/objectTypeAttribute.svg`
- [ ] `/icons/operator.svg`; also: `/icons/expui/operator.svg`
- [ ] `/icons/operatorClass.svg`; also: `/icons/expui/operatorClass.svg`
- [ ] `/icons/operatorFamily.svg`; also: `/icons/expui/operatorFamily.svg`
- [ ] `/icons/expui/partionTable.svg`
- [ ] `/icons/partition.svg`; also: `/icons/expui/partition.svg`
- [ ] `/icons/expui/postgresCast.svg`
- [ ] `/icons/previewChanges.svg`; also: `/icons/expui/previewChanges.svg`
- [ ] `/icons/procedure.svg`; also: `/icons/expui/procedure.svg`, `/icons/codeAssistantPropertyOptional.svg`, `/icons/expui/codeAssistantPropertyOptional.svg`
- [ ] `/icons/procedureRun.svg`; also: `/icons/expui/procedureRun.svg`
- [ ] `/icons/procGroup.svg`; also: `/icons/expui/procedureGroup.svg`
- [ ] `/icons/projection.svg`; also: `/icons/expui/projection.svg`
- [ ] `/icons/refreshMaterializedView.svg`; also: `/icons/expui/refreshMaterializedView.svg`
- [ ] `/icons/remoteChanges.svg`; also: `/icons/expui/cloudService.svg`, `/icons/expui/remoteChanges.svg`
- [ ] `/icons/role.svg`; also: `/icons/expui/role.svg`, `/icons/newui/role.svg`
- [ ] `/icons/expui/roleWarehouseSwitcher.svg`
- [ ] `/icons/routine.svg`; also: `/icons/expui/routine.svg`
- [ ] `/icons/runDatabaseScript.svg`; also: `/icons/expui/runDatabaseScript.svg`
- [ ] `/icons/runHistoryBlue.svg`

## D25: Databases (4 of 4)

- [ ] `/icons/scheduledEvent.svg`; also: `/icons/expui/scheduledEvent.svg`
- [ ] `/icons/scripting_script.svg`; also: `/icons/expui/scriptingScript.svg`
- [ ] `/icons/sequence.svg`; also: `/icons/expui/sequence.svg`
- [ ] `/icons/serverObjGroup.svg`; also: `/icons/expui/serverObjectsGroup.svg`
- [ ] `/icons/setKey.svg`; also: `/icons/expui/setKey.svg`
- [ ] `/icons/shieldBlue.svg`
- [ ] `/icons/singleRecordView.svg`; also: `/icons/expui/singleRecordView.svg`
- [ ] `/icons/sortedSet.svg`; also: `/icons/expui/sortedSet.svg`
- [ ] `/icons/sortedSetKey.svg`; also: `/icons/expui/sortedSetKey.svg`
- [ ] `/icons/sortHistory.svg`; also: `/icons/expui/sortHistory.svg`
- [ ] `/icons/sqlDmlStatement.svg`; also: `/icons/expui/SQLDMLStatement.svg`
- [ ] `/icons/expui/sqlFolder.svg`
- [ ] `/icons/sqlGroupByType.svg`; also: `/icons/expui/SQLGroupByType.svg`
- [ ] `/icons/sqlOtherStatement.svg`; also: `/icons/expui/SQLOtherStatement.svg`
- [ ] `/icons/expui/sqlScript.svg`
- [ ] `/icons/sqlSelectStatement.svg`; also: `/icons/expui/SQLSelectStatement.svg`
- [ ] `/icons/statisticsPanel.svg`; also: `/icons/expui/statisticsPanel.svg`
- [ ] `/icons/stream.svg`; also: `/icons/expui/stream.svg`
- [ ] `/icons/streamKey.svg`; also: `/icons/expui/streamKey.svg`
- [ ] `/icons/string.svg`; also: `/icons/expui/string.svg`, `/icons/editor_actions/leftAlign.svg`, `/icons/expui/editorActions/leftAlign.svg`
- [ ] `/icons/stringKey.svg`; also: `/icons/expui/stringKey.svg`
- [ ] `/icons/submitDB.svg`; also: `/icons/expui/submitDB.svg`
- [ ] `/icons/suspendScaled.svg`
- [ ] `/icons/tableHeatmap.svg`; also: `/icons/expui/tableHeatmap.svg`
- [ ] `/icons/tableMapping.svg`; also: `/icons/expui/tableMapping.svg`
- [ ] `/icons/tablespace.svg`; also: `/icons/expui/tablespace.svg`
- [ ] `/icons/textAutoGenerate.svg`; also: `/icons/expui/textAutoGenerate.svg`
- [ ] `/icons/toolWindowConsole.svg` (13×13); also: `/icons/expui/toolWindowConsole.svg`, `/icons/expui/toolWindowConsole@20x20.svg`
- [ ] `/icons/expui/toolWindowDatabaseOutput.svg`; also: `/icons/expui/toolWindowDatabaseOutput@20x20.svg`
- [ ] `/icons/toolWindowFiles.svg` (13×13)
- [ ] `/icons/toolWindowSQLGenerator.svg` (13×13); also: `/icons/expui/toolWindowSQLGenerator.svg`, `/icons/expui/toolWindowSQLGenerator@20x20.svg`
- [ ] `/icons/trigger.svg`; also: `/icons/expui/trigger.svg`
- [ ] `/icons/tSQLt.svg`
- [ ] `/icons/udf_script.svg`; also: `/icons/expui/UDFScript.svg`
- [ ] `/icons/unspecifiedCluster.svg`; also: `/icons/expui/unspecifiedCluster.svg`
- [ ] `/icons/user_mapping.svg`; also: `/icons/expui/userMapping.svg`
- [ ] `/icons/userDriver.svg`; also: `/icons/expui/userDriver.svg`
- [ ] `/icons/utPLSQL.svg`
- [ ] `/icons/viewParameters.svg`; also: `/icons/expui/viewParameters.svg`
- [ ] `/icons/virtualColumn.svg`; also: `/icons/expui/virtualColumn.svg`
- [ ] `/icons/virtualForeignKey.svg`; also: `/icons/expui/virtualForeignKey.svg`
- [ ] `/icons/virtualView.svg`; also: `/icons/expui/virtualView.svg`
- [ ] `/icons/warehouse.svg`

## D26: Terminal, web, markup and built-in tools (1 of 5)

- [ ] `/com/intellij/ws/rest/client/icons/http_requests_filetype.svg`; also: `/com/intellij/ws/rest/client/icons/expui/httpRequestsFiletype.svg`
- [ ] `/com/intellij/ws/rest/client/icons/http_requests_run_configuration.svg`; also: `/com/intellij/ws/rest/client/icons/expui/httpRequestsRunConfiguration.svg`
- [ ] `/com/intellij/ws/rest/client/icons/request.svg`
- [ ] `/icons.css/custom_property.svg`; also: `/icons/css/custom_property.svg`
- [ ] `/icons.css/pseudo-class.svg`; also: `/icons/css/pseudo-class.svg`
- [ ] `/icons.css/pseudo-element.svg`; also: `/icons/css/pseudo-element.svg`
- [ ] `/icons/addNote.svg`; also: `/icons/expui/addNote.svg`
- [ ] `/icons/agents/claude-code.svg`; also: `/icons/agentSetup/clients/claude.svg`
- [ ] `/icons/agents/codex.svg`; also: `/icons/agentSetup/clients/codex.svg`
- [ ] `/icons/agents/junie.svg`; also: `/icons/agentSetup/clients/junie.svg`
- [ ] `/icons/association_small.svg`
- [ ] `/icons/asyncAPI.svg`
- [ ] `/icons/baseline-high.svg` (20×16)
- [ ] `/icons/baseline-low.svg` (20×16)
- [ ] `/icons/baseline-none.svg` (20×16)
- [ ] `/icons/bug.svg`
- [ ] `/icons/categories/AnimalsAndNature.svg` (22×20); also: `/org/jetbrains/plugins/emojipicker/icons/categories/AnimalsAndNature.svg`
- [ ] `/icons/categories/FoodAndDrink.svg` (20×20); also: `/org/jetbrains/plugins/emojipicker/icons/categories/FoodAndDrink.svg`
- [ ] `/icons/categories/Objects.svg` (20×18); also: `/org/jetbrains/plugins/emojipicker/icons/categories/Objects.svg`
- [ ] `/icons/categories/RecentlyUsed.svg` (20×20); also: `/org/jetbrains/plugins/emojipicker/icons/categories/RecentlyUsed.svg`
- [ ] `/icons/categories/SmileysAndPeople.svg` (20×20); also: `/org/jetbrains/plugins/emojipicker/icons/categories/SmileysAndPeople.svg`
- [ ] `/icons/categories/Symbols.svg` (20×18); also: `/org/jetbrains/plugins/emojipicker/icons/categories/Symbols.svg`
- [ ] `/icons/categories/TravelAndPlaces.svg` (20×20); also: `/org/jetbrains/plugins/emojipicker/icons/categories/TravelAndPlaces.svg`
- [ ] `/icons/chart/chart.svg`; also: `/icons/statisticsEventLog.svg`, `/icons/statisticsEventLog@20x20.svg`
- [ ] `/icons/chart/chartArea.svg`
- [ ] `/icons/chart/chartAreaRange.svg`
- [ ] `/icons/chart/chartBar.svg`
- [ ] `/icons/chart/chartBubble.svg`
- [ ] `/icons/chart/chartHistogram.svg`
- [ ] `/icons/chart/chartLine.svg`
- [ ] `/icons/chart/chartPie.svg`
- [ ] `/icons/chart/chartScatter.svg`
- [ ] `/icons/chart/chartStock.svg`
- [ ] `/icons/columns/numeric.svg`
- [ ] `/icons/command.svg`
- [ ] `/icons/connectActive.svg`
- [ ] `/icons/connectPassive.svg`
- [ ] `/icons/critical.svg`; also: `/icons/severityError.svg`; sister: emblems/critical

## D27: Terminal, web, markup and built-in tools (2 of 5)

- [ ] `/icons/custom_media.svg`
- [ ] `/icons/custom_selectors.svg`
- [ ] `/icons/dependencies.svg`; also: `/icons/expui/dependencies.svg`
- [ ] `/icons/dimensionDesktop.svg`
- [ ] `/icons/dimensionFill.svg`
- [ ] `/icons/dimensionPhone.svg`
- [ ] `/icons/dimensionRotate.svg`
- [ ] `/icons/dimensionTablet.svg`
- [ ] `/icons/disconnectedSerial.svg`
- [ ] `/icons/edgemode.svg`; also: `/icons/expui/edgeMod.svg`
- [ ] `/icons/editor_actions/addColumnLeft.svg`; also: `/icons/expui/editorActions/addColumnLeft.svg`
- [ ] `/icons/editor_actions/addColumnRight.svg`; also: `/icons/expui/editorActions/addColumnRight.svg`
- [ ] `/icons/editor_actions/addRowAbove.svg`; also: `/icons/expui/editorActions/addRowAbove.svg`
- [ ] `/icons/editor_actions/addRowBelow.svg`; also: `/icons/expui/editorActions/addRowBelow.svg`
- [ ] `/icons/editor_actions/Bold.svg`; also: `/icons/expui/editorActions/bold.svg`; sister: actions/text/bold
- [ ] `/icons/editor_actions/bulletList.svg`; also: `/icons/expui/editorActions/bulletList.svg`
- [ ] `/icons/editor_actions/centerAlign.svg`; also: `/icons/expui/editorActions/centerAlign.svg`
- [ ] `/icons/editor_actions/checkmarkList.svg`; also: `/icons/expui/editorActions/checkmarkList.svg`
- [ ] `/icons/editor_actions/Code_span.svg`; also: `/icons/expui/editorActions/codeSpan.svg`
- [ ] `/icons/editor_actions/Header_level_down.svg`; also: `/icons/expui/editorActions/headerLevelDown.svg`
- [ ] `/icons/editor_actions/Header_level_up.svg`; also: `/icons/expui/editorActions/headerLevelUp.svg`
- [ ] `/icons/editor_actions/Italic.svg`; also: `/icons/expui/editorActions/italic.svg`; sister: actions/text/italic
- [ ] `/icons/editor_actions/Link.svg`; also: `/icons/expui/editorActions/link.svg`; sister: actions/network/link
- [ ] `/icons/editor_actions/numberedList.svg`; also: `/icons/expui/editorActions/numberedList.svg`
- [ ] `/icons/editor_actions/rightAlign.svg`; also: `/icons/expui/editorActions/rightAlign.svg`
- [ ] `/icons/editor_actions/Strike_through.svg`; also: `/icons/expui/editorActions/strikeThrough.svg`
- [ ] `/icons/elements/openBlock.svg`; also: `/icons/expui/elements/openBlock.svg`
- [ ] `/icons/elements/openInverse.svg`; also: `/icons/expui/elements/openInverse.svg`
- [ ] `/icons/elements/openMustache.svg`; also: `/icons/expui/elements/openMustache.svg`
- [ ] `/icons/elements/openPartial.svg`; also: `/icons/expui/elements/openPartial.svg`
- [ ] `/icons/elements/openUnescaped.svg`; also: `/icons/expui/elements/openUnescaped.svg`
- [ ] `/icons/endpoint.svg`
- [ ] `/icons/endpointGutter.svg` (12×12)
- [ ] `/icons/entity.svg`; sister: actions/uml/entity
- [ ] `/icons/exception.svg`; sister: actions/uml/exception
- [ ] `/icons/expandHover.svg`
- [ ] `/icons/freemarker-icon.svg`; also: `/icons/expui/freemarker.svg`
- [ ] `/icons/goToDeclaration.svg` (12×12)
- [ ] `/icons/goToImplementation.svg` (12×12)

## D28: Terminal, web, markup and built-in tools (3 of 5)

- [ ] `/icons/Grazie.svg`; same name: `/icons/stroke/Grazie.svg`
- [ ] `/icons/GrazieCloudProcessing.svg`; same name: `/icons/stroke/GrazieCloudProcessing.svg`
- [ ] `/icons/handlebars_icon.svg`; also: `/icons/expui/handlebars.svg`
- [ ] `/icons/hexSerial.svg`
- [ ] `/icons/high.svg`; also: `/icons/severityWarning.svg`
- [ ] `/icons/ideBrowser.svg`
- [ ] `/icons/imageGutter.svg` (12×12)
- [ ] `/icons/ini_list_of_directives.svg`
- [ ] `/icons/innerclass.svg`; also: `/icons/expui/innerClass.svg`
- [ ] `/icons/inspectionKts/errorOutdated.svg`
- [ ] `/icons/inspectionKts/ok.svg`; also: `/tips/images/app.expui.general.inspections.inspectionsOK.svg`
- [ ] `/icons/inspectionKts/okOutdated.svg`
- [ ] `/icons/invalid.svg` (14×14)
- [ ] `/icons/jade.svg`
- [ ] `/icons/less.svg`; also: `/icons/expui/less.svg`
- [ ] `/icons/linkedProject.svg`
- [ ] `/icons/linux_16.svg`; also: `/org/jetbrains/kotlin/idea/icons/wizard/linux.svg`, `/org/jetbrains/kotlin/idea/icons/expui/wizard/linux.svg`
- [ ] `/icons/loggedUser.svg`
- [ ] `/icons/low.svg`
- [ ] `/icons/markdown/extensions/github/alerts/alert-caution.svg`
- [ ] `/icons/markdown/extensions/github/alerts/alert-important.svg`
- [ ] `/icons/markdown/extensions/github/alerts/alert-note.svg`
- [ ] `/icons/markdown/extensions/github/alerts/alert-tip.svg`
- [ ] `/icons/markdown/extensions/github/alerts/alert-warning.svg`
- [ ] `/icons/MermaidFileType.svg`
- [ ] `/icons/mixin.svg`; also: `/org/jetbrains/plugins/sass/mixin.svg`
- [ ] `/icons/moderate.svg`; also: `/icons/severityNote.svg`
- [ ] `/icons/newui/protoFile.svg`
- [ ] `/icons/newui/protoMessage.svg`
- [ ] `/icons/node.svg`; also: `/icons/newui/node.svg`; sister: actions/object/node
- [ ] `/icons/notLinkedProject.svg`
- [ ] `/icons/notLoggedUser.svg`
- [ ] `/icons/openapiDiff.svg`
- [ ] `/icons/openRewrite.svg`
- [ ] `/icons/option.svg`
- [ ] `/icons/other.svg`
- [ ] `/icons/otherFile.svg`
- [ ] `/icons/overrideProperty.svg` (14×14)

## D29: Terminal, web, markup and built-in tools (4 of 5)

- [ ] `/icons/partiallyOverridden.svg` (12×12)
- [ ] `/icons/partiallyOverriding.svg` (12×12)
- [ ] `/icons/postcss.svg`
- [ ] `/icons/property.svg`; same name: `/icons.css/property.svg`, `/icons/css/property.svg`
- [ ] `/icons/proposalDown.svg`; also: `/icons/expui/proposalDown.svg`
- [ ] `/icons/proposalUp.svg`; also: `/icons/expui/proposalUp.svg`
- [ ] `/icons/pug.svg`
- [ ] `/icons/qodana.svg`
- [ ] `/icons/redoc.svg`
- [ ] `/icons/relevantProposal.svg`; also: `/icons/expui/relevantProposal.svg`
- [ ] `/icons/remoteDevelopment.svg`; same name: `/icons/remoteDevelopment_20.svg`
- [ ] `/icons/sarif.svg`; also: `/icons/newui/sarif.svg`
- [ ] `/icons/savedContext.svg`
- [ ] `/icons/searchInBlock.svg`
- [ ] `/icons/severity-empty/highall_tree_outline.svg` (16×17); also: `/icons/expui/severity-empty/highAllTreeOutline.svg`
- [ ] `/icons/severity-empty/lowall_tree_outline.svg` (16×17); also: `/icons/expui/severity-empty/lowAllTreeOutline.svg`
- [ ] `/icons/severity-empty/medall_tree_outline.svg` (16×17); also: `/icons/expui/severity-empty/mediumAllTreeOutline.svg`
- [ ] `/icons/expui/severity-empty/safeAllTreeOutline.svg`
- [ ] `/icons/expui/severity-empty/uncheckedAllTreeOutline.svg`
- [ ] `/icons/severity/highall.svg` (23×23); also: `/icons/expui/severity/highAll.svg`
- [ ] `/icons/severity/highall_tree.svg`; also: `/icons/expui/severity/highAllTree.svg`
- [ ] `/icons/severity/lowall.svg` (23×23); also: `/icons/expui/severity/lowAll.svg`
- [ ] `/icons/severity/lowall_tree.svg`; also: `/icons/expui/severity/lowAllTree.svg`
- [ ] `/icons/severity/medall.svg` (23×23); also: `/icons/expui/severity/mediumAll.svg`
- [ ] `/icons/severity/medall_tree.svg`; also: `/icons/expui/severity/mediumAllTree.svg`
- [ ] `/icons/expui/severity/safeAll.svg` (24×24)
- [ ] `/icons/expui/severity/safeAllTree.svg`
- [ ] `/icons/expui/severity/uncheckedAll.svg` (24×24)
- [ ] `/icons/expui/severity/uncheckedAllTree.svg`
- [ ] `/icons/sharp.svg` (14×14)
- [ ] `/icons/startTimer.svg`; also: `/icons/expui/startTimer.svg`
- [ ] `/icons/expui/status/issuesFound.svg`
- [ ] `/icons/expui/status/noIssuesFound.svg`
- [ ] `/icons/stopTimer.svg`; also: `/icons/expui/stopTimer.svg`
- [ ] `/icons/stroke/GrazieCloudError.svg`
- [ ] `/icons/styleError.svg`
- [ ] `/icons/StyleSuggestion.svg`; also: `/icons/styleSuggestion.svg`
- [ ] `/icons/styleWarning.svg`
- [ ] `/icons/swagger.svg`

## D30: Terminal, web, markup and built-in tools (5 of 5)

- [ ] `/icons/tailwind_16.svg`
- [ ] `/icons/tailwindClass.svg`
- [ ] `/icons/tailwindDirective.svg`
- [ ] `/icons/template.svg`
- [ ] `/icons/toolbox_logo_large.svg` (24×24)
- [ ] `/icons/toolboxWelcome.svg` (20×20)
- [ ] `/icons/toolwindow.svg`; also: `/icons/toolwindow@20x20.svg`; same name: `/icons.css/toolwindow.svg`, `/icons/css/toolwindow.svg`
- [ ] `/icons/velocity.svg`; also: `/icons/newui/velocity.svg`
- [ ] `/icons/xmlProperties.svg`
- [ ] `/icons/xpath.svg`; also: `/icons/expui/xpath.svg`
- [ ] `/icons/xslt-filetype-overlay.svg`
- [ ] `/icons/xslt.svg`
- [ ] `/images/adm-abstract.svg` (24×24)
- [ ] `/images/adm-bug.svg` (24×24)
- [ ] `/images/adm-danger.svg` (24×24)
- [ ] `/images/adm-example.svg`
- [ ] `/images/adm-fail.svg` (24×24)
- [ ] `/images/adm-faq.svg` (24×24)
- [ ] `/images/adm-info.svg` (24×24)
- [ ] `/images/adm-note.svg` (24×24)
- [ ] `/images/adm-quote.svg` (24×24)
- [ ] `/images/adm-success.svg` (24×24)
- [ ] `/images/adm-tip.svg` (24×24)
- [ ] `/images/adm-warning.svg` (24×24)
- [ ] `/images/changePermissions.svg`
- [ ] `/images/fileTransfer.svg`; also: `/images/expui/fileTransfer.svg`
- [ ] `/images/ftp.svg`; also: `/images/expui/ftp.svg`
- [ ] `/images/ftps.svg`; also: `/images/expui/ftps.svg`
- [ ] `/images/local.svg`; also: `/images/expui/local.svg`
- [ ] `/images/mounted.svg`; also: `/images/expui/mounted.svg`; sister: actions/devices/mounted
- [ ] `/images/sftp.svg`; also: `/images/expui/sftp.svg`
- [ ] `/images/webdav.svg`; also: `/images/expui/webdav.svg`
- [ ] `/img/pluginIcon.svg`
- [ ] `/JetBrainsClient_16.svg`; same name: `/icons/jetBrainsClient.svg`
- [ ] `/JetBrainsClient_16_EAP.svg`
- [ ] `/org/intellij/images/icons/normalizeImage.svg`
- [ ] `/org/intellij/images/icons/rotate.svg`
- [ ] `/org/intellij/images/icons/ThumbnailToolWindow.svg` (13×13)
- [ ] `/org/jetbrains/plugins/sass/sass.svg`; also: `/org/jetbrains/plugins/sass/expui/sass.svg`

## D31: AI Assistant and Air (1 of 5)

- [ ] `/icons/acp.svg`
- [ ] `/icons/addProject.svg`
- [ ] `/icons/addToGit.svg`
- [ ] `/icons/addToQueueButtonAccent.svg`
- [ ] `/icons/addToQueueButtonDisabled.svg`
- [ ] `/icons/addToQueueMenuItem.svg`
- [ ] `/icons/agent.svg`
- [ ] `/icons/agentSetup/agentSetup.svg`
- [ ] `/icons/agentSetup/clients/cursor.svg`
- [ ] `/icons/agentSetup/clients/githubCopilot.svg`
- [ ] `/icons/agentSetup/clients/vscode.svg`
- [ ] `/icons/agentSetup/clients/windsurf.svg`
- [ ] `/icons/aiAssistantBlocked.svg`
- [ ] `/icons/air.svg`; also: `/icons/agentSetup/clients/air.svg`, `/icons/air@20x20.svg`
- [ ] `/icons/expui/applyCode.svg`
- [ ] `/icons/assistantResponse.svg`
- [ ] `/icons/attachSchema.svg`
- [ ] `/icons/bypassPermissionsWarning.svg`
- [ ] `/icons/chatToolWindowClosed.svg` (20×20)
- [ ] `/icons/chatToolWindowOpened.svg` (20×20)
- [ ] `/icons/chevronAccent.svg`
- [ ] `/icons/chevronDisabled.svg`
- [ ] `/icons/claudeGray.svg`
- [ ] `/icons/cloud.svg`; sister: network/cloud
- [ ] `/icons/codeNoteComment.svg`
- [ ] `/icons/contextCompaction.svg`
- [ ] `/icons/dataWrangler.svg`
- [ ] `/icons/desktop_mac.svg`
- [ ] `/icons/desktop_windows.svg`
- [ ] `/icons/expui/dismiss.svg`; same name: `/resharper/AIChat/Dismiss12.svg`
- [ ] `/icons/doneState.svg` (20×20)
- [ ] `/icons/ecoMode.svg`
- [ ] `/icons/embeds/audio.svg`
- [ ] `/icons/embeds/csv.svg`
- [ ] `/icons/embeds/video.svg`
- [ ] `/icons/featureDocs.svg`; also: `/icons/login/featureDocs.svg`, `/icons/expui/login/featureDocs.svg`
- [ ] `/icons/fixQueryProblems.svg`
- [ ] `/icons/folders/folderDimmed.svg`
- [ ] `/icons/folders/folderOpenedDimmed.svg`
- [ ] `/icons/full-line.svg`; also: `/icons/status-bar/full-line.svg`, `/icons/status-bar/next-edit.svg`

## D32: AI Assistant and Air (2 of 5)

- [ ] `/icons/generateCommitMessage.svg`
- [ ] `/icons/goal.svg`
- [ ] `/icons/grazie.svg`
- [ ] `/icons/imageMarkupArrow.svg`
- [ ] `/icons/imageMarkupBlur.svg`
- [ ] `/icons/imageMarkupBox.svg`
- [ ] `/icons/imageMarkupCrop.svg`
- [ ] `/icons/imageMarkupText.svg`
- [ ] `/icons/imageMarkupTextSizeLarge.svg`
- [ ] `/icons/imageMarkupTextSizeMedium.svg`
- [ ] `/icons/imageMarkupTextSizeSmall.svg`
- [ ] `/icons/imageMarkupTextStyleOutline.svg`
- [ ] `/icons/imageMarkupTextStylePlain.svg`
- [ ] `/icons/imageMarkupTextStyleSemiTransparent.svg`
- [ ] `/icons/imageMarkupTextStyleSolid.svg`
- [ ] `/icons/jetBrains.svg`; also: `/icons/expui/jetBrains.svg`
- [ ] `/icons/jetBrainsGray.svg`
- [ ] `/icons/junie.svg`
- [ ] `/icons/junieGray.svg`
- [ ] `/icons/JunieIcon.svg` (13×15)
- [ ] `/icons/layout/layoutEditorTabs.svg`
- [ ] `/icons/layout/layoutSeparateToolWindow.svg`
- [ ] `/icons/layout/layoutSingleToolWindow.svg`
- [ ] `/icons/login/featureAnswer.svg`; also: `/icons/expui/login/featureAnswer.svg`
- [ ] `/icons/login/featureCodeBlock.svg`; also: `/icons/expui/login/featureCodeBlock.svg`
- [ ] `/icons/login/featureComment.svg`; also: `/icons/expui/login/featureComment.svg`
- [ ] `/icons/login/featureCommit.svg`; also: `/icons/expui/login/featureCommit.svg`
- [ ] `/icons/login/featureContext.svg`; also: `/icons/expui/login/featureContext.svg`
- [ ] `/icons/lookup/red-code.svg`
- [ ] `/icons/lookup/regular.svg`
- [ ] `/icons/markUnread.svg`
- [ ] `/icons/megachat.svg`; also: `/icons/megachat@20x20.svg`
- [ ] `/icons/mobile/androidDevice.svg`
- [ ] `/icons/mobile/iPhoneDevice.svg`
- [ ] `/icons/mobile/remoteControlConnected.svg` (20×16)
- [ ] `/icons/mobile/remoteControlLost.svg`
- [ ] `/icons/mobile/remoteControlOff.svg`
- [ ] `/icons/opencode.svg`; also: `/icons/opencodeGray.svg`
- [ ] `/icons/openInNewSession.svg`
- [ ] `/icons/openInWeb.svg`

## D33: AI Assistant and Air (3 of 5)

- [ ] `/icons/openRouter.svg`
- [ ] `/icons/pi.svg`
- [ ] `/icons/plan.svg`
- [ ] `/icons/previous/aiAssistantDisabled.svg`; also: `/icons/expui/previous/aiAssistantDisabled.svg`
- [ ] `/icons/previous/LogoToolbar.svg`; also: `/icons/rebranding/LogoToolbar.svg`, `/icons/expui/previous/LogoToolbar.svg`, `/icons/expui/rebranding/LogoToolbar.svg`
- [ ] `/icons/queue/dragHandle.svg`
- [ ] `/icons/queue/newChat.svg`
- [ ] `/icons/queue/sendNow.svg`
- [ ] `/icons/rebranding/Logo16.svg`; also: `/icons/expui/rebranding/Logo16.svg`, `/icons/rebranding/LogoToolWindow.svg`, `/icons/expui/rebranding/LogoToolWindow.svg`, `/icons/expui/rebranding/LogoToolWindow@20x20.svg`
- [ ] `/icons/rebranding/Logo16Colored.svg`; also: `/icons/expui/rebranding/Logo16Colored.svg`
- [ ] `/icons/rebranding/Logo16Disabled.svg`; also: `/icons/expui/rebranding/Logo16Disabled.svg`
- [ ] `/icons/screenCapture.svg`
- [ ] `/icons/sendButton.svg`
- [ ] `/icons/sendButtonAccent.svg`
- [ ] `/icons/sendButtonDisabled.svg`
- [ ] `/icons/sendNowMenuItem.svg`
- [ ] `/icons/skills.svg`
- [ ] `/icons/statisticsEventLogExternal.svg`
- [ ] `/icons/threadStatusArchived.svg`
- [ ] `/icons/threadStatusDone.svg`
- [ ] `/icons/threadStatusInputRequired.svg`
- [ ] `/icons/threadStatusTypingStatic.svg`
- [ ] `/icons/threadStatusWaiting.svg`
- [ ] `/icons/todoItem.svg`
- [ ] `/icons/typingDots.svg`
- [ ] `/icons/expui/unattachedNotes.svg`
- [ ] `/icons/unpinChatTab.svg`
- [ ] `/icons/usageGauge.svg`
- [ ] `/icons/voiceConfirm.svg`
- [ ] `/icons/voiceDiscard.svg`
- [ ] `/icons/workflow.svg`
- [ ] `/images/nes/Dislike.svg`
- [ ] `/images/nes/DislikeSelected.svg`
- [ ] `/images/nes/Like.svg`
- [ ] `/images/nes/LikeSelected.svg`
- [ ] `/resharper/AIChat/AddHeaderDropdown16.svg`
- [ ] `/resharper/AIChat/AddOther16.svg`
- [ ] `/resharper/AIChat/AIColorHoverIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/AIColorPressedIcons12.svg` (12×12); same name: `/resharper/AIChat/AIColorPressedIcons16.svg`
- [ ] `/resharper/AIChat/AIColorRestIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/AIMessagesDisliked16.svg`

## D34: AI Assistant and Air (4 of 5)

- [ ] `/resharper/AIChat/AIMessagesLiked16.svg`
- [ ] `/resharper/AIChat/AIWelcome72.svg`
- [ ] `/resharper/AIChat/AskAIChevronLeftDisabled.svg` (24×24)
- [ ] `/resharper/AIChat/AskAIChevronLeftEnabled.svg` (24×24)
- [ ] `/resharper/AIChat/AskAIChevronRightDisabled.svg` (24×24)
- [ ] `/resharper/AIChat/AskAIChevronRightEnabled.svg` (24×24)
- [ ] `/resharper/AIChat/AskAIClose.svg` (24×24)
- [ ] `/resharper/AIChat/AskAILoader.svg`
- [ ] `/resharper/AIChat/AskAIRegenerateDisabled.svg` (24×24)
- [ ] `/resharper/AIChat/AskAIRegenerateEnabled.svg` (24×24)
- [ ] `/resharper/AIChat/AttachUserMessages16.svg`
- [ ] `/resharper/AIChat/BottomInput24.svg`
- [ ] `/resharper/AIChat/BraveMode.svg`; also: `/resharper/expui/AIChat/BraveMode.svg`
- [ ] `/resharper/AIChat/CancelFull16.svg`
- [ ] `/resharper/AIChat/CancelHeaderSearch20.svg`
- [ ] `/resharper/AIChat/CheckmarkHoverIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/CheckmarkOther16.svg`
- [ ] `/resharper/AIChat/CheckmarkPressedIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/CheckmarkRestIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/ChevronDownHeaderSearch20.svg`
- [ ] `/resharper/AIChat/ChevroneDownPrompts12.svg` (12×12)
- [ ] `/resharper/AIChat/ChevroneUpPrompts12.svg` (12×12)
- [ ] `/resharper/AIChat/ChevronUpHeaderSearch20.svg`
- [ ] `/resharper/AIChat/CodeInput24.svg`
- [ ] `/resharper/AIChat/CopyAIMessages16.svg`; also: `/resharper/AIChat/CopyDropdownMenu16.svg`, `/resharper/AIChat/CopyUserMessages16.svg`, `/resharper/AIChat/CopyHeaderDropdown16.svg`
- [ ] `/resharper/AIChat/CopySnippet12.svg`
- [ ] `/resharper/AIChat/DeleteAIMessages16.svg`; also: `/resharper/AIChat/DeleteDropdownMenu16.svg`, `/resharper/AIChat/DeleteUserMessages16.svg`
- [ ] `/resharper/AIChat/DislikeAIMessages16.svg`
- [ ] `/resharper/AIChat/DismissDisabledIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/DismissHoverIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/DismissPressedIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/DismissRestIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/EditAIInputMessages20.svg`
- [ ] `/resharper/AIChat/EditFull16.svg`; also: `/resharper/AIChat/EditAIMessages16.svg`, `/resharper/AIChat/EditDropdownMenu16.svg`
- [ ] `/resharper/AIChat/ExportPrompts20.svg` (20×20)
- [ ] `/resharper/AIChat/ExternalOther16.svg`; also: `/resharper/Common/ExternalOther16.svg`
- [ ] `/resharper/AIChat/FeedbackDropdownMenu16.svg`
- [ ] `/resharper/AIChat/FileUserMessages16.svg`
- [ ] `/resharper/AIChat/FontSizeOther16.svg`
- [ ] `/resharper/AIChat/FullSnippet12.svg`

## D35: AI Assistant and Air (5 of 5)

- [ ] `/resharper/AIChat/GitIcons16.svg`
- [ ] `/resharper/AIChat/HelpOther16.svg`
- [ ] `/resharper/AIChat/IconPrompts16.svg`
- [ ] `/resharper/AIChat/IconPrompts24.svg` (24×24)
- [ ] `/resharper/AIChat/InsertSnippet12.svg`
- [ ] `/resharper/AIChat/JBLogo16.svg`
- [ ] `/resharper/AIChat/LikeAIMessages16.svg`
- [ ] `/resharper/AIChat/ListHeader20.svg`
- [ ] `/resharper/AIChat/ListOther16.svg`
- [ ] `/resharper/AIChat/LoaderProcessing16.svg`; also: `/resharper/Common/LoaderProcessing16.svg`, `/resharper/DesignSystem/LoaderProcessing16.svg`
- [ ] `/resharper/AIChat/LockHeaderDropdown16.svg`
- [ ] `/resharper/AIChat/MicInput24.svg`
- [ ] `/resharper/AIChat/MoreHeader20.svg`
- [ ] `/resharper/AIChat/MoreMenu16.svg`
- [ ] `/resharper/AIChat/NewChatMenu20.svg`
- [ ] `/resharper/AIChat/Regenerate.svg`; also: `/resharper/expui/AIChat/Regenerate.svg`
- [ ] `/resharper/AIChat/RegenerateDisabledIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/RegenerateHoverIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/RegeneratePressedIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/RegenerateRestIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/RenameAIAccentCode.svg` (12×12)
- [ ] `/resharper/AIChat/RenameAIRestCode.svg` (12×12); also: `/resharper/AIChat/RenameAIRestModal.svg`, `/resharper/AIChat/RenameAIAccentModal.svg`
- [ ] `/resharper/AIChat/RepromptInput20.svg`
- [ ] `/resharper/AIChat/RepromptUserInputMessages20.svg`
- [ ] `/resharper/AIChat/RepromptUserMessages16.svg`
- [ ] `/resharper/AIChat/ResetActivePrompts20.svg` (20×20)
- [ ] `/resharper/AIChat/ResetDisabledPrompts20.svg` (20×20)
- [ ] `/resharper/AIChat/ResetMenuDisabledPrompts16.svg`
- [ ] `/resharper/AIChat/ResetMenuPrompts16.svg`
- [ ] `/resharper/AIChat/ResetRestPrompts20.svg` (20×20)
- [ ] `/resharper/AIChat/SaveInput24.svg`
- [ ] `/resharper/AIChat/SaveRestPrompts20.svg` (20×20)
- [ ] `/resharper/AIChat/SearchHeaderDropdown16.svg`
- [ ] `/resharper/AIChat/Send.svg`; also: `/resharper/expui/AIChat/Send.svg`
- [ ] `/resharper/AIChat/SendInput24.svg`
- [ ] `/resharper/AIChat/SettingsMenu20.svg`
- [ ] `/resharper/AIChat/UndoPrompts16.svg`
- [ ] `/resharper/AIChat/UpSnippet12.svg`
- [ ] `/resharper/AIChat/WarningIcons16.svg`
- [ ] `/resharper/Common/Bulb.svg`; also: `/resharper/AIChat/SmartMode.svg`, `/resharper/expui/Common/Bulb.svg`, `/resharper/expui/AIChat/SmartMode.svg`
- [ ] `/resharper/Common/ReSharperLogo.svg`; also: `/resharper/AIChat/ReSharper16x16.svg`, `/resharper/Services/ReSharperServices16x16.svg`

## D36: Rider (1 of 6)

- [ ] `/icons/columnTypes/boolType.svg`; also: `/rider/debugger/table_view_boolType.svg`
- [ ] `/icons/columnTypes/numericType.svg`; also: `/rider/debugger/table_view_numericType.svg`
- [ ] `/icons/columnTypes/objectType.svg`; also: `/rider/debugger/table_view_objectType.svg`
- [ ] `/icons/columnTypes/stringType.svg`; also: `/rider/debugger/table_view_stringType.svg`
- [ ] `/icons/columnTypes/temporalType.svg`; also: `/rider/debugger/table_view_dateTimeType.svg`
- [ ] `/icons/ContextAction(RiderLight).svg`; also: `/rider/actions/realIntentionBulb.svg`, `/icons/themes/light/ContextAction.svg`, `/rider/expui/actions/realIntentionBulb.svg`
- [ ] `/icons/Fsharp.svg`; also: `/expui/icons/Fsharp.svg`, `/resharper/ProjectModel/Fsharp.svg`, `/resharper/expui/ProjectModel/Fsharp.svg`
- [ ] `/icons/FsharpScript.svg`; also: `/expui/icons/FsharpScript.svg`, `/resharper/ProjectModel/FsharpScript.svg`, `/resharper/expui/ProjectModel/FsharpScript.svg`
- [ ] `/icons/FsharpSignature.svg` (16×16.08); also: `/expui/icons/FsharpSignature.svg`, `/resharper/ProjectModel/FsharpSignature.svg`, `/resharper/expui/ProjectModel/FsharpSignature.svg`
- [ ] `/icons/GDScript.svg`
- [ ] `/icons/Godot.svg`; also: `/resharper/Icons/Godot.svg`
- [ ] `/icons/Logo/Noesis.svg`; also: `/icons/Logo/expui/Noesis.svg`
- [ ] `/icons/RefactorThis(RiderDay).svg`; also: `/rider/actions/refactoringBulb.svg`, `/resharper/Refactorings/RefactorThis.svg`, `/rider/expui/actions/refactoringBulb.svg`, `/resharper/expui/Refactorings/RefactorThis.svg`, `/resharper/PsiFeaturesUnsorted/FuncZoneRefactoring.svg`, `/resharper/expui/PsiFeaturesUnsorted/FuncZoneRefactoring.svg`
- [ ] `/icons/runConfiguration.svg`
- [ ] `/icons/serviceAspire.svg`; also: `/icons/runConfigAspire.svg`, `/icons/expui/serviceAspire.svg`, `/icons/expui/runConfigAspire.svg`, `/rider/templates/TemplateAspire.svg`, `/rider/expui/templates/TemplateAspire.svg`
- [ ] `/icons/toolWindowRenderdoc.svg` (13×13); also: `/icons/expui/toolWindowRenderdoc.svg`, `/icons/expui/toolWindowRenderdoc@20x20.svg`
- [ ] `/icons/welcome/welcomeTerminal.svg`
- [ ] `/resharper/DatabaseProjects/TemplateDatabaseFile.svg`; also: `/resharper/expui/DatabaseProjects/TemplateDatabaseFile.svg`
- [ ] `/resharper/DatabaseProjects/TemplatePublishDatabaseFile.svg`; also: `/resharper/expui/DatabaseProjects/TemplatePublishDatabaseFile.svg`
- [ ] `/resharper/DpaCore/Process.svg`; also: `/resharper/expui/DpaCore/Process.svg`, `/rider/inspections/issueGroupProject.svg`, `/rider/expui/inspections/issueGroupProject.svg`
- [ ] `/resharper/Logo/Unity.svg`; also: `/expui/resharper/Logo/Unity.svg`, `/resharper/expui/Logo/Unity.svg`, `/resharper/PsiSymbols/UnityHint.svg`, `/resharper/Toolbar/UnityToolbar.svg`, `/resharper/UnityGutter/UnityLogo.svg`, `/resharper/UnityFileType/FileUnity.svg`, `/expui/resharper/Toolbar/UnityToolbar.svg`, `/resharper/expui/PsiSymbols/UnityHint.svg`, `/resharper/expui/UnityGutter/UnityLogo.svg`, `/expui/resharper/UnityFileType/FileUnity.svg`, `/resharper/expui/UnityFileType/FileUnity.svg`, `/expui/resharper/Logo/Unity@20x20.svg`, `/expui/resharper/Toolbar/UnityToolbar@20x20.svg`
- [ ] `/resharper/ProjectModel/SharedProject.svg`; also: `/rider/templates/TemplateSharedProject.svg`, `/resharper/expui/ProjectModel/SharedProject.svg`, `/rider/expui/templates/TemplateSharedProject.svg`
- [ ] `/resharper/Toolbar/UnityToolbarConnected.svg`; also: `/expui/resharper/Toolbar/UnityToolbarConnected.svg`, `/expui/resharper/Toolbar/UnityToolbarConnected@20x20.svg`
- [ ] `/resharper/Toolbar/UnityToolbarDisconnected.svg`; also: `/expui/resharper/Toolbar/UnityToolbarDisconnected.svg`, `/expui/resharper/Toolbar/UnityToolbarDisconnected@20x20.svg`
- [ ] `/resharper/Ungrouped/T4.svg`
- [ ] `/resharper/Ungrouped/T4Entity.svg`
- [ ] `/resharper/UnityFileType/Asmdef.svg`; also: `/expui/resharper/UnityFileType/Asmdef.svg`
- [ ] `/resharper/UnityFileType/AsmdefPackage.svg`; also: `/expui/resharper/UnityFileType/AsmdefPackage.svg`
- [ ] `/resharper/UnityFileType/Asmref.svg`; also: `/expui/resharper/UnityFileType/Asmref.svg`
- [ ] `/resharper/UnityFileType/FileAnimationClip.svg`; also: `/expui/resharper/UnityFileType/FileAnimationClip.svg`
- [ ] `/resharper/UnityFileType/FileAnimatorController.svg`; also: `/expui/resharper/UnityFileType/FileAnimatorController.svg`
- [ ] `/resharper/UnityFileType/FileUnityAsset.svg`; also: `/expui/resharper/UnityFileType/FileUnityAsset.svg`
- [ ] `/resharper/UnityFileType/FileUnityMeta.svg`; also: `/expui/resharper/UnityFileType/FileUnityMeta.svg`
- [ ] `/resharper/UnityFileType/FileUnityPrefab.svg`; also: `/expui/resharper/UnityFileType/FileUnityPrefab.svg`
- [ ] `/resharper/UnityFileType/FolderPackageReferenced.svg`; also: `/expui/resharper/UnityFileType/FolderPackageReferenced.svg`
- [ ] `/resharper/UnityFileType/InputActions.svg`; also: `/expui/resharper/UnityFileType/InputActions.svg`
- [ ] `/resharper/UnityFileType/UsageAsmdef.svg`; also: `/expui/resharper/UnityFileType/UsageAsmdef.svg`
- [ ] `/resharper/UnityFileType/UsageInputActions.svg`; also: `/expui/resharper/UnityFileType/UsageInputActions.svg`
- [ ] `/resharper/UnityObjectType/UnityComponent.svg`; also: `/expui/resharper/UnityObjectType/UnityComponent.svg`
- [ ] `/resharper/UnityObjectType/UnityGameObject.svg`; also: `/expui/resharper/UnityObjectType/UnityGameObject.svg`
- [ ] `/resharper/UnityObjectType/UnityPackages.svg`; also: `/unityIcons/Explorer/UnityPackageDependency.svg`, `/expui/resharper/UnityObjectType/UnityPackages.svg`, `/expui/unityIcons/Explorer/UnityPackageDependency.svg`

## D37: Rider (2 of 6)

- [ ] `/resharper/UnityObjectType/UsageAnimationClip.svg`; also: `/expui/resharper/UnityObjectType/UsageAnimationClip.svg`
- [ ] `/resharper/UnityObjectType/UsageAnimatorState.svg`; also: `/expui/resharper/UnityObjectType/UsageAnimatorState.svg`
- [ ] `/resharper/UnityObjectType/UsageAnimatorStateMachine.svg`; also: `/expui/resharper/UnityObjectType/UsageAnimatorStateMachine.svg`
- [ ] `/resharper/YamlFileType/FileYaml.svg`; also: `/expui/resharper/YamlFileType/FileYaml.svg`
- [ ] `/rider/actions/cancelCompile.svg`; also: `/rider/expui/actions/cancelCompile.svg`, `/rider/expui/actions/cancelCompile@20x20.svg`
- [ ] `/rider/actions/compileLive.svg`; also: `/rider/expui/actions/compileLive.svg`, `/rider/expui/actions/compileLive@20x20.svg`
- [ ] `/rider/actions/compileSelected.svg`; also: `/rider/expui/actions/compileSelected.svg`
- [ ] `/rider/actions/compileStartup.svg`; also: `/rider/expui/actions/compileStartup.svg`
- [ ] `/rider/actions/groupByKind.svg`; also: `/rider/expui/actions/groupByKind.svg`, `/resharper/ServicesNavigation/Kind.svg`, `/resharper/expui/ServicesNavigation/Kind.svg`
- [ ] `/rider/actions/menu-openSolution.svg`
- [ ] `/rider/actions/OpenInXcode.svg`; also: `/rider/expui/actions/OpenInXcode.svg`
- [ ] `/rider/actions/showLog.svg`; also: `/rider/expui/actions/showLog.svg`
- [ ] `/rider/actions/solutionAnalysis.svg`; same name: `/resharper/SolutionAnalysis/SolutionAnalysis.svg`, `/rider/toolwindows/toolWindowSolutionWideAnalysis.svg`, `/resharper/expui/SolutionAnalysis/SolutionAnalysis.svg`, `/rider/expui/toolwindows/toolWindowSolutionWideAnalysis.svg`, `/rider/expui/toolwindows/toolWindowSolutionWideAnalysis@20x20.svg`
- [ ] `/rider/actions/solutionAnalysisOff.svg`; also: `/rider/expui/actions/solutionAnalysisOff.svg`
- [ ] `/rider/actions/solutionAnalysisOn.svg`; also: `/rider/expui/actions/solutionAnalysisOn.svg`
- [ ] `/rider/android/avd_manager.svg`
- [ ] `/rider/codelens/insightGenericLens.svg`
- [ ] `/rider/codelens/insightHotkey0.svg`
- [ ] `/rider/codelens/insightHotkey1.svg`
- [ ] `/rider/codelens/insightHotkey2.svg`
- [ ] `/rider/codelens/insightHotkey3.svg`
- [ ] `/rider/codelens/insightHotkey4.svg`
- [ ] `/rider/codelens/insightHotkey5.svg`
- [ ] `/rider/codelens/insightHotkey6.svg`
- [ ] `/rider/codelens/insightHotkey7.svg`
- [ ] `/rider/codelens/insightHotkey8.svg`
- [ ] `/rider/codelens/insightHotkey9.svg`
- [ ] `/rider/codelens/insightMore.svg`
- [ ] `/rider/codeStyle/configurableLayer.svg` (11×11); also: `/rider/expui/codeStyle/configurableLayer.svg`
- [ ] `/rider/codeStyle/configurableProject.svg` (11×11); also: `/rider/expui/codeStyle/configurableProject.svg`
- [ ] `/rider/commandLineArgs/addArgument.svg`; also: `/rider/expui/commandLineArgs/addArgument.svg`
- [ ] `/rider/commandLineArgs/addValue.svg`; also: `/rider/expui/commandLineArgs/addValue.svg`
- [ ] `/rider/databaseProjectToolWindow.svg` (13×13); also: `/rider/expui/databaseProjectToolWindow.svg`, `/rider/expui/databaseProjectToolWindow@20x20.svg`
- [ ] `/rider/debugger/db_add_breakpoint.svg` (12×12)
- [ ] `/rider/debugger/db_cant_add_breakpoint.svg` (12×12)
- [ ] `/rider/debugger/debugger.svg`
- [ ] `/rider/debugger/evaluateWithBreakpoints.svg`; also: `/rider/expui/debugger/evaluateWithBreakpoints.svg`
- [ ] `/rider/debugger/external.svg`
- [ ] `/rider/debugger/followupStatement.svg`
- [ ] `/rider/debugger/frameAsync.svg` (19×12); also: `/rider/expui/debugger/frameAsync.svg`
- [ ] `/rider/debugger/frameAsyncEnumerable.svg` (19×12); also: `/rider/expui/debugger/frameAsyncEnumerable.svg`

## D38: Rider (3 of 6)

- [ ] `/rider/debugger/frameBreakpoint.svg` (19×12); also: `/rider/expui/debugger/frameBreakpoint.svg`
- [ ] `/rider/debugger/frameEnumerable.svg` (19×12); also: `/rider/expui/debugger/frameEnumerable.svg`
- [ ] `/rider/debugger/frameException.svg` (19×12); also: `/rider/expui/debugger/frameException.svg`
- [ ] `/rider/debugger/frameExternal.svg` (19×12); also: `/rider/expui/debugger/frameExternal.svg`
- [ ] `/rider/debugger/frameLambda.svg` (19×12); also: `/rider/expui/debugger/frameLambda.svg`
- [ ] `/rider/debugger/frameNative.svg` (19×12); also: `/rider/expui/debugger/frameNative.svg`
- [ ] `/rider/debugger/frameRegular.svg` (19×12); also: `/rider/expui/debugger/frameRegular.svg`
- [ ] `/rider/debugger/hotReload.svg`; also: `/rider/expui/debugger/hotReload.svg`
- [ ] `/rider/debugger/Immediate.svg`
- [ ] `/rider/debugger/muteOtherBreakpoints.svg`; also: `/rider/expui/debugger/muteOtherBreakpoints.svg`
- [ ] `/rider/debugger/nextAndFollowupStatement.svg`
- [ ] `/rider/debugger/nextStatement.svg`; also: `/rider/expui/debugger/nextStatement.svg`
- [ ] `/rider/debugger/parallelStacks.svg`; also: `/rider/expui/debugger/parallelStacks.svg`
- [ ] `/rider/debugger/predictedException.svg`
- [ ] `/rider/debugger/predictedExceptionInline.svg` (12×12)
- [ ] `/rider/debugger/predictedFlow.svg`
- [ ] `/rider/debugger/predictiveDebugger.svg`; also: `/resharper/Debugger/PredictiveDebugger.svg`, `/rider/expui/debugger/predictiveDebugger.svg`, `/resharper/expui/Debugger/PredictiveDebugger.svg`
- [ ] `/rider/debugger/RevealOff_Flag1.svg`
- [ ] `/rider/debugger/RevealOff_Flag2.svg`
- [ ] `/rider/debugger/RevealOff_Key.svg`
- [ ] `/rider/debugger/RevealOff_Star.svg`
- [ ] `/rider/debugger/RevealOn_Flag1.svg`
- [ ] `/rider/debugger/RevealOn_Flag2.svg`
- [ ] `/rider/debugger/RevealOn_Key.svg`
- [ ] `/rider/debugger/RevealOn_Star.svg`
- [ ] `/rider/debugger/SyntheticsGroup.svg`
- [ ] `/rider/debugger/SyntheticVariable.svg`
- [ ] `/rider/debugger/taskActive.svg`; also: `/rider/expui/debugger/taskActive.svg`
- [ ] `/rider/debugger/taskAwaiting.svg`; also: `/rider/expui/debugger/taskAwaiting.svg`
- [ ] `/rider/debugger/taskBlocked.svg`; also: `/rider/expui/debugger/taskBlocked.svg`
- [ ] `/rider/debugger/taskDeadlocked.svg`; also: `/rider/expui/debugger/taskDeadlocked.svg`
- [ ] `/rider/debugger/tasks.svg`; also: `/rider/expui/debugger/tasks.svg`
- [ ] `/rider/debugger/typeGroup.svg`
- [ ] `/rider/debugger/typeVariable.svg`
- [ ] `/rider/designer/winforms-component.svg`
- [ ] `/rider/designer/winforms-usercontrol.svg`
- [ ] `/rider/Diagramming/aggregation.svg`; also: `/rider/expui/Diagramming/aggregation.svg`; sister: actions/uml/aggregation
- [ ] `/rider/Diagramming/inheritance.svg`; also: `/rider/expui/Diagramming/inheritance.svg`
- [ ] `/rider/Diagramming/injection.svg`; also: `/rider/expui/Diagramming/injection.svg`
- [ ] `/rider/Diagramming/MetricDisplay.svg`; also: `/resharper/Diagramming/MetricDisplay.svg`, `/rider/expui/Diagramming/MetricDisplay.svg`, `/resharper/expui/Diagramming/MetricDisplay.svg`
- [ ] `/rider/Diagramming/returnType.svg`; also: `/rider/expui/Diagramming/returnType.svg`
- [ ] `/rider/Diagramming/TransitiveEdges.svg`; also: `/resharper/Diagramming/TransitiveEdges.svg`, `/rider/expui/Diagramming/TransitiveEdges.svg`, `/resharper/expui/Diagramming/TransitiveEdges.svg`

## D39: Rider (4 of 6)

- [ ] `/rider/Diagramming/usages.svg`; also: `/rider/expui/Diagramming/usages.svg`, `/resharper/PsiFeaturesUnsorted/FindDependentCode.svg`, `/resharper/expui/PsiFeaturesUnsorted/FindDependentCode.svg`
- [ ] `/rider/fileTemplates/apiController.svg`; also: `/rider/fileTemplates/scaffoldedItem.svg`
- [ ] `/rider/fileTemplates/apiControllerRW.svg`
- [ ] `/rider/fileTemplates/apiControllerView.svg`
- [ ] `/rider/fileTemplates/identity.svg`
- [ ] `/rider/fileTemplates/mvcArea.svg`
- [ ] `/rider/fileTemplates/mvcController.svg`
- [ ] `/rider/fileTemplates/mvcControllerRW.svg`
- [ ] `/rider/fileTemplates/mvcControllerView.svg`
- [ ] `/rider/fileTemplates/mvcView.svg`
- [ ] `/rider/fileTemplates/razorView.svg`
- [ ] `/rider/fileTypes/axml.svg`; also: `/rider/expui/fileTypes/axml.svg`
- [ ] `/rider/fileTypes/cpp.svg`; also: `/icons/cppLanguages/cpp.svg`, `/rider/expui/fileTypes/cpp.svg`, `/icons/cppLanguages/expui/cpp.svg`; same name: `/rider/runConfigurations/cpp.svg`, `/rider/expui/runConfigurations/cpp.svg`
- [ ] `/rider/fileTypes/folderGit.svg`; also: `/unityIcons/Explorer/FolderGit.svg`, `/rider/expui/fileTypes/folderGit.svg`, `/expui/unityIcons/Explorer/FolderGit.svg`; sister: places/folder-git
- [ ] `/rider/fileTypes/folderVSCode.svg`; also: `/rider/expui/fileTypes/folderVSCode.svg`
- [ ] `/rider/fileTypes/solutionFiltered.svg`; also: `/rider/expui/fileTypes/solutionFiltered.svg`
- [ ] `/rider/gdScript/completion.svg`; also: `/rider/expui/gdScript/completion.svg`; sister: actions/code/completion
- [ ] `/rider/gdScript/refactor.svg`; also: `/rider/expui/gdScript/refactor.svg`
- [ ] `/rider/general/CollateIndicator.svg`
- [ ] `/rider/general/dependencies.svg`; also: `/rider/expui/general/dependencies.svg`
- [ ] `/rider/general/dotUltimate.svg`; also: `/rider/expui/general/dotUltimate.svg`, `/rider/expui/general/dotUltimate@20x20.svg`
- [ ] `/rider/general/inspectionsUnknown.svg`
- [ ] `/rider/general/noDevice.svg`; also: `/rider/expui/general/noDevice.svg`, `/rider/expui/general/noDevice@20x20.svg`
- [ ] `/rider/graph/fitSelected.svg`; also: `/icons/parallelStacks/fitSelected.svg`
- [ ] `/rider/inspections/issueGroupCategory.svg`; also: `/rider/expui/inspections/issueGroupCategory.svg`
- [ ] `/rider/inspections/issueGroupFile.svg`; also: `/rider/expui/inspections/issueGroupFile.svg`
- [ ] `/rider/inspections/issueGroupSolutionFolder.svg`; also: `/rider/expui/inspections/issueGroupSolutionFolder.svg`
- [ ] `/rider/inspections/issueGroupType.svg`; also: `/rider/expui/inspections/issueGroupType.svg`
- [ ] `/rider/inspections/TargetFramework.svg`; also: `/rider/expui/inspections/TargetFramework.svg`
- [ ] `/rider/ios/RemoteAgent.svg`; also: `/rider/expui/ios/RemoteAgent.svg`
- [ ] `/rider/ios/RemoteAgentOff.svg`; also: `/rider/expui/ios/RemoteAgentOff.svg`
- [ ] `/rider/nodes/FolderClaude.svg`; also: `/rider/expui/nodes/FolderClaude.svg`
- [ ] `/rider/nodes/FolderFilter.svg`; also: `/rider/expui/nodes/FolderFilter.svg`
- [ ] `/rider/nuget/downgrade.svg`; sister: emblems/downgrade
- [ ] `/rider/nuget/upgrade.svg`; also: `/rider/expui/nuget/upgrade.svg`, `/rider/nuget/upgradeAvailable.svg`, `/rider/expui/nuget/upgradeAvailable.svg`; sister: emblems/upgrade
- [ ] `/rider/pencils/Pencils.svg`; also: `/rider/expui/pencils/Pencils.svg`
- [ ] `/rider/pencils/Pencils0Pressed.svg`; also: `/rider/expui/pencils/Pencils0Pressed.svg`
- [ ] `/rider/pencils/Pencils0Regular.svg`; also: `/rider/expui/pencils/Pencils0Regular.svg`
- [ ] `/rider/pencils/Pencils1Pressed.svg`; also: `/rider/expui/pencils/Pencils1Pressed.svg`
- [ ] `/rider/pencils/Pencils1Regular.svg`; also: `/rider/expui/pencils/Pencils1Regular.svg`
- [ ] `/rider/pencils/Pencils2Pressed.svg`; also: `/rider/expui/pencils/Pencils2Pressed.svg`

## D40: Rider (5 of 6)

- [ ] `/rider/pencils/Pencils2Regular.svg`; also: `/rider/expui/pencils/Pencils2Regular.svg`
- [ ] `/rider/pencils/Pencils3Pressed.svg`; also: `/rider/expui/pencils/Pencils3Pressed.svg`
- [ ] `/rider/pencils/Pencils3Regular.svg`; also: `/rider/expui/pencils/Pencils3Regular.svg`
- [ ] `/rider/publish/DotNetPublish.svg`; also: `/rider/expui/publish/DotNetPublish.svg`
- [ ] `/rider/publish/publishAzure.svg`; also: `/rider/expui/publish/publishAzure.svg`
- [ ] `/rider/publish/publishCustomServer.svg`; also: `/rider/expui/publish/publishCustomServer.svg`
- [ ] `/rider/publish/publishIIS.svg`; also: `/rider/expui/publish/publishIIS.svg`
- [ ] `/rider/publish/pubxml.svg`; also: `/rider/expui/publish/pubxml.svg`
- [ ] `/rider/roslyn/Roslyn.svg`; also: `/rider/expui/roslyn/Roslyn.svg`
- [ ] `/rider/roslyn/RoslynOverlay.svg`; also: `/rider/expui/roslyn/RoslynOverlay.svg`
- [ ] `/rider/roslyn/RoslynStatus.svg`; also: `/rider/expui/roslyn/RoslynStatus.svg`
- [ ] `/rider/roslyn/RoslynStatusIssues.svg`; also: `/rider/expui/roslyn/RoslynStatusIssues.svg`
- [ ] `/rider/roslyn/RoslynStatusOff.svg`; also: `/rider/expui/roslyn/RoslynStatusOff.svg`
- [ ] `/rider/roslyn/RoslynStatusUpdate.svg`; also: `/rider/expui/roslyn/RoslynStatusUpdate.svg`
- [ ] `/rider/roslyn/RoslynStatusUpdateIssues.svg`; also: `/rider/expui/roslyn/RoslynStatusUpdateIssues.svg`
- [ ] `/rider/runConfigurations/coreDumpDotNet.svg`; also: `/rider/expui/runConfigurations/coreDumpDotNet.svg`
- [ ] `/rider/runConfigurations/coreDumpNative.svg`; also: `/rider/expui/runConfigurations/coreDumpNative.svg`
- [ ] `/rider/runConfigurations/dotNetExecutable.svg`; also: `/rider/expui/runConfigurations/dotNetExecutable.svg`
- [ ] `/rider/runConfigurations/IISApplication.svg`; also: `/rider/expui/runConfigurations/IISApplication.svg`
- [ ] `/rider/runConfigurations/monoRemote.svg`; also: `/rider/expui/runConfigurations/monoRemote.svg`
- [ ] `/rider/runConfigurations/staticMethod.svg`; also: `/rider/expui/runConfigurations/staticMethod.svg`
- [ ] `/rider/runConfigurations/Uproject.svg`; also: `/rider/expui/runConfigurations/Uproject.svg`
- [ ] `/rider/runConfigurations/xamarinAndroid.svg`; also: `/rider/expui/runConfigurations/xamarinAndroid.svg`
- [ ] `/rider/runConfigurations/xamarinApple.svg`; also: `/rider/expui/runConfigurations/xamarinApple.svg`
- [ ] `/rider/schemaComparison/compare.svg`; also: `/rider/expui/schemaComparison/compare.svg`
- [ ] `/rider/schemaComparison/elementCreate.svg`; also: `/rider/expui/schemaComparison/elementCreate.svg`
- [ ] `/rider/schemaComparison/elementDelete.svg`; also: `/rider/expui/schemaComparison/elementDelete.svg`
- [ ] `/rider/schemaComparison/elementGeneric.svg`; also: `/rider/expui/schemaComparison/elementGeneric.svg`
- [ ] `/rider/schemaComparison/elementSame.svg`; also: `/rider/expui/schemaComparison/elementSame.svg`
- [ ] `/rider/schemaComparison/elementUpdate.svg`; also: `/rider/expui/schemaComparison/elementUpdate.svg`
- [ ] `/rider/schemaComparison/fileSchemaComp.svg`; also: `/rider/schemaComparison/fileDataTierApp.svg`, `/rider/expui/schemaComparison/fileSchemaComp.svg`, `/rider/expui/schemaComparison/fileDataTierApp.svg`
- [ ] `/rider/schemaComparison/showEqual.svg`; also: `/rider/expui/schemaComparison/showEqual.svg`
- [ ] `/rider/schemaComparison/showUnsupported.svg`; also: `/rider/expui/schemaComparison/showUnsupported.svg`
- [ ] `/rider/stacktrace/Stacktrace.svg`
- [ ] `/rider/templates/formsApp.svg`; also: `/rider/expui/templates/formsApp.svg`
- [ ] `/rider/templates/TemplateAndroidApp.svg`; also: `/rider/expui/templates/TemplateAndroidApp.svg`
- [ ] `/rider/templates/TemplateAngular.svg`; also: `/rider/expui/templates/TemplateAngular.svg`
- [ ] `/rider/templates/TemplateAppleApp.svg`; also: `/rider/expui/templates/TemplateAppleApp.svg`
- [ ] `/rider/templates/TemplateBlazor.svg`; also: `/rider/expui/templates/TemplateBlazor.svg`
- [ ] `/rider/templates/TemplateClassLibrary.svg`; also: `/rider/expui/templates/TemplateClassLibrary.svg`
- [ ] `/rider/templates/TemplateConsoleApp.svg`; also: `/rider/expui/templates/TemplateConsoleApp.svg`

## D41: Rider (6 of 6)

- [ ] `/rider/templates/TemplateCustom.svg`; also: `/rider/expui/templates/TemplateCustom.svg`
- [ ] `/rider/templates/TemplateDesktop.svg`; also: `/rider/expui/templates/TemplateDesktop.svg`
- [ ] `/rider/templates/TemplateEndpoint.svg`; also: `/rider/expui/templates/TemplateEndpoint.svg`
- [ ] `/rider/templates/TemplateGRPC.svg`; also: `/rider/expui/templates/TemplateGRPC.svg`
- [ ] `/rider/templates/TemplateMobile.svg`; also: `/rider/expui/templates/TemplateMobile.svg`
- [ ] `/rider/templates/TemplateNativeCPP.svg`; also: `/rider/expui/templates/TemplateNativeCPP.svg`
- [ ] `/rider/templates/TemplateProject.svg`; also: `/rider/expui/templates/TemplateProject.svg`
- [ ] `/rider/templates/TemplateRazor.svg`; also: `/rider/expui/templates/TemplateRazor.svg`
- [ ] `/rider/templates/TemplateReactJS.svg`; also: `/rider/expui/templates/TemplateReactJS.svg`
- [ ] `/rider/templates/TemplateRedux.svg`; also: `/rider/expui/templates/TemplateRedux.svg`
- [ ] `/rider/templates/TemplateRoslynAnalyzer.svg`; also: `/rider/expui/templates/TemplateRoslynAnalyzer.svg`
- [ ] `/rider/templates/TemplateRoslynGenerator.svg`; also: `/rider/expui/templates/TemplateRoslynGenerator.svg`
- [ ] `/rider/templates/TemplateSolution.svg`; also: `/rider/expui/templates/TemplateSolution.svg`
- [ ] `/rider/templates/TemplateUnitTests.svg`; also: `/rider/expui/templates/TemplateUnitTests.svg`
- [ ] `/rider/templates/TemplateWebApp.svg`; also: `/resharper/PsiMicroservices/Endpoint.svg`, `/rider/expui/templates/TemplateWebApp.svg`, `/resharper/expui/PsiMicroservices/Endpoint.svg`
- [ ] `/rider/templates/TemplateWithAI.svg`; also: `/rider/expui/templates/TemplateWithAI.svg`
- [ ] `/rider/templates/TemplateWorkerService.svg`; also: `/rider/expui/templates/TemplateWorkerService.svg`
- [ ] `/rider/templates/uwpApp.svg`; also: `/rider/expui/templates/uwpApp.svg`, `/rider/templates/TemplateWPFApp.svg`, `/rider/expui/templates/TemplateWPFApp.svg`
- [ ] `/rider/templates/wpfApp.svg`; also: `/rider/expui/templates/wpfApp.svg`
- [ ] `/rider/toolbar/duplicate.svg`
- [ ] `/rider/toolbar/grouping.svg`
- [ ] `/rider/toolbar/nestedFile.svg`
- [ ] `/rider/toolbar/splitBottom.svg`
- [ ] `/rider/toolbar/splitRight.svg`
- [ ] `/rider/toolwindows/toolWindowAssemblyExplorer.svg` (13×13); also: `/rider/expui/toolwindows/toolWindowAssemblyExplorer.svg`, `/rider/expui/toolwindows/toolWindowAssemblyExplorer@20x20.svg`
- [ ] `/rider/toolwindows/toolWindowDPA.svg` (13×13); also: `/rider/expui/toolwindows/toolWindowDPA.svg`, `/rider/expui/toolwindows/toolWindowDPA@20x20.svg`
- [ ] `/rider/toolwindows/toolwindowEFCore.svg` (13×13); also: `/rider/expui/toolwindows/toolwindowEFCore.svg`, `/rider/expui/toolwindows/toolwindowEFCore@20x20.svg`
- [ ] `/rider/toolwindows/toolWindowSolutionExplorer.svg` (13×13)
- [ ] `/rider/toolwindows/toolWindowStacktrace.svg` (13×13); also: `/rider/expui/toolwindows/toolWindowStacktrace.svg`, `/rider/expui/toolwindows/toolWindowStacktrace@20x20.svg`
- [ ] `/rider/toolwindows/toolWindowUnreal.svg` (13×13)
- [ ] `/rider/toolwindows/toolwindowUnrealBuildTool.svg` (13×13); also: `/rider/expui/toolwindows/toolwindowUnrealBuildTool.svg`, `/rider/expui/toolwindows/toolwindowUnrealBuildTool@20x20.svg`
- [ ] `/rider/toolwindows/toolWindowWPFPreview.svg` (13×13)
- [ ] `/rider/toolwindows/Xcode.svg` (13×13); also: `/rider/expui/toolwindows/Xcode.svg`, `/rider/expui/toolwindows/Xcode@20x20.svg`
- [ ] `/rider/unitTesting/abbreviatePackageNames.svg`; also: `/rider/expui/unitTesting/abbreviatePackageNames.svg`
- [ ] `/rider/unitTesting/reRun.svg`; also: `/resharper/UnitTesting/Rerun.svg`, `/rider/expui/unitTesting/reRun.svg`, `/resharper/expui/UnitTesting/Rerun.svg`
- [ ] `/rider/unitTesting/RunFailedTests.svg`; also: `/rider/expui/unitTesting/RunFailedTests.svg`
- [ ] `/rider/unreal/newClass.svg`; also: `/rider/unreal/connectionStatus.svg`
- [ ] `/rider/welcome/csharpSingleFileApp.svg` (24×24); also: `/rider/expui/welcome/csharpSingleFileApp.svg`; same name: `/rider/fileTypes/csharpSingleFileApp.svg`, `/rider/expui/fileTypes/csharpSingleFileApp.svg`
- [ ] `/rider/welcome/debug.svg` (24×24); also: `/rider/expui/welcome/debug.svg`
- [ ] `/rider/welcome/open.svg` (24×24); also: `/rider/expui/welcome/open.svg`
- [ ] `/rider/welcome/profile.svg` (24×24); also: `/rider/expui/welcome/profile.svg`
- [ ] `/rider/wizard/resharper.svg` (20×20); also: `/transferSettings/resharper.svg`

## D42: ReSharper: symbols, projects and files (1 of 8)

- [ ] `/resharper/AssemblyExplorer/AddNugetPackage.svg`; also: `/resharper/expui/AssemblyExplorer/AddNugetPackage.svg`
- [ ] `/resharper/AssemblyExplorer/AddProcess.svg`; also: `/resharper/expui/AssemblyExplorer/AddProcess.svg`
- [ ] `/resharper/AssemblyExplorer/AssembliesDiff.svg`; also: `/resharper/expui/AssemblyExplorer/AssembliesDiff.svg`
- [ ] `/resharper/AssemblyExplorer/AssemblyAdd.svg`; also: `/resharper/expui/AssemblyExplorer/AssemblyAdd.svg`
- [ ] `/resharper/AssemblyExplorer/AssemblyBroken.svg`
- [ ] `/resharper/AssemblyExplorer/AssemblyDiff.svg`; also: `/resharper/expui/AssemblyExplorer/AssemblyDiff.svg`
- [ ] `/resharper/AssemblyExplorer/AssemblyExplorerToolWindow.svg`; also: `/resharper/expui/AssemblyExplorer/AssemblyExplorerToolWindow.svg`
- [ ] `/resharper/AssemblyExplorer/AssemblyReferenceBroken.svg`
- [ ] `/resharper/AssemblyExplorer/DiffAdded.svg`; also: `/resharper/expui/AssemblyExplorer/DiffAdded.svg`
- [ ] `/resharper/AssemblyExplorer/DiffChanged.svg`; also: `/resharper/expui/AssemblyExplorer/DiffChanged.svg`
- [ ] `/resharper/AssemblyExplorer/DiffRemoved.svg`; also: `/resharper/expui/AssemblyExplorer/DiffRemoved.svg`
- [ ] `/resharper/AssemblyExplorer/DiffSame.svg`; also: `/resharper/expui/AssemblyExplorer/DiffSame.svg`
- [ ] `/resharper/AssemblyExplorer/DocumentBitmap.svg`
- [ ] `/resharper/AssemblyExplorer/DocumentContainer.svg`
- [ ] `/resharper/AssemblyExplorer/FolderDiff.svg`; also: `/resharper/expui/AssemblyExplorer/FolderDiff.svg`
- [ ] `/resharper/AssemblyExplorer/FolderReferencesClosed.svg`; also: `/resharper/AssemblyExplorer/FolderReferencesOpened.svg`
- [ ] `/resharper/AssemblyExplorer/FolderUnloaded.svg`
- [ ] `/resharper/AssemblyExplorer/LibraryAdd.svg`
- [ ] `/resharper/AssemblyExplorer/NugetFolderDiff.svg`; also: `/resharper/expui/AssemblyExplorer/NugetFolderDiff.svg`
- [ ] `/resharper/AssemblyExplorer/NugetFolderUnloaded.svg`; also: `/resharper/expui/AssemblyExplorer/NugetFolderUnloaded.svg`
- [ ] `/resharper/AssemblyExplorer/Produce.svg`
- [ ] `/resharper/AssemblyExplorer/ProjectGeneration.svg`; also: `/resharper/expui/AssemblyExplorer/ProjectGeneration.svg`
- [ ] `/resharper/AssemblyExplorer/WorkspaceClear.svg`; also: `/resharper/expui/AssemblyExplorer/WorkspaceClear.svg`
- [ ] `/resharper/AssemblyExplorer/WorkspaceLoad.svg`; also: `/resharper/expui/AssemblyExplorer/WorkspaceLoad.svg`
- [ ] `/resharper/AssemblyExplorer/WorkspaceSave.svg`; also: `/resharper/expui/AssemblyExplorer/WorkspaceSave.svg`
- [ ] `/resharper/AssemblyExplorer/ZipFolderClosed.svg`; also: `/resharper/AssemblyExplorer/ZipFolderOpened.svg`
- [ ] `/resharper/AssemblyExplorer/ZipFolderDiff.svg`; also: `/resharper/expui/AssemblyExplorer/ZipFolderDiff.svg`
- [ ] `/resharper/AssemblyExplorer/ZipFolderUnloaded.svg`
- [ ] `/resharper/CallHierarchy/Write.svg`; also: `/resharper/PsiSymbols/ModifiersWrite.svg`, `/resharper/expui/CallHierarchy/Write.svg`, `/resharper/expui/PsiSymbols/ModifiersWrite.svg`
- [ ] `/resharper/ColorIconIdOwner/ColorIconSwatchOpaque.svg`
- [ ] `/resharper/ColorIconIdOwner/ColorIconSwatchTransparent.svg`
- [ ] `/resharper/Cpp/ClangTidy.svg`
- [ ] `/resharper/Cpp/CppFile.svg`
- [ ] `/resharper/Cpp/CppHeaderFile.svg`
- [ ] `/resharper/Cpp/CppModule.svg`; also: `/resharper/FSharp/FSharpModule.svg`, `/resharper/expui/Cpp/CppModule.svg`, `/resharper/expui/FSharp/FSharpModule.svg`
- [ ] `/resharper/Cpp/Performance.svg`
- [ ] `/resharper/Cpp/Unreal.svg`
- [ ] `/resharper/CppClassLayout/ClassLayout.svg`; also: `/resharper/expui/CppClassLayout/ClassLayout.svg`
- [ ] `/resharper/Databases/Code.svg`; also: `/resharper/expui/Databases/Code.svg`
- [ ] `/resharper/Databases/DDL.svg`; also: `/resharper/expui/Databases/DDL.svg`
- [ ] `/resharper/Databases/Expression.svg`; also: `/resharper/expui/Databases/Expression.svg`
- [ ] `/resharper/Databases/Query.svg`; also: `/resharper/expui/Databases/Query.svg`
- [ ] `/resharper/Databases/SqlColumn.svg`; also: `/resharper/expui/Databases/SqlColumn.svg`

## D43: ReSharper: symbols, projects and files (2 of 8)

- [ ] `/resharper/Databases/SqlFile.svg`; also: `/resharper/expui/Databases/SqlFile.svg`
- [ ] `/resharper/Databases/SqlForeignKey.svg`; also: `/resharper/expui/Databases/SqlForeignKey.svg`
- [ ] `/resharper/Databases/SqlFunction.svg`; also: `/resharper/expui/Databases/SqlFunction.svg`
- [ ] `/resharper/Databases/SqlKey.svg`; also: `/resharper/expui/Databases/SqlKey.svg`
- [ ] `/resharper/Databases/SqlKeyword.svg`; also: `/resharper/expui/Databases/SqlKeyword.svg`
- [ ] `/resharper/Databases/SqlSchema.svg`; also: `/resharper/expui/Databases/SqlSchema.svg`
- [ ] `/resharper/Databases/SqlTable.svg`; also: `/resharper/expui/Databases/SqlTable.svg`
- [ ] `/resharper/Databases/SqlView.svg`; also: `/resharper/expui/Databases/SqlView.svg`
- [ ] `/resharper/DotCover/FilterEditorEdit.svg`; also: `/resharper/LiveTemplates/EditTemplate.svg`
- [ ] `/resharper/DotTraceCore/Filters.svg`; also: `/resharper/LiveTemplates/FilterLiveTemplate.svg`, `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilter.svg`
- [ ] `/resharper/ExternalSources/Attrib.svg`; also: `/resharper/expui/ExternalSources/Attrib.svg`
- [ ] `/resharper/ExternalSources/AttribSecurity.svg`
- [ ] `/resharper/ExternalSources/ClassInfo.svg`
- [ ] `/resharper/ExternalSources/ClassNested.svg`
- [ ] `/resharper/ExternalSources/ClassReference.svg`
- [ ] `/resharper/ExternalSources/DecompiledSources.svg`
- [ ] `/resharper/ExternalSources/EventMap.svg`
- [ ] `/resharper/ExternalSources/ExternalSources.svg`; also: `/resharper/expui/ExternalSources/ExternalSources.svg`, `/resharper/FeaturesFinding/SourceBrowserOptionsPage.svg`, `/resharper/expui/FeaturesFinding/SourceBrowserOptionsPage.svg`
- [ ] `/resharper/ExternalSources/FieldInfo.svg`
- [ ] `/resharper/ExternalSources/FlagChecked.svg`
- [ ] `/resharper/ExternalSources/FlagUnchecked.svg`
- [ ] `/resharper/ExternalSources/GenerationLog.svg`; also: `/resharper/UnitTestingFeature/SessionLog.svg`, `/resharper/expui/ExternalSources/GenerationLog.svg`, `/resharper/expui/UnitTestingFeature/SessionLog.svg`
- [ ] `/resharper/ExternalSources/Generic.svg`
- [ ] `/resharper/ExternalSources/GenericConstraint.svg`
- [ ] `/resharper/ExternalSources/GenericMethod.svg`
- [ ] `/resharper/ExternalSources/Guid.svg`
- [ ] `/resharper/ExternalSources/Header.svg`
- [ ] `/resharper/ExternalSources/HeaderField.svg`
- [ ] `/resharper/ExternalSources/HeadersRoot.svg`
- [ ] `/resharper/ExternalSources/Integer.svg`
- [ ] `/resharper/ExternalSources/Marshalling.svg`
- [ ] `/resharper/ExternalSources/Mask.svg`
- [ ] `/resharper/ExternalSources/MetadataView.svg`
- [ ] `/resharper/ExternalSources/MethodImpl.svg`
- [ ] `/resharper/ExternalSources/MethodInfo.svg`
- [ ] `/resharper/ExternalSources/MethodNative.svg`
- [ ] `/resharper/ExternalSources/MethodReference.svg`
- [ ] `/resharper/ExternalSources/MethodSpecial.svg`
- [ ] `/resharper/ExternalSources/NativeModuleReference.svg`
- [ ] `/resharper/ExternalSources/OptionSelected.svg`
- [ ] `/resharper/ExternalSources/OptionUnselected.svg`
- [ ] `/resharper/ExternalSources/PropertyMap.svg`
- [ ] `/resharper/ExternalSources/Resource.svg`

## D44: ReSharper: symbols, projects and files (3 of 8)

- [ ] `/resharper/ExternalSources/SourcesFromSymbolFiles.svg`; also: `/resharper/expui/ExternalSources/SourcesFromSymbolFiles.svg`
- [ ] `/resharper/ExternalSources/StreamRoot.svg`
- [ ] `/resharper/ExternalSources/String.svg`
- [ ] `/resharper/ExternalSources/Usages.svg`
- [ ] `/resharper/FeaturesWebOptions/JsOptionPage.svg`; also: `/resharper/FeaturesWebOptions/Js2OptionPage.svg`, `/resharper/LiveTemplatesJavaScripts/ScopeJS.svg`, `/resharper/expui/FeaturesWebOptions/JsOptionPage.svg`, `/resharper/expui/FeaturesWebOptions/Js2OptionPage.svg`, `/resharper/expui/LiveTemplatesJavaScripts/ScopeJS.svg`
- [ ] `/resharper/FeaturesWebOptions/TsOptionPage.svg`; also: `/resharper/expui/FeaturesWebOptions/TsOptionPage.svg`, `/resharper/LiveTemplatesJavaScripts/ScopeTypeScript.svg`, `/resharper/expui/LiveTemplatesJavaScripts/ScopeTypeScript.svg`
- [ ] `/resharper/FileLayout/Body.svg`; also: `/resharper/DotCover/FilterEditorMethod.svg`
- [ ] `/resharper/FileLayout/Composition.svg`; sister: actions/uml/composition
- [ ] `/resharper/FileLayout/DependencyProperty.svg`
- [ ] `/resharper/FileLayout/DependencyPropertySnippet.svg`
- [ ] `/resharper/FileLayout/Entry.svg`
- [ ] `/resharper/FileLayout/EntryTag.svg`; also: `/resharper/PsiJavaScript/JsLabel.svg`
- [ ] `/resharper/FileLayout/Group.svg`; also: `/resharper/expui/FileLayout/Group.svg`
- [ ] `/resharper/FileLayout/HasAttribute.svg`
- [ ] `/resharper/FileLayout/LogicalAnd.svg`
- [ ] `/resharper/FileLayout/LogicalNot.svg`
- [ ] `/resharper/FileLayout/LogicalOR.svg`
- [ ] `/resharper/FileLayout/ModAbstract.svg`
- [ ] `/resharper/FileLayout/ModExternal.svg`
- [ ] `/resharper/FileLayout/ModOverride.svg`
- [ ] `/resharper/FileLayout/ModRead.svg`
- [ ] `/resharper/FileLayout/ModSealed.svg`
- [ ] `/resharper/FileLayout/ModStatic.svg`
- [ ] `/resharper/FileLayout/ModVirtual.svg`
- [ ] `/resharper/FileLayout/Nested.svg`
- [ ] `/resharper/FileLayout/Other.svg`; same name: `/resharper/PsiSymbols/Other.svg`, `/resharper/expui/PsiSymbols/Other.svg`
- [ ] `/resharper/FileLayout/Region.svg`
- [ ] `/resharper/FileLayout/Type.svg`
- [ ] `/resharper/FileLayout/TypeTemplate.svg`
- [ ] `/resharper/FSharp/ExtensionOverlay.svg`
- [ ] `/resharper/FSharp/UsagePartialApplication.svg`
- [ ] `/resharper/Ide/AutogeneratedProperty.svg`; also: `/resharper/FileLayout/AutogeneratedProperty.svg`
- [ ] `/resharper/LiveTemplates/AddFileStorage.svg`
- [ ] `/resharper/LiveTemplates/AddFileTemplate.svg`
- [ ] `/resharper/LiveTemplates/AddSurroundTemplate.svg`
- [ ] `/resharper/LiveTemplates/CopyLiveTemplete.svg`
- [ ] `/resharper/LiveTemplates/LiveTemplatesToolWindow.svg`
- [ ] `/resharper/LiveTemplates/ScopeCpp.svg`; also: `/resharper/expui/LiveTemplates/ScopeCpp.svg`
- [ ] `/resharper/LiveTemplates/ScopeVB.svg`; also: `/resharper/expui/LiveTemplates/ScopeVB.svg`
- [ ] `/resharper/LiveTemplates/ShowPredefinedTemplates.svg`
- [ ] `/resharper/LiveTemplatesCss/ScopeCss.svg`
- [ ] `/resharper/LiveTemplatesResx/ScopeResx.svg`
- [ ] `/resharper/Options/EditLayer1.svg`; also: `/resharper/LiveTemplates/ManageLayers.svg`

## D45: ReSharper: symbols, projects and files (4 of 8)

- [ ] `/resharper/Options/ExportLayer2.svg`; also: `/resharper/LiveTemplates/ExportLiveTemplate.svg`
- [ ] `/resharper/ProjectModel/Assemblies.svg`; also: `/resharper/expui/ProjectModel/Assemblies.svg`
- [ ] `/resharper/ProjectModel/Assembly.svg`; also: `/resharper/expui/ProjectModel/Assembly.svg`
- [ ] `/resharper/ProjectModel/AssemblyReference.svg`; also: `/resharper/expui/ProjectModel/AssemblyReference.svg`
- [ ] `/resharper/ProjectModel/CsharpCoreProject.svg`; also: `/resharper/expui/ProjectModel/CsharpCoreProject.svg`
- [ ] `/resharper/ProjectModel/CsharpLegacyProject.svg`; also: `/resharper/expui/ProjectModel/CsharpLegacyProject.svg`
- [ ] `/resharper/ProjectModel/CsharpProj.svg`; also: `/resharper/expui/ProjectModel/CsharpProj.svg`
- [ ] `/resharper/ProjectModel/CsharpProject.svg`; also: `/resharper/expui/ProjectModel/CsharpProject.svg`
- [ ] `/resharper/ProjectModel/DatabaseProjectFolder.svg`; also: `/resharper/expui/ProjectModel/DatabaseProjectFolder.svg`
- [ ] `/resharper/ProjectModel/DatabaseReference.svg`; also: `/resharper/expui/ProjectModel/DatabaseReference.svg`
- [ ] `/resharper/ProjectModel/DependentProject.svg`; also: `/resharper/expui/ProjectModel/DependentProject.svg`
- [ ] `/resharper/ProjectModel/DependentProjectInactive.svg`; also: `/resharper/expui/ProjectModel/DependentProjectInactive.svg`
- [ ] `/resharper/ProjectModel/DotNetCoreProject.svg`; also: `/resharper/expui/ProjectModel/DotNetCoreProject.svg`
- [ ] `/resharper/ProjectModel/DotNetLegacy.svg`; also: `/resharper/expui/ProjectModel/DotNetLegacy.svg`
- [ ] `/resharper/ProjectModel/DotNetLegacyProject.svg`; also: `/resharper/expui/ProjectModel/DotNetLegacyProject.svg`
- [ ] `/resharper/ProjectModel/FolderIos.svg`; also: `/resharper/expui/ProjectModel/FolderIos.svg`
- [ ] `/resharper/ProjectModel/FolderMacCatalyst.svg`; also: `/resharper/expui/ProjectModel/FolderMacCatalyst.svg`
- [ ] `/resharper/ProjectModel/FolderTizen.svg`; also: `/resharper/expui/ProjectModel/FolderTizen.svg`
- [ ] `/resharper/ProjectModel/FrameworkFolder.svg`; also: `/resharper/expui/ProjectModel/FrameworkFolder.svg`
- [ ] `/resharper/ProjectModel/FrameworkRef.svg`; also: `/resharper/expui/ProjectModel/FrameworkRef.svg`
- [ ] `/resharper/ProjectModel/FrameworkRefIssue.svg`; also: `/resharper/expui/ProjectModel/FrameworkRefIssue.svg`
- [ ] `/resharper/ProjectModel/FrameworkRefLock.svg`; also: `/resharper/expui/ProjectModel/FrameworkRefLock.svg`
- [ ] `/resharper/ProjectModel/FsharpCoreProject.svg`; also: `/resharper/expui/ProjectModel/FsharpCoreProject.svg`
- [ ] `/resharper/ProjectModel/FsharpLegacyProject.svg`; also: `/resharper/expui/ProjectModel/FsharpLegacyProject.svg`
- [ ] `/resharper/ProjectModel/FsharpProject.svg`; also: `/resharper/expui/ProjectModel/FsharpProject.svg`
- [ ] `/resharper/ProjectModel/MauiProject.svg`; also: `/resharper/expui/ProjectModel/MauiProject.svg`
- [ ] `/resharper/ProjectModel/MissingFolder.svg`; also: `/resharper/expui/ProjectModel/MissingFolder.svg`
- [ ] `/resharper/ProjectModel/ProjectInProgress.svg`; also: `/resharper/expui/ProjectModel/ProjectInProgress.svg`
- [ ] `/resharper/ProjectModel/ProjectProperties.svg`; also: `/resharper/expui/ProjectModel/ProjectProperties.svg`
- [ ] `/resharper/ProjectModel/ProjectPropertiesFile.svg`; also: `/resharper/expui/ProjectModel/ProjectPropertiesFile.svg`
- [ ] `/resharper/ProjectModel/Projects.svg`; also: `/resharper/expui/ProjectModel/Projects.svg`
- [ ] `/resharper/ProjectModel/ProjectTarget.svg`; also: `/resharper/expui/ProjectModel/ProjectTarget.svg`
- [ ] `/resharper/ProjectModel/ProjectTargetFile.svg`; also: `/resharper/expui/ProjectModel/ProjectTargetFile.svg`
- [ ] `/resharper/ProjectModel/SDKs.svg`; also: `/resharper/expui/ProjectModel/SDKs.svg`
- [ ] `/resharper/ProjectModel/ShortcutOverlay.svg`; also: `/resharper/expui/ProjectModel/ShortcutOverlay.svg`
- [ ] `/resharper/ProjectModel/SourceGenerator.svg`; also: `/resharper/expui/ProjectModel/SourceGenerator.svg`
- [ ] `/resharper/ProjectModel/SQLVariable.svg`; also: `/resharper/expui/ProjectModel/SQLVariable.svg`
- [ ] `/resharper/ProjectModel/SQLVariablesFolder.svg`; also: `/resharper/expui/ProjectModel/SQLVariablesFolder.svg`
- [ ] `/resharper/ProjectModel/TargetFramework.svg`; also: `/resharper/expui/ProjectModel/TargetFramework.svg`
- [ ] `/resharper/ProjectModel/UnloadedProject.svg`; also: `/resharper/expui/ProjectModel/UnloadedProject.svg`
- [ ] `/resharper/ProjectModel/VbasicCoreProject.svg`; also: `/resharper/expui/ProjectModel/VbasicCoreProject.svg`
- [ ] `/resharper/ProjectModel/VbasicLegacyProject.svg`; also: `/resharper/expui/ProjectModel/VbasicLegacyProject.svg`
- [ ] `/resharper/ProjectModel/VbasicProj.svg`; also: `/resharper/expui/ProjectModel/VbasicProj.svg`

## D46: ReSharper: symbols, projects and files (5 of 8)

- [ ] `/resharper/ProjectModel/VbasicProject.svg`; also: `/resharper/expui/ProjectModel/VbasicProject.svg`
- [ ] `/resharper/ProjectModel/WIXProject.svg`; also: `/resharper/expui/ProjectModel/WIXProject.svg`
- [ ] `/resharper/PsiAsp/AspContent.svg`; also: `/resharper/expui/PsiAsp/AspContent.svg`
- [ ] `/resharper/PsiAsp/AspContentPlaceholder.svg`; also: `/resharper/expui/PsiAsp/AspContentPlaceholder.svg`
- [ ] `/resharper/PsiAsp/AspMasterPage.svg`; also: `/resharper/expui/PsiAsp/AspMasterPage.svg`
- [ ] `/resharper/PsiAsp/AspTag.svg`; also: `/resharper/expui/PsiAsp/AspTag.svg`
- [ ] `/resharper/PsiAsp/AspUserControl.svg`; also: `/resharper/expui/PsiAsp/AspUserControl.svg`
- [ ] `/resharper/PsiAsxx/Asxx.svg`; also: `/resharper/PsiAsp/AspNet.svg`, `/resharper/expui/PsiAsxx/Asxx.svg`, `/resharper/expui/PsiAsp/AspNet.svg`
- [ ] `/resharper/PsiBuildScripts/Attribute.svg`
- [ ] `/resharper/PsiBuildScripts/AttributeRequired.svg`
- [ ] `/resharper/PsiBuildScripts/Element.svg`
- [ ] `/resharper/PsiBuildScripts/Fileset.svg`
- [ ] `/resharper/PsiBuildScripts/ItemGroup.svg`
- [ ] `/resharper/PsiBuildScripts/Metadata.svg`
- [ ] `/resharper/PsiBuildScripts/PropertyGroup.svg`
- [ ] `/resharper/PsiBuildScripts/Target.svg`
- [ ] `/resharper/PsiBuildScripts/Task.svg`
- [ ] `/resharper/PsiBuildScripts/UsingTask.svg`
- [ ] `/resharper/PsiCSharp/AllParameters.svg`; also: `/resharper/expui/PsiCSharp/AllParameters.svg`
- [ ] `/resharper/PsiCSharp/CSharpDestructor.svg`; also: `/resharper/expui/PsiCSharp/CSharpDestructor.svg`
- [ ] `/resharper/PsiCSharp/CSharpIndexer.svg`; also: `/resharper/expui/PsiCSharp/CSharpIndexer.svg`
- [ ] `/resharper/PsiCSharp/LocalFunction.svg`; also: `/resharper/expui/PsiCSharp/LocalFunction.svg`
- [ ] `/resharper/PsiCss/Css.svg`; sister: mime/css
- [ ] `/resharper/PsiCss/CssAtRule.svg`
- [ ] `/resharper/PsiCss/CssClass.svg`
- [ ] `/resharper/PsiCss/CssFunction.svg`
- [ ] `/resharper/PsiCss/CssId.svg`
- [ ] `/resharper/PsiCss/CssProperty.svg`
- [ ] `/resharper/PsiCss/CssPropertyValue.svg`
- [ ] `/resharper/PsiCss/CssPseudoElement.svg`
- [ ] `/resharper/PsiCss/CssRuleset.svg`
- [ ] `/resharper/PsiCss/CssRuleset2.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/AddFolder.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/AddFolder.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/Analyze.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/Analyze.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/ExpandHaircomb.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/ExpandHaircomb.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/FindSymbolsExternalToScope.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/FindSymbolsExternalToScope.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/FuncZoneGenerate.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/FuncZoneGenerate.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/Generate.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/Generate.svg`, `/resharper/PsiFeaturesUnsorted/GenerateQuickFix.svg`, `/resharper/expui/PsiFeaturesUnsorted/GenerateQuickFix.svg`, `/resharper/PsiFeaturesUnsorted/FuncZoneGenerateQuickFix.svg`, `/resharper/expui/PsiFeaturesUnsorted/FuncZoneGenerateQuickFix.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/LangInjection.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/LangInjection.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/LangInjectionOff.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/LangInjectionOff.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/Navigate.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/Navigate.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/NavigateToSource.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/NavigateToSource.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/OverrideOptions.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/OverrideOptions.svg`

## D47: ReSharper: symbols, projects and files (6 of 8)

- [ ] `/resharper/PsiFeaturesUnsorted/OverrideOptionsBack.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/OverrideOptionsBack.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/Refactor.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/Refactor.svg`, `/resharper/PsiFeaturesUnsorted/RefactorQuickFix.svg`, `/resharper/expui/PsiFeaturesUnsorted/RefactorQuickFix.svg`, `/resharper/PsiFeaturesUnsorted/FuncZoneRefactoringQuickFix.svg`, `/resharper/expui/PsiFeaturesUnsorted/FuncZoneRefactoringQuickFix.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/RemoveOverlayIcon.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/RemoveOverlayIcon.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/RemoveUnusedRefactoring.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/RemoveUnusedRefactoring.svg`
- [ ] `/resharper/PsiFeaturesUnsortedOptions/BlankLines.svg`; also: `/resharper/expui/PsiFeaturesUnsortedOptions/BlankLines.svg`
- [ ] `/resharper/PsiFeaturesUnsortedOptions/Indent.svg`; also: `/resharper/expui/PsiFeaturesUnsortedOptions/Indent.svg`
- [ ] `/resharper/PsiFeaturesUnsortedOptions/LineBreaks.svg`; also: `/resharper/expui/PsiFeaturesUnsortedOptions/LineBreaks.svg`
- [ ] `/resharper/PsiFeaturesUnsortedOptions/MvcOptionsPage.svg`
- [ ] `/resharper/PsiFeaturesUnsortedOptions/Others.svg`; also: `/resharper/expui/PsiFeaturesUnsortedOptions/Others.svg`
- [ ] `/resharper/PsiFeaturesUnsortedOptions/Spaces.svg`; also: `/resharper/expui/PsiFeaturesUnsortedOptions/Spaces.svg`
- [ ] `/resharper/PsiHtml/HtmlTag.svg`
- [ ] `/resharper/PsiHtml/HtmlTagAttribute.svg`
- [ ] `/resharper/PsiHtml/HtmlTagAttributeValue.svg`
- [ ] `/resharper/PsiHtml/HtmlTagId.svg`
- [ ] `/resharper/PsiIL/Il.svg`; also: `/resharper/expui/PsiIL/Il.svg`
- [ ] `/resharper/PsiJavaScript/Array.svg`
- [ ] `/resharper/PsiJavaScript/EcmaScript.svg`
- [ ] `/resharper/PsiJavaScript/Js.svg`; also: `/resharper/expui/PsiJavaScript/Js.svg`
- [ ] `/resharper/PsiJavaScript/JsFunction.svg`
- [ ] `/resharper/PsiJavaScript/JsMsAjaxNs.svg`; also: `/resharper/DotTraceCore/PlainListGroupByNamespace.svg`
- [ ] `/resharper/PsiJavaScript/JsParameter.svg`
- [ ] `/resharper/PsiJavaScript/JsProperty.svg`
- [ ] `/resharper/PsiJavaScript/JsVariable.svg`
- [ ] `/resharper/PsiJavaScript/NPMpackage.svg`
- [ ] `/resharper/PsiJavaScript/TsIndexer.svg`; also: `/resharper/DotCover/CoverageTreeNodeIndexer.svg`
- [ ] `/resharper/PsiJavaScript/TypeScript.svg`
- [ ] `/resharper/PsiMicroservices/EndpointAspnet.svg`; also: `/resharper/expui/PsiMicroservices/EndpointAspnet.svg`
- [ ] `/resharper/PsiMicroservices/RouteParameterConstraint.svg`; also: `/resharper/expui/PsiMicroservices/RouteParameterConstraint.svg`
- [ ] `/resharper/PsiMicroservices/RouteToken.svg`; also: `/resharper/expui/PsiMicroservices/RouteToken.svg`
- [ ] `/resharper/PsiProtobuf/ProtobufOptionPage.svg`; also: `/resharper/expui/PsiProtobuf/ProtobufOptionPage.svg`
- [ ] `/resharper/PsiRazor/Razor.svg`; also: `/resharper/expui/PsiRazor/Razor.svg`
- [ ] `/resharper/PsiRazor/RazorHelperMethod.svg`
- [ ] `/resharper/PsiRazor/RazorHelperMethodVs.svg`
- [ ] `/resharper/PsiRazor/RazorSection.svg`
- [ ] `/resharper/PsiRegExp/RegExp.svg`
- [ ] `/resharper/PsiResx/ResxAssembly.svg`
- [ ] `/resharper/PsiResx/ResxBlobValue.svg`
- [ ] `/resharper/PsiResx/ResxData.svg`
- [ ] `/resharper/PsiResx/ResxFileRefValue.svg`
- [ ] `/resharper/PsiResx/ResxHeader.svg`
- [ ] `/resharper/PsiResx/ResxRoot.svg`
- [ ] `/resharper/PsiResx/ResxStringFormatValue.svg`
- [ ] `/resharper/PsiResx/ResxStringValue.svg`; also: `/resharper/expui/PsiResx/ResxStringValue.svg`

## D48: ReSharper: symbols, projects and files (7 of 8)

- [ ] `/resharper/PsiServices/Empty.svg`
- [ ] `/resharper/PsiServices/HasImplementations.svg`; also: `/resharper/expui/PsiServices/HasImplementations.svg`
- [ ] `/resharper/PsiServices/HasOverrides.svg`; also: `/resharper/expui/PsiServices/HasOverrides.svg`
- [ ] `/resharper/PsiServices/Hides.svg`; also: `/resharper/expui/PsiServices/Hides.svg`
- [ ] `/resharper/PsiServices/HidesAndImplements.svg`; also: `/resharper/expui/PsiServices/HidesAndImplements.svg`
- [ ] `/resharper/PsiServices/Implements.svg`; also: `/resharper/expui/PsiServices/Implements.svg`
- [ ] `/resharper/PsiServices/ImplementsOverDefault.svg`; also: `/resharper/PsiServices/ImplementsWithDefault.svg`, `/resharper/expui/PsiServices/ImplementsOverDefault.svg`, `/resharper/expui/PsiServices/ImplementsWithDefault.svg`
- [ ] `/resharper/PsiServices/Overrides.svg`; also: `/resharper/expui/PsiServices/Overrides.svg`
- [ ] `/resharper/PsiServices/OverridesAndImplements.svg`; also: `/resharper/expui/PsiServices/OverridesAndImplements.svg`
- [ ] `/resharper/PsiServices/QuasiImplements.svg`; also: `/resharper/expui/PsiServices/QuasiImplements.svg`
- [ ] `/resharper/PsiServices/TypeConversionHint.svg`
- [ ] `/resharper/PsiSymbols/AnonymousTypeProperty.svg`; also: `/resharper/expui/PsiSymbols/AnonymousTypeProperty.svg`
- [ ] `/resharper/PsiSymbols/CppSource.svg`; also: `/resharper/expui/PsiSymbols/CppSource.svg`
- [ ] `/resharper/PsiSymbols/DynamicMethod.svg`; also: `/resharper/expui/PsiSymbols/DynamicMethod.svg`
- [ ] `/resharper/PsiSymbols/DynamicProperty.svg`; also: `/resharper/expui/PsiSymbols/DynamicProperty.svg`
- [ ] `/resharper/PsiSymbols/FileShader.svg`; also: `/resharper/expui/PsiSymbols/FileShader.svg`
- [ ] `/resharper/PsiSymbols/GlobalFunction.svg`; also: `/resharper/expui/PsiSymbols/GlobalFunction.svg`
- [ ] `/resharper/PsiSymbols/GlobalVariable.svg`; also: `/resharper/expui/PsiSymbols/GlobalVariable.svg`
- [ ] `/resharper/PsiSymbols/Glsl.svg`; same name: `/resharper/expui/PsiSymbols/GLSL.svg`
- [ ] `/resharper/PsiSymbols/Hlsl.svg`; same name: `/resharper/expui/PsiSymbols/HLSL.svg`
- [ ] `/resharper/PsiSymbols/InterceptedCall.svg`; also: `/resharper/expui/PsiSymbols/InterceptedCall.svg`
- [ ] `/resharper/PsiSymbols/Macro.svg`; also: `/resharper/expui/PsiSymbols/Macro.svg`
- [ ] `/resharper/PsiSymbols/ModifiersLambda.svg`; also: `/resharper/expui/PsiSymbols/ModifiersLambda.svg`
- [ ] `/resharper/PsiSymbols/ModifiersProtected.svg`; also: `/resharper/expui/PsiSymbols/ModifiersProtected.svg`, `/resharper/PsiSymbols/ModifiersProtectedInternal.svg`, `/resharper/expui/PsiSymbols/ModifiersProtectedInternal.svg`
- [ ] `/resharper/PsiSymbols/ModifiersStatic.svg`; also: `/resharper/expui/PsiSymbols/ModifiersStatic.svg`
- [ ] `/resharper/PsiSymbols/ModifiersVirtual.svg`; also: `/resharper/expui/PsiSymbols/ModifiersVirtual.svg`
- [ ] `/resharper/PsiSymbols/Operator.svg`; also: `/resharper/expui/PsiSymbols/Operator.svg`, `/resharper/StructuralSearch/Expression.svg`, `/resharper/expui/StructuralSearch/Expression.svg`
- [ ] `/resharper/PsiSymbols/Pipeline.svg`; also: `/resharper/expui/PsiSymbols/Pipeline.svg`
- [ ] `/resharper/PsiSymbols/Private.svg`; also: `/resharper/expui/PsiSymbols/Private.svg`
- [ ] `/resharper/PsiSymbols/Property.svg`; also: `/resharper/expui/PsiSymbols/Property.svg`
- [ ] `/resharper/PsiSymbols/PropertyWrite.svg`; also: `/resharper/expui/PsiSymbols/PropertyWrite.svg`
- [ ] `/resharper/PsiSymbols/Protected.svg`; also: `/resharper/expui/PsiSymbols/Protected.svg`
- [ ] `/resharper/PsiSymbols/Public.svg`; also: `/resharper/expui/PsiSymbols/Public.svg`
- [ ] `/resharper/PsiSymbols/Reference.svg`; also: `/resharper/expui/PsiSymbols/Reference.svg`
- [ ] `/resharper/PsiSymbols/ShaderGlsl.svg`; also: `/resharper/expui/PsiSymbols/ShaderGlsl.svg`
- [ ] `/resharper/PsiSymbols/ShaderHlsl.svg`; also: `/resharper/expui/PsiSymbols/ShaderHlsl.svg`
- [ ] `/resharper/PsiSymbols/ShaderPass.svg`; also: `/resharper/expui/PsiSymbols/ShaderPass.svg`
- [ ] `/resharper/PsiSymbols/SubShader.svg`; also: `/resharper/expui/PsiSymbols/SubShader.svg`
- [ ] `/resharper/PsiSymbols/SymbolUnitTestSet.svg`; also: `/resharper/expui/PsiSymbols/SymbolUnitTestSet.svg`
- [ ] `/resharper/PsiSymbols/Syntax.svg`; also: `/resharper/expui/PsiSymbols/Syntax.svg`
- [ ] `/resharper/PsiSymbols/SyntheticsGroup.svg`; also: `/resharper/expui/PsiSymbols/SyntheticsGroup.svg`
- [ ] `/resharper/PsiSymbols/SyntheticVariable.svg`; also: `/resharper/expui/PsiSymbols/SyntheticVariable.svg`
- [ ] `/resharper/PsiSymbols/Token.svg`; also: `/resharper/expui/PsiSymbols/Token.svg`

## D49: ReSharper: symbols, projects and files (8 of 8)

- [ ] `/resharper/PsiSymbols/TypeDef.svg`; also: `/resharper/expui/PsiSymbols/TypeDef.svg`
- [ ] `/resharper/PsiSymbols/Typeparameter.svg`; also: `/resharper/expui/PsiSymbols/Typeparameter.svg`
- [ ] `/resharper/PsiSymbols/Union.svg`; also: `/resharper/expui/PsiSymbols/Union.svg`
- [ ] `/resharper/PsiSymbols/UnresolvedField.svg`; also: `/resharper/expui/PsiSymbols/UnresolvedField.svg`
- [ ] `/resharper/PsiSymbols/UnresolvedMethod.svg`; also: `/resharper/expui/PsiSymbols/UnresolvedMethod.svg`
- [ ] `/resharper/PsiVB/VbAnonymousMethod.svg`; also: `/resharper/expui/PsiVB/VbAnonymousMethod.svg`, `/resharper/DotCover/CoverageTreeNodeAnonymousMethod.svg`, `/resharper/expui/DotCover/CoverageTreeNodeAnonymousMethod.svg`
- [ ] `/resharper/PsiVB/Vbasic.svg`; also: `/resharper/expui/PsiVB/Vbasic.svg`
- [ ] `/resharper/PsiVB/VbDelegateFunction.svg`; also: `/resharper/expui/PsiVB/VbDelegateFunction.svg`
- [ ] `/resharper/PsiVB/VbDelegateSub.svg`; also: `/resharper/expui/PsiVB/VbDelegateSub.svg`
- [ ] `/resharper/PsiVB/VbExtensionFunction.svg`; also: `/resharper/expui/PsiVB/VbExtensionFunction.svg`
- [ ] `/resharper/PsiVB/VbExtensionSub.svg`; also: `/resharper/expui/PsiVB/VbExtensionSub.svg`
- [ ] `/resharper/PsiVB/VbFunction.svg`; also: `/resharper/expui/PsiVB/VbFunction.svg`
- [ ] `/resharper/PsiVB/VbPropertyWithParams.svg`; also: `/resharper/expui/PsiVB/VbPropertyWithParams.svg`
- [ ] `/resharper/PsiVB/VbSub.svg`; also: `/resharper/expui/PsiVB/VbSub.svg`
- [ ] `/resharper/PsiWeb/AspDirective.svg`
- [ ] `/resharper/PsiWeb/AspDirectiveAttribute.svg`
- [ ] `/resharper/PsiWeb/AspHtmlTagAttributeValue.svg`
- [ ] `/resharper/PsiXaml/PseudoClass.svg`; also: `/resharper/expui/PsiXaml/PseudoClass.svg`
- [ ] `/resharper/PsiXaml/StyleClass.svg`; also: `/resharper/expui/PsiXaml/StyleClass.svg`
- [ ] `/resharper/PsiXaml/XamlAttachedEvent.svg`; also: `/resharper/expui/PsiXaml/XamlAttachedEvent.svg`
- [ ] `/resharper/PsiXaml/XamlAttachedProperty.svg`; also: `/resharper/expui/PsiXaml/XamlAttachedProperty.svg`
- [ ] `/resharper/PsiXaml/XamlMarkupExtension.svg`; also: `/resharper/expui/PsiXaml/XamlMarkupExtension.svg`
- [ ] `/resharper/PsiXaml/XamlNamespaceAlias.svg`; also: `/resharper/expui/PsiXaml/XamlNamespaceAlias.svg`
- [ ] `/resharper/PsiXaml/XamlPredefinedAttributeElement.svg`; also: `/resharper/expui/PsiXaml/XamlPredefinedAttributeElement.svg`
- [ ] `/resharper/PsiXaml/XamlResource.svg`; also: `/resharper/expui/PsiXaml/XamlResource.svg`
- [ ] `/resharper/PsiXaml/XamlTemplateField.svg`; also: `/resharper/expui/PsiXaml/XamlTemplateField.svg`
- [ ] `/resharper/Templates/FindNavigatorNext.svg`
- [ ] `/resharper/Templates/FindNavigatorNextnext.svg`
- [ ] `/resharper/Templates/FindNavigatorPrevious.svg`
- [ ] `/resharper/Templates/FindNavigatorSearch.svg`
- [ ] `/resharper/UnityGutter/HotMethod.svg`
- [ ] `/resharper/UnityGutter/Odin.svg`; also: `/resharper/expui/UnityGutter/Odin.svg`
- [ ] `/resharper/UnrealBinaryFileTypes/ModuleEngine.svg`; also: `/resharper/expui/UnrealBinaryFileTypes/ModuleEngine.svg`
- [ ] `/resharper/UnrealBinaryFileTypes/ModuleGame.svg`; also: `/resharper/expui/UnrealBinaryFileTypes/ModuleGame.svg`
- [ ] `/resharper/UnrealBinaryFileTypes/PluginEngine.svg`; also: `/resharper/expui/UnrealBinaryFileTypes/PluginEngine.svg`
- [ ] `/resharper/UnrealBinaryFileTypes/PluginGame.svg`; also: `/resharper/expui/UnrealBinaryFileTypes/PluginGame.svg`
- [ ] `/resharper/UnrealBinaryFileTypes/Uasset.svg`; also: `/resharper/expui/UnrealBinaryFileTypes/Uasset.svg`
- [ ] `/resharper/UnrealBinaryFileTypes/Ufont.svg`; also: `/resharper/expui/UnrealBinaryFileTypes/Ufont.svg`
- [ ] `/resharper/UnrealBinaryFileTypes/Umap.svg`; also: `/resharper/expui/UnrealBinaryFileTypes/Umap.svg`
- [ ] `/resharper/UnrealProject/FolderPlugins.svg`; also: `/resharper/expui/UnrealProject/FolderPlugins.svg`
- [ ] `/resharper/UnrealProject/FolderSettings.svg`; also: `/resharper/expui/UnrealProject/FolderSettings.svg`
- [ ] `/resharper/UnrealProject/FolderShaders.svg`; also: `/resharper/expui/UnrealProject/FolderShaders.svg`
- [ ] `/resharper/UnrealProject/FolderUnrealEngine.svg`; also: `/resharper/expui/UnrealProject/FolderUnrealEngine.svg`
- [ ] `/resharper/UnrealProject/FolderUnrealProject.svg`; also: `/resharper/expui/UnrealProject/FolderUnrealProject.svg`

## D50: ReSharper: common, inspections and services (1 of 11)

- [ ] `/resharper/AlteringFeatu/DisplayAlphabetic.svg`
- [ ] `/resharper/AlteringFeatu/DisplayByType.svg`
- [ ] `/resharper/AlteringFeatu/FileHeaderText.svg`; also: `/resharper/expui/AlteringFeatu/FileHeaderText.svg`
- [ ] `/resharper/AlteringFeatu/GeneratedMembers.svg`; also: `/resharper/expui/AlteringFeatu/GeneratedMembers.svg`, `/resharper/FeaturesEnvironmentOptions/GeneratedCode.svg`, `/resharper/expui/FeaturesEnvironmentOptions/GeneratedCode.svg`
- [ ] `/resharper/AlteringFeatu/IconTriangle.svg`
- [ ] `/resharper/Bulb/BulbFrame.svg`
- [ ] `/resharper/Bulb/ContextAction.svg`; also: `/icons/ContextAction(RiderDay).svg`, `/resharper/expui/Bulb/ContextAction.svg`
- [ ] `/resharper/Bulb/DisableBulb.svg`; also: `/resharper/expui/Bulb/DisableBulb.svg`
- [ ] `/resharper/Bulb/GhostBulb.svg`; also: `/resharper/expui/Bulb/GhostBulb.svg`
- [ ] `/resharper/Bulb/OptionsVS.svg`; also: `/resharper/Bulb/ContextActionVS.svg`, `/resharper/expui/Bulb/OptionsVS.svg`, `/resharper/expui/Bulb/ContextActionVS.svg`
- [ ] `/resharper/Bulb/RedBulb.svg`; also: `/resharper/expui/Bulb/RedBulb.svg`
- [ ] `/resharper/Bulb/RedBulbVS.svg`; also: `/resharper/expui/Bulb/RedBulbVS.svg`
- [ ] `/resharper/Bulb/YellowBulb.svg`; also: `/resharper/expui/Bulb/YellowBulb.svg`
- [ ] `/resharper/Bulb/YellowBulbVS.svg`; also: `/resharper/expui/Bulb/YellowBulbVS.svg`
- [ ] `/resharper/CallHierarchy/CalledArrow.svg`; also: `/resharper/expui/CallHierarchy/CalledArrow.svg`
- [ ] `/resharper/CallHierarchy/CalledByArrow.svg`; also: `/resharper/expui/CallHierarchy/CalledByArrow.svg`
- [ ] `/resharper/CallHierarchy/CalledVirtualArrow.svg`
- [ ] `/resharper/CallHierarchy/CallHierarchyRemove.svg`
- [ ] `/resharper/CallHierarchy/Initializer.svg`
- [ ] `/resharper/CallHierarchy/Linq.svg`
- [ ] `/resharper/CallHierarchy/Raise.svg`
- [ ] `/resharper/CodeInsights/InsightApi.svg`
- [ ] `/resharper/CodeInsights/InsightExtension.svg`
- [ ] `/resharper/CodeInsights/InsightIL.svg`
- [ ] `/resharper/CodeInsights/InsightImplementation.svg`
- [ ] `/resharper/CodeInsights/InsightInferredType.svg`
- [ ] `/resharper/CodeInsights/InsightInstances.svg`
- [ ] `/resharper/CodeInsights/InsightIssue.svg`
- [ ] `/resharper/CodeInsights/InsightNavigate.svg`
- [ ] `/resharper/CodeInsights/InsightReference.svg`
- [ ] `/resharper/CodeInsights/InsightSize.svg`
- [ ] `/resharper/CodeInsights/InsightUser.svg`
- [ ] `/resharper/CodeInsights/InsightWait.svg`
- [ ] `/resharper/Common/Abort.svg`; also: `/resharper/UnitTesting/Kill.svg`
- [ ] `/resharper/Common/AddMissing.svg`; also: `/resharper/expui/Common/AddMissing.svg`
- [ ] `/resharper/Common/AIMain12.svg` (12×12); same name: `/resharper/Common/AIMain16.svg`
- [ ] `/resharper/Common/AIMain12Disabled.svg` (12×12)
- [ ] `/resharper/Common/AIMenus12.svg` (12×12)
- [ ] `/resharper/Common/AIStatus16.svg`
- [ ] `/resharper/Common/Appearance.svg`; also: `/resharper/expui/Common/Appearance.svg`
- [ ] `/resharper/Common/Backward.svg`
- [ ] `/resharper/Common/BulbYellow.svg`

## D51: ReSharper: common, inspections and services (2 of 11)

- [ ] `/resharper/Common/Cleanup.svg`; also: `/resharper/expui/Common/Cleanup.svg`
- [ ] `/resharper/Common/ClearSearch.svg`; also: `/resharper/expui/Common/ClearSearch.svg`
- [ ] `/resharper/Common/Close.svg`; also: `/resharper/expui/Common/Close.svg`
- [ ] `/resharper/Common/CloseTabStripItem.svg`; also: `/resharper/DotTraceCore/PlainListGroupByNone.svg`
- [ ] `/resharper/Common/Clr.svg`
- [ ] `/resharper/Common/CollapseAll.svg`; also: `/resharper/expui/Common/CollapseAll.svg`
- [ ] `/resharper/Common/ColorSelection16x16.svg`
- [ ] `/resharper/Common/Components.svg`; also: `/resharper/expui/Common/Components.svg`
- [ ] `/resharper/Common/CQRS.svg`; also: `/resharper/expui/Common/CQRS.svg`
- [ ] `/resharper/Common/CreateBookmark.svg`
- [ ] `/resharper/Common/CreateUnitTest.svg`
- [ ] `/resharper/Common/Debug.svg`; also: `/resharper/expui/Common/Debug.svg`
- [ ] `/resharper/Common/DotCoverExecute.svg`
- [ ] `/resharper/Common/DotMemoryExecute.svg`
- [ ] `/resharper/Common/DotTraceExecute.svg`
- [ ] `/resharper/Common/Duplicate.svg`; also: `/resharper/expui/Common/Duplicate.svg`
- [ ] `/resharper/Common/Edit0.svg`
- [ ] `/resharper/Common/ErrorLarge.svg`
- [ ] `/resharper/Common/ErrorOff.svg`; also: `/resharper/StructuralSearch/SeverityNone.svg`
- [ ] `/resharper/Common/ErrorOn.svg`
- [ ] `/resharper/Common/ErrorRead.svg`
- [ ] `/resharper/Common/ErrorSubmit.svg`
- [ ] `/resharper/Common/ExpandableMenuItemTailGlyph.svg`; also: `/resharper/expui/Common/ExpandableMenuItemTailGlyph.svg`
- [ ] `/resharper/Common/ExpandAll.svg`; also: `/resharper/expui/Common/ExpandAll.svg`; sister: actions/navigation/expand-all
- [ ] `/resharper/Common/FindWindow.svg`; also: `/resharper/expui/Common/FindWindow.svg`
- [ ] `/resharper/Common/FlagChecked.svg`; also: `/resharper/expui/Common/FlagChecked.svg`
- [ ] `/resharper/Common/FlagUnchecked.svg`; also: `/resharper/expui/Common/FlagUnchecked.svg`
- [ ] `/resharper/Common/GraphML.svg`
- [ ] `/resharper/Common/Hourglass.svg`; also: `/resharper/expui/Common/Hourglass.svg`
- [ ] `/resharper/Common/Ignore.svg`; also: `/resharper/expui/Common/Ignore.svg`, `/resharper/UnitTesting/StatusIgnored.svg`, `/resharper/expui/UnitTesting/StatusIgnored.svg`
- [ ] `/resharper/Common/Inline.svg`; also: `/resharper/expui/Common/Inline.svg`
- [ ] `/resharper/Common/Junie.svg`; also: `/resharper/expui/Common/Junie.svg`
- [ ] `/resharper/Common/MenuItemCheck.svg`; also: `/resharper/expui/Common/MenuItemCheck.svg`
- [ ] `/resharper/Common/MessageCritical.svg`
- [ ] `/resharper/Common/MessageInfo.svg`
- [ ] `/resharper/Common/MessageWarning.svg`
- [ ] `/resharper/Common/Modified.svg`; also: `/resharper/expui/Common/Modified.svg`; sister: emblems/modified
- [ ] `/resharper/Common/MultiChat.svg`
- [ ] `/resharper/Common/NativeModule.svg`
- [ ] `/resharper/Common/NativeProcess.svg`
- [ ] `/resharper/Common/PinnedTabStripItem.svg`
- [ ] `/resharper/Common/Pointer.svg`; also: `/resharper/expui/Common/Pointer.svg`

## D52: ReSharper: common, inspections and services (3 of 11)

- [ ] `/resharper/Common/ProcessExplorer.svg`
- [ ] `/resharper/Common/ProcessHierarchy.svg`
- [ ] `/resharper/Common/QuickSearch.svg`; also: `/resharper/expui/Common/QuickSearch.svg`
- [ ] `/resharper/Common/RasterImage.svg`
- [ ] `/resharper/Common/ReSharperInProcess.svg`
- [ ] `/resharper/Common/ReSharperInProcessLarge.svg` (21×21)
- [ ] `/resharper/Common/ReSharperOutOfProcess.svg`
- [ ] `/resharper/Common/ReSharperOutOfProcessLarge.svg` (21×21)
- [ ] `/resharper/Common/ResizeCornerLeft.svg`
- [ ] `/resharper/Common/ResizeCornerRight.svg` (11×11); also: `/resharper/expui/Common/ResizeCornerRight.svg`
- [ ] `/resharper/Common/ScanText.svg`
- [ ] `/resharper/Common/Send.svg`
- [ ] `/resharper/Common/SendDisabled.svg`
- [ ] `/resharper/Common/ShowOverflowTabStripItems.svg`
- [ ] `/resharper/Common/ShowRecentTabStripItems.svg`
- [ ] `/resharper/Common/Substitute.svg`
- [ ] `/resharper/Common/SuggestRefactoring.svg`
- [ ] `/resharper/Common/TextSearch.svg`
- [ ] `/resharper/Common/ToolWindowDebug.svg`
- [ ] `/resharper/Common/TransparentNothing.svg`
- [ ] `/resharper/Common/Unpin.svg`; also: `/resharper/expui/Common/Unpin.svg`
- [ ] `/resharper/Common/UnpinnedTabStripItem.svg`
- [ ] `/resharper/Common/View.svg`; also: `/resharper/expui/Common/View.svg`
- [ ] `/resharper/Common/VisualStudio.svg`; sister: apps/visual-studio
- [ ] `/resharper/Common/Warning5.svg`
- [ ] `/resharper/Common/XPS.svg`
- [ ] `/resharper/Daemon/Recursion.svg`; also: `/resharper/expui/Daemon/Recursion.svg`
- [ ] `/resharper/Daemon/RecursionInPartialCall.svg`; also: `/resharper/expui/Daemon/RecursionInPartialCall.svg`
- [ ] `/resharper/Daemon/RecursionProblematic.svg`; also: `/resharper/expui/Daemon/RecursionProblematic.svg`
- [ ] `/resharper/Debugger/ForceRunToCursor.svg`
- [ ] `/resharper/Debugger/ForceStepInto.svg`
- [ ] `/resharper/Debugger/ForceStepOver.svg`
- [ ] `/resharper/Debugger/SetNextStatement.svg`; also: `/resharper/expui/Debugger/SetNextStatement.svg`
- [ ] `/resharper/Debugger/SmartStepInto.svg`
- [ ] `/resharper/Dfa/DfaCollection.svg`
- [ ] `/resharper/Dfa/DfaFrom.svg`; also: `/resharper/expui/Dfa/DfaFrom.svg`
- [ ] `/resharper/Dfa/DfaLambda.svg`
- [ ] `/resharper/Dfa/DfaTo.svg`; also: `/resharper/expui/Dfa/DfaTo.svg`
- [ ] `/resharper/Diagramming/ArchScrollDown.svg`
- [ ] `/resharper/Diagramming/ArchScrollUp.svg`
- [ ] `/resharper/Diagramming/CollapseGraph.svg`
- [ ] `/resharper/Diagramming/DiagramTypeDependency.svg`; also: `/resharper/expui/Diagramming/DiagramTypeDependency.svg`

## D53: ReSharper: common, inspections and services (4 of 11)

- [ ] `/resharper/Diagramming/ExpandGraph.svg`
- [ ] `/resharper/Diagramming/GraphDiff.svg`
- [ ] `/resharper/Diagramming/PossiblePaths.svg`
- [ ] `/resharper/Diagramming/SaveGraph.svg`
- [ ] `/resharper/Diagramming/ScrollLeft.svg`
- [ ] `/resharper/Diagramming/ScrollRight.svg`
- [ ] `/resharper/ErrorStripe/ErrorStripeError.svg`
- [ ] `/resharper/ErrorStripe/errorStripeErrorPartial.svg` (13×13)
- [ ] `/resharper/ErrorStripe/ErrorStripeFindNext.svg`
- [ ] `/resharper/ErrorStripe/ErrorStripeInvalid.svg`
- [ ] `/resharper/ErrorStripe/ErrorStripeOff.svg`
- [ ] `/resharper/ErrorStripe/ErrorStripeOK.svg`
- [ ] `/resharper/ErrorStripe/errorStripeOKPartial.svg` (13×13)
- [ ] `/resharper/ErrorStripe/ErrorStripeRunning.svg`
- [ ] `/resharper/ErrorStripe/ErrorStripeWarning.svg`
- [ ] `/resharper/ErrorStripe/errorStripeWarningPartial.svg` (13×13)
- [ ] `/resharper/ErrorStripe/PushToHintOff.svg` (13×13)
- [ ] `/resharper/ErrorStripe/PushToHintOn.svg` (13×13)
- [ ] `/resharper/FeaturesCommon/MergeOccurrencesInFeaturesCommon.svg`; also: `/resharper/expui/FeaturesCommon/MergeOccurrencesInFeaturesCommon.svg`
- [ ] `/resharper/FeaturesCommon/UsageHandles.svg`
- [ ] `/resharper/FeaturesCommon/UserTemplates.svg`; also: `/resharper/Services/PersonalSolutionTemplates.svg`
- [ ] `/resharper/FeaturesDiagramming/Aggregation.svg`; sister: actions/uml/aggregation
- [ ] `/resharper/FeaturesDiagramming/GroupingFolder.svg`
- [ ] `/resharper/FeaturesDiagramming/GroupingNamespace.svg`
- [ ] `/resharper/FeaturesDiagramming/GroupingNone.svg`
- [ ] `/resharper/FeaturesDiagramming/Return.svg`
- [ ] `/resharper/FeaturesDiagramming/TypeLayout.svg`; also: `/resharper/expui/FeaturesDiagramming/TypeLayout.svg`
- [ ] `/resharper/FeaturesEnvironment/CacheNotifierGlyph.svg`
- [ ] `/resharper/FeaturesEnvironment/MoveLiveTemplate.svg`
- [ ] `/resharper/FeaturesEnvironment/NAEnvironment.svg`
- [ ] `/resharper/FeaturesEnvironment/Tip.svg`
- [ ] `/resharper/FeaturesEnvironment/TypeLayoutAlt.svg`; also: `/resharper/expui/FeaturesEnvironment/TypeLayoutAlt.svg`
- [ ] `/resharper/FeaturesEnvironment/VulnerabilityCritical.svg`; also: `/resharper/expui/FeaturesEnvironment/VulnerabilityCritical.svg`
- [ ] `/resharper/FeaturesEnvironment/VulnerabilityLow.svg`; also: `/resharper/expui/FeaturesEnvironment/VulnerabilityLow.svg`
- [ ] `/resharper/FeaturesEnvironment/VulnerabilityMedium.svg`; also: `/resharper/expui/FeaturesEnvironment/VulnerabilityMedium.svg`
- [ ] `/resharper/FeaturesEnvironmentOptions/BracesLayout.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/BracesLayout.svg`
- [ ] `/resharper/FeaturesEnvironmentOptions/CodeInspections.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/CodeInspections.svg`
- [ ] `/resharper/FeaturesEnvironmentOptions/CodeStyle.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/CodeStyle.svg`
- [ ] `/resharper/FeaturesEnvironmentOptions/FormattingStyle.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/FormattingStyle.svg`
- [ ] `/resharper/FeaturesEnvironmentOptions/GlobalAnalysis.svg`
- [ ] `/resharper/FeaturesEnvironmentOptions/NamingConvention.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/NamingConvention.svg`
- [ ] `/resharper/FeaturesEnvironmentOptions/Persistence.svg`

## D54: ReSharper: common, inspections and services (5 of 11)

- [ ] `/resharper/FeaturesEnvironmentOptions/Quickfixes.svg`
- [ ] `/resharper/FeaturesEnvironmentOptions/StringFormat.svg`
- [ ] `/resharper/FeaturesEnvironmentOptions/TypeMembersLayout.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/TypeMembersLayout.svg`
- [ ] `/resharper/FeaturesEnvironmentOptions/UsingDirectives.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/UsingDirectives.svg`
- [ ] `/resharper/FeaturesEnvironmentOptions/ValueAnalysis.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/ValueAnalysis.svg`
- [ ] `/resharper/FeaturesFinding/FindNullableWarningSuppressions.svg`; also: `/resharper/expui/FeaturesFinding/FindNullableWarningSuppressions.svg`
- [ ] `/resharper/FeaturesFinding/SearchOptionsPage.svg`; also: `/resharper/expui/FeaturesFinding/SearchOptionsPage.svg`
- [ ] `/resharper/FeaturesInspections/AllMembers.svg`
- [ ] `/resharper/FeaturesInspections/AnonymousBookmark.svg`
- [ ] `/resharper/FeaturesInspections/AnonymousBookmarkNew.svg`
- [ ] `/resharper/FeaturesInspections/AnonymousBookmarkNewGray.svg`
- [ ] `/resharper/FeaturesInspections/Bookmark0.svg`
- [ ] `/resharper/FeaturesInspections/Bookmark1.svg`
- [ ] `/resharper/FeaturesInspections/Bookmark2.svg`; also: `/resharper/DotTraceCore/UseSecondSnapshot.svg`
- [ ] `/resharper/FeaturesInspections/Bookmark3.svg`
- [ ] `/resharper/FeaturesInspections/Bookmark4.svg`
- [ ] `/resharper/FeaturesInspections/Bookmark5.svg`
- [ ] `/resharper/FeaturesInspections/Bookmark6.svg`
- [ ] `/resharper/FeaturesInspections/Bookmark7.svg`
- [ ] `/resharper/FeaturesInspections/Bookmark8.svg`
- [ ] `/resharper/FeaturesInspections/Bookmark9.svg`
- [ ] `/resharper/FeaturesInspections/Embedded.svg`
- [ ] `/resharper/FeaturesInspections/Enregion.svg`
- [ ] `/resharper/FeaturesInspections/ExcludeLibraryElement.svg`; also: `/resharper/expui/FeaturesInspections/ExcludeLibraryElement.svg`
- [ ] `/resharper/FeaturesInspections/FileStructureToolWindow.svg`
- [ ] `/resharper/FeaturesInspections/Final.svg`
- [ ] `/resharper/FeaturesInspections/ImplHierarchy.svg`; also: `/resharper/expui/FeaturesInspections/ImplHierarchy.svg`
- [ ] `/resharper/FeaturesInspections/InlineCollapse.svg`
- [ ] `/resharper/FeaturesInspections/InlineDelete.svg`
- [ ] `/resharper/FeaturesInspections/InlineExpand.svg`
- [ ] `/resharper/FeaturesInspections/Invocation.svg`; also: `/resharper/expui/FeaturesInspections/Invocation.svg`
- [ ] `/resharper/FeaturesInspections/LeafInterface.svg`; also: `/resharper/expui/FeaturesInspections/LeafInterface.svg`
- [ ] `/resharper/FeaturesInspections/Local.svg`
- [ ] `/resharper/FeaturesInspections/Outarg.svg`
- [ ] `/resharper/FeaturesInspections/Outpar.svg`
- [ ] `/resharper/FeaturesInspections/RaiserAccessor.svg`
- [ ] `/resharper/FeaturesInspections/RemoveAllUnusedReferences.svg`
- [ ] `/resharper/FeaturesInspections/RemoveSelectedReference.svg`
- [ ] `/resharper/FeaturesInspections/Screw.svg`
- [ ] `/resharper/FeaturesInspections/ShowUnusedReferences.svg`
- [ ] `/resharper/FeaturesInspections/ToggleMembers.svg`
- [ ] `/resharper/FeaturesInspections/Unsupported.svg`

## D55: ReSharper: common, inspections and services (6 of 11)

- [ ] `/resharper/FeaturesInspections/VirtualMembers.svg`
- [ ] `/resharper/FeaturesIntellisense/CodeCompletionPage.svg`; also: `/resharper/expui/FeaturesIntellisense/CodeCompletionPage.svg`
- [ ] `/resharper/FeaturesIntellisense/CompletionAppearance.svg`; also: `/resharper/expui/FeaturesIntellisense/CompletionAppearance.svg`
- [ ] `/resharper/FeaturesIntellisense/EditorOptionsPage.svg`; also: `/resharper/expui/FeaturesIntellisense/EditorOptionsPage.svg`
- [ ] `/resharper/FeaturesIntellisense/IntellisenseAutopopupPage.svg`; also: `/resharper/expui/FeaturesIntellisense/IntellisenseAutopopupPage.svg`
- [ ] `/resharper/FeaturesIntellisense/IntellisenseCompletingCharsPage.svg`; also: `/resharper/expui/FeaturesIntellisense/IntellisenseCompletingCharsPage.svg`
- [ ] `/resharper/FeaturesIntellisense/IntellisensePage.svg`; also: `/resharper/SolBuilderDuo/SolBuilderDuoEnableHeuristics.svg`, `/resharper/expui/FeaturesIntellisense/IntellisensePage.svg`, `/resharper/expui/SolBuilderDuo/SolBuilderDuoEnableHeuristics.svg`
- [ ] `/resharper/FeaturesIntellisense/NuGetIntelliSenseItem.svg`
- [ ] `/resharper/FeaturesIntellisense/ParameterInfoPage.svg`; also: `/resharper/expui/FeaturesIntellisense/ParameterInfoPage.svg`
- [ ] `/resharper/FeaturesInternal/CodeBehindToolWindow.svg`
- [ ] `/resharper/FeaturesInternal/QuickStartToolWindow.svg`; also: `/resharper/FeaturesInternal/TypeBrowserToolWindow.svg`
- [ ] `/resharper/FeaturesWebOptions/AspNetOptionPage.svg`; also: `/resharper/expui/FeaturesWebOptions/AspNetOptionPage.svg`
- [ ] `/resharper/FeaturesWebOptions/CssOptionPage.svg`
- [ ] `/resharper/FeaturesWebOptions/JsonOptionPage.svg`; also: `/resharper/expui/FeaturesWebOptions/JsonOptionPage.svg`
- [ ] `/resharper/GrammarAndSpelling/Grammar.svg`; also: `/resharper/expui/GrammarAndSpelling/Grammar.svg`
- [ ] `/resharper/GrammarAndSpelling/SpellingGeneral.svg`; also: `/resharper/SolBuilderDuo/SolBuilderDuoBuildPolicy.svg`, `/resharper/FeaturesIntellisense/IntellisenseGeneral.svg`, `/resharper/expui/GrammarAndSpelling/SpellingGeneral.svg`, `/resharper/expui/SolBuilderDuo/SolBuilderDuoBuildPolicy.svg`, `/resharper/expui/FeaturesIntellisense/IntellisenseGeneral.svg`
- [ ] `/resharper/Ide/SearchResultsWindow.svg`; also: `/resharper/UnitTestingFeature/Trace.svg`
- [ ] `/resharper/IntentionsAsp/MasterPage.svg`
- [ ] `/resharper/JavaScript/Jasmine.svg`; same name: `/resharper/UnitTestingJavaScript/Jasmine.svg`
- [ ] `/resharper/JavaScript/Mocha.svg`
- [ ] `/resharper/JavaScript/NodeJS.svg`
- [ ] `/resharper/JavaScript/PhantomJS.svg`
- [ ] `/resharper/JavaScript/Qunit.svg`; same name: `/resharper/UnitTestingJavaScript/Qunit.svg`
- [ ] `/resharper/LocalHistory/DiffVS.svg`
- [ ] `/resharper/QuickFixesCss/QuickFixeInfo.svg`
- [ ] `/resharper/RefactoringsInplace/AddedParameter.svg`
- [ ] `/resharper/RefactoringsInplace/RemovedParameter.svg`
- [ ] `/resharper/RegExp/Compiled.svg`; also: `/resharper/CommonFeaturesOptions/BuildScripts.svg`
- [ ] `/resharper/RegExp/CultureInvariant.svg`; same name: `/resharper/Services118n/CultureInvariant.svg`, `/resharper/expui/Services118n/CultureInvariant.svg`
- [ ] `/resharper/RegExp/EcmaCompliance.svg`
- [ ] `/resharper/RegExp/ExplicitCapture.svg`
- [ ] `/resharper/RegExp/IgnoreCase.svg`
- [ ] `/resharper/RegExp/IgnorePatternWhitespace.svg`
- [ ] `/resharper/RegExp/Multiline.svg`; also: `/resharper/expui/RegExp/Multiline.svg`
- [ ] `/resharper/RegExp/RightToLeft.svg`; also: `/resharper/Refactorings/Subexpression.svg`
- [ ] `/resharper/RegExp/SingleLine.svg`
- [ ] `/resharper/ReSpeller/ReSpellerIcon.svg`; also: `/resharper/expui/ReSpeller/ReSpellerIcon.svg`, `/resharper/GrammarAndSpelling/ReSpellerIcon.svg`, `/resharper/expui/GrammarAndSpelling/ReSpellerIcon.svg`
- [ ] `/resharper/RunMarkers/DebugThis.svg`; also: `/resharper/expui/RunMarkers/DebugThis.svg`
- [ ] `/resharper/RunMarkers/RunThis.svg`; also: `/resharper/UnitTesting/RunTest.svg`, `/resharper/expui/RunMarkers/RunThis.svg`, `/resharper/expui/UnitTesting/RunTest.svg`
- [ ] `/resharper/Services/AnalyzeThis.svg`
- [ ] `/resharper/Services/Base.svg`; sister: actions/code/base
- [ ] `/resharper/Services/FileStorage.svg`

## D56: ReSharper: common, inspections and services (7 of 11)

- [ ] `/resharper/Services/FileTemplate.svg`
- [ ] `/resharper/Services/FindResultsToolWindow.svg`
- [ ] `/resharper/Services/Hierarchy.svg`; also: `/resharper/expui/Services/Hierarchy.svg`
- [ ] `/resharper/Services/InspectionToolWindow.svg`
- [ ] `/resharper/Services/LiveTemplate.svg`; also: `/resharper/expui/Services/LiveTemplate.svg`
- [ ] `/resharper/Services/PointForExceptionsFromTracker.svg`; also: `/resharper/SolBuilderDuo/SolBuilderDuoRunningBuildWarning.svg`
- [ ] `/resharper/Services/PredefinedTemplates.svg`
- [ ] `/resharper/Services/Recursion2.svg`; also: `/resharper/expui/Services/Recursion2.svg`
- [ ] `/resharper/Services/RecursionInFeatures.svg`
- [ ] `/resharper/Services/ScopeGlobal.svg`
- [ ] `/resharper/Services/ScrollDown.svg`
- [ ] `/resharper/Services/ScrollUp.svg`
- [ ] `/resharper/Services/SharedSolutionTemplates.svg`
- [ ] `/resharper/Services/StackTraceExplorerToolWindow.svg`; also: `/resharper/expui/Services/StackTraceExplorerToolWindow.svg`
- [ ] `/resharper/Services/Subtypes.svg`; also: `/resharper/expui/Services/Subtypes.svg`
- [ ] `/resharper/Services/Supertypes.svg`; also: `/resharper/expui/Services/Supertypes.svg`
- [ ] `/resharper/Services/SurroundTemplate.svg`; also: `/resharper/expui/Services/SurroundTemplate.svg`
- [ ] `/resharper/Services/SyncCaretToView.svg`
- [ ] `/resharper/Services/SyncViewToCaret.svg`
- [ ] `/resharper/Services118n/BaseCulture.svg`; also: `/resharper/expui/Services118n/BaseCulture.svg`
- [ ] `/resharper/Services118n/SpecificAndBaseCulture.svg`; also: `/resharper/expui/Services118n/SpecificAndBaseCulture.svg`
- [ ] `/resharper/Services118n/SpecificCulture.svg`; also: `/resharper/expui/Services118n/SpecificCulture.svg`
- [ ] `/resharper/ServicesAsp/AspCode.svg`
- [ ] `/resharper/ServicesAsp/AspCodeDataBinding.svg`
- [ ] `/resharper/ServicesAsp/AspCodeExpression.svg`
- [ ] `/resharper/ServicesAsp/AspCodeHtmlEncodedDataBinding.svg`
- [ ] `/resharper/ServicesAsp/AspCodeHtmlEncoding.svg`
- [ ] `/resharper/ServicesAsp/AspCodeRegular.svg`
- [ ] `/resharper/ServicesAsp/ScopeAsp.svg`; also: `/resharper/ServicesAspVB/ScopeAspvb.svg`, `/resharper/expui/ServicesAsp/ScopeAsp.svg`, `/resharper/ServicesAspCSharp/ScopeAspcs.svg`, `/resharper/expui/ServicesAspVB/ScopeAspvb.svg`, `/resharper/expui/ServicesAspCSharp/ScopeAspcs.svg`
- [ ] `/resharper/ServicesHtml/HtmlTagAttributeIcon.svg`
- [ ] `/resharper/ServicesHtml/HtmlTagAttributeValueIcon.svg`
- [ ] `/resharper/ServicesHtml/HtmlTagIcon.svg`
- [ ] `/resharper/ServicesNavigation/UsageArrayCreation.svg`; also: `/resharper/expui/ServicesNavigation/UsageArrayCreation.svg`
- [ ] `/resharper/ServicesNavigation/UsageAttribute.svg`; also: `/resharper/expui/ServicesNavigation/UsageAttribute.svg`
- [ ] `/resharper/ServicesNavigation/UsageBase.svg`; also: `/resharper/expui/ServicesNavigation/UsageBase.svg`
- [ ] `/resharper/ServicesNavigation/UsageCatchClause.svg`; also: `/resharper/expui/ServicesNavigation/UsageCatchClause.svg`
- [ ] `/resharper/ServicesNavigation/UsageCompilerRelated.svg`; also: `/resharper/expui/ServicesNavigation/UsageCompilerRelated.svg`
- [ ] `/resharper/ServicesNavigation/UsageConstantDeclaration.svg`; also: `/resharper/expui/ServicesNavigation/UsageConstantDeclaration.svg`
- [ ] `/resharper/ServicesNavigation/UsageConstraint.svg`; also: `/resharper/expui/ServicesNavigation/UsageConstraint.svg`
- [ ] `/resharper/ServicesNavigation/UsageConversionType.svg`; also: `/resharper/expui/ServicesNavigation/UsageConversionType.svg`
- [ ] `/resharper/ServicesNavigation/UsageDefault.svg`; also: `/resharper/expui/ServicesNavigation/UsageDefault.svg`
- [ ] `/resharper/ServicesNavigation/UsageDocumentation.svg`; also: `/resharper/expui/ServicesNavigation/UsageDocumentation.svg`

## D57: ReSharper: common, inspections and services (8 of 11)

- [ ] `/resharper/ServicesNavigation/UsageExtendedType.svg`; also: `/resharper/expui/ServicesNavigation/UsageExtendedType.svg`
- [ ] `/resharper/ServicesNavigation/UsageExtensionMethod.svg`; also: `/resharper/expui/ServicesNavigation/UsageExtensionMethod.svg`
- [ ] `/resharper/ServicesNavigation/UsageFieldTypeDeclaration.svg`; also: `/resharper/expui/ServicesNavigation/UsageFieldTypeDeclaration.svg`
- [ ] `/resharper/ServicesNavigation/UsageIniFile.svg`; also: `/resharper/expui/ServicesNavigation/UsageIniFile.svg`
- [ ] `/resharper/ServicesNavigation/UsageInstanceCreation.svg`; also: `/resharper/expui/ServicesNavigation/UsageInstanceCreation.svg`
- [ ] `/resharper/ServicesNavigation/UsageInterface.svg`; also: `/resharper/expui/ServicesNavigation/UsageInterface.svg`
- [ ] `/resharper/ServicesNavigation/UsageInUsings.svg`; also: `/resharper/expui/ServicesNavigation/UsageInUsings.svg`
- [ ] `/resharper/ServicesNavigation/UsageInvocation.svg`; also: `/resharper/expui/ServicesNavigation/UsageInvocation.svg`
- [ ] `/resharper/ServicesNavigation/UsageLocalVariableDeclaration.svg`; also: `/resharper/expui/ServicesNavigation/UsageLocalVariableDeclaration.svg`
- [ ] `/resharper/ServicesNavigation/UsageMethod.svg`; also: `/resharper/expui/ServicesNavigation/UsageMethod.svg`
- [ ] `/resharper/ServicesNavigation/UsageMethodParameterDeclaration.svg`; also: `/resharper/expui/ServicesNavigation/UsageMethodParameterDeclaration.svg`
- [ ] `/resharper/ServicesNavigation/UsageNestedClassAccess.svg`; also: `/resharper/expui/ServicesNavigation/UsageNestedClassAccess.svg`
- [ ] `/resharper/ServicesNavigation/UsageOther.svg`; also: `/resharper/expui/ServicesNavigation/UsageOther.svg`
- [ ] `/resharper/ServicesNavigation/UsagePatternChecking.svg`; also: `/resharper/expui/ServicesNavigation/UsagePatternChecking.svg`
- [ ] `/resharper/ServicesNavigation/UsagePropertyTypeDeclaration.svg`; also: `/resharper/expui/ServicesNavigation/UsagePropertyTypeDeclaration.svg`
- [ ] `/resharper/ServicesNavigation/UsageRead.svg`; also: `/resharper/expui/ServicesNavigation/UsageRead.svg`
- [ ] `/resharper/ServicesNavigation/UsageReadWrite.svg`; also: `/resharper/expui/ServicesNavigation/UsageReadWrite.svg`
- [ ] `/resharper/ServicesNavigation/UsageRecursion.svg`; also: `/resharper/expui/ServicesNavigation/UsageRecursion.svg`
- [ ] `/resharper/ServicesNavigation/UsageRecursionPartialCall.svg`; also: `/resharper/expui/ServicesNavigation/UsageRecursionPartialCall.svg`
- [ ] `/resharper/ServicesNavigation/UsageRecursionProblematic.svg`; also: `/resharper/expui/ServicesNavigation/UsageRecursionProblematic.svg`
- [ ] `/resharper/ServicesNavigation/UsageReturnType.svg`; also: `/resharper/expui/ServicesNavigation/UsageReturnType.svg`
- [ ] `/resharper/ServicesNavigation/UsageStaticClassMemberAccess.svg`; also: `/resharper/expui/ServicesNavigation/UsageStaticClassMemberAccess.svg`
- [ ] `/resharper/ServicesNavigation/UsageString.svg`; also: `/resharper/expui/ServicesNavigation/UsageString.svg`
- [ ] `/resharper/ServicesNavigation/UsageStruct.svg`; also: `/resharper/expui/ServicesNavigation/UsageStruct.svg`
- [ ] `/resharper/ServicesNavigation/UsageTag.svg`; also: `/resharper/expui/ServicesNavigation/UsageTag.svg`
- [ ] `/resharper/ServicesNavigation/UsageTest.svg`; also: `/resharper/expui/ServicesNavigation/UsageTest.svg`
- [ ] `/resharper/ServicesNavigation/UsageTupleComponent.svg`; also: `/resharper/expui/ServicesNavigation/UsageTupleComponent.svg`
- [ ] `/resharper/ServicesNavigation/UsageTypeArgument.svg`; also: `/resharper/expui/ServicesNavigation/UsageTypeArgument.svg`
- [ ] `/resharper/ServicesNavigation/UsageTypeConversions.svg`; also: `/resharper/expui/ServicesNavigation/UsageTypeConversions.svg`
- [ ] `/resharper/ServicesNavigation/UsageTypeOf.svg`; also: `/resharper/expui/ServicesNavigation/UsageTypeOf.svg`
- [ ] `/resharper/ServicesNavigation/UsageUnitTestOverlay.svg`; also: `/resharper/expui/ServicesNavigation/UsageUnitTestOverlay.svg`
- [ ] `/resharper/ServicesNavigation/UsageVBHandles.svg`; also: `/resharper/expui/ServicesNavigation/UsageVBHandles.svg`, `/resharper/ServicesNavigation/UsageEventDeclaration.svg`, `/resharper/expui/ServicesNavigation/UsageEventDeclaration.svg`
- [ ] `/resharper/ServicesNavigation/UsageWrite.svg`; also: `/resharper/expui/ServicesNavigation/UsageWrite.svg`
- [ ] `/resharper/ServicesRazor/RazorBaseType.svg`
- [ ] `/resharper/ServicesRazor/RazorCodeBlock.svg`
- [ ] `/resharper/ServicesRazor/RazorImplicitExpression.svg`
- [ ] `/resharper/ServicesRazor/RazorLineMarkup.svg`
- [ ] `/resharper/ServicesRazor/RazorNamespaceImport.svg`
- [ ] `/resharper/SolutionAnalysis/AnalysingWarnings1.svg`; also: `/resharper/SolutionAnalysis/AnalysingWarnings2.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings3.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings4.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings5.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings6.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings7.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings8.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings9.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings1.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings2.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings3.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings4.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings5.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings6.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings7.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings8.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings9.svg`
- [ ] `/resharper/SolutionAnalysis/AnalysisOff.svg`; also: `/resharper/expui/SolutionAnalysis/AnalysisOff.svg`
- [ ] `/resharper/SolutionAnalysis/AnalyzingErrors1.svg`; also: `/resharper/SolutionAnalysis/AnalyzingErrors2.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors3.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors4.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors5.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors6.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors7.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors8.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors9.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors1.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors2.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors3.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors4.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors5.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors6.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors7.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors8.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors9.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationErrors1.svg`

## D58: ReSharper: common, inspections and services (9 of 11)

- [ ] `/resharper/SolutionAnalysis/AnimationErrors2.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationErrors3.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationErrors4.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationErrors5.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationErrors6.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationErrors7.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationErrors8.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationLoading1.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationLoading2.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationLoading3.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationLoading4.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationLoading5.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationLoading6.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationLoading7.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationLoading8.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationNoErrors1.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationNoErrors2.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationNoErrors3.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationNoErrors4.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationNoErrors5.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationNoErrors6.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationNoErrors7.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationNoErrors8.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationWarnings1.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationWarnings2.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationWarnings3.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationWarnings4.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationWarnings5.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationWarnings6.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationWarnings7.svg`
- [ ] `/resharper/SolutionAnalysis/AnimationWarnings8.svg`
- [ ] `/resharper/SolutionAnalysis/CacheLocked.svg`; also: `/resharper/expui/SolutionAnalysis/CacheLocked.svg`
- [ ] `/resharper/SolutionAnalysis/ErrorsGroupNode.svg`
- [ ] `/resharper/SolutionAnalysis/FilterIssues.svg`
- [ ] `/resharper/SolutionAnalysis/FinishedWarningsSwea.svg`; also: `/resharper/expui/SolutionAnalysis/FinishedWarningsSwea.svg`
- [ ] `/resharper/SolutionAnalysis/IgnoreErrors.svg`; also: `/resharper/expui/SolutionAnalysis/IgnoreErrors.svg`
- [ ] `/resharper/SolutionAnalysis/InvalidError.svg`
- [ ] `/resharper/SolutionAnalysis/IssueGroup.svg`
- [ ] `/resharper/SolutionAnalysis/Loading1.svg`; also: `/resharper/SolutionAnalysis/Loading2.svg`, `/resharper/SolutionAnalysis/Loading3.svg`, `/resharper/SolutionAnalysis/Loading4.svg`, `/resharper/SolutionAnalysis/Loading5.svg`, `/resharper/SolutionAnalysis/Loading6.svg`, `/resharper/SolutionAnalysis/Loading7.svg`, `/resharper/SolutionAnalysis/Loading8.svg`, `/resharper/SolutionAnalysis/Loading9.svg`, `/resharper/expui/SolutionAnalysis/Loading1.svg`, `/resharper/expui/SolutionAnalysis/Loading2.svg`, `/resharper/expui/SolutionAnalysis/Loading3.svg`, `/resharper/expui/SolutionAnalysis/Loading4.svg`, `/resharper/expui/SolutionAnalysis/Loading5.svg`, `/resharper/expui/SolutionAnalysis/Loading6.svg`, `/resharper/expui/SolutionAnalysis/Loading7.svg`, `/resharper/expui/SolutionAnalysis/Loading8.svg`, `/resharper/expui/SolutionAnalysis/Loading9.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors1.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors2.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors3.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors4.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors5.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors6.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors7.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors8.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors9.svg`, `/resharper/SolutionAnalysis/CheckingForChanges1.svg`, `/resharper/SolutionAnalysis/CheckingForChanges2.svg`, `/resharper/SolutionAnalysis/CheckingForChanges3.svg`, `/resharper/SolutionAnalysis/CheckingForChanges4.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors1.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors2.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors3.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors4.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors5.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors6.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors7.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors8.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors9.svg`, `/resharper/expui/SolutionAnalysis/CheckingForChanges1.svg`, `/resharper/expui/SolutionAnalysis/CheckingForChanges2.svg`, `/resharper/expui/SolutionAnalysis/CheckingForChanges3.svg`, `/resharper/expui/SolutionAnalysis/CheckingForChanges4.svg`
- [ ] `/resharper/SolutionAnalysis/ReanalyzeAllFiles.svg`; also: `/resharper/expui/SolutionAnalysis/ReanalyzeAllFiles.svg`
- [ ] `/resharper/SolutionAnalysis/ReanalyzeFilesWithErrors.svg`; also: `/resharper/expui/SolutionAnalysis/ReanalyzeFilesWithErrors.svg`
- [ ] `/resharper/SolutionAnalysis/ShowIgnoredErrors.svg`; also: `/resharper/expui/SolutionAnalysis/ShowIgnoredErrors.svg`

## D59: ReSharper: common, inspections and services (10 of 11)

- [ ] `/resharper/SolutionAnalysis/SkipFile.svg`
- [ ] `/resharper/SolutionAnalysis/SolutionAnalysisContinue.svg`
- [ ] `/resharper/SolutionAnalysis/SolutionAnalysisError.svg`
- [ ] `/resharper/SolutionAnalysis/SolutionAnalysisHint.svg`; also: `/resharper/expui/SolutionAnalysis/SolutionAnalysisHint.svg`
- [ ] `/resharper/SolutionAnalysis/SolutionAnalysisNA.svg`
- [ ] `/resharper/SolutionAnalysis/SolutionAnalysisOptions.svg`; also: `/resharper/expui/SolutionAnalysis/SolutionAnalysisOptions.svg`
- [ ] `/resharper/SolutionAnalysis/SolutionAnalysisPause.svg`; also: `/resharper/expui/SolutionAnalysis/SolutionAnalysisPause.svg`
- [ ] `/resharper/SolutionAnalysis/SolutionAnalysisRefresh.svg`
- [ ] `/resharper/SolutionAnalysis/SolutionAnalysisSuggestion.svg`; also: `/resharper/expui/SolutionAnalysis/SolutionAnalysisSuggestion.svg`
- [ ] `/resharper/SolutionAnalysis/SolutionAnalysisToolWindow.svg`
- [ ] `/resharper/SolutionAnalysis/SolutionAnalysisWarning.svg`; also: `/resharper/expui/SolutionAnalysis/SolutionAnalysisWarning.svg`
- [ ] `/resharper/SolutionAnalysis/UnignoreErrors.svg`; also: `/resharper/expui/SolutionAnalysis/UnignoreErrors.svg`
- [ ] `/resharper/StructuralSearch/AddPattern.svg`
- [ ] `/resharper/StructuralSearch/AddPlaceholder.svg`
- [ ] `/resharper/StructuralSearch/EditPlaceholder.svg`
- [ ] `/resharper/StructuralSearch/Identifier.svg`; also: `/resharper/expui/StructuralSearch/Identifier.svg`
- [ ] `/resharper/StructuralSearch/Pattern.svg`
- [ ] `/resharper/StructuralSearch/PatternsCatalogue.svg`; also: `/resharper/expui/StructuralSearch/PatternsCatalogue.svg`
- [ ] `/resharper/StructuralSearch/PerformStructuralSearch.svg`
- [ ] `/resharper/StructuralSearch/RemovePattern.svg`; also: `/resharper/StructuralSearch/RemovePlaceholder.svg`
- [ ] `/resharper/StructuralSearch/SeverityError.svg`
- [ ] `/resharper/StructuralSearch/SeverityHint.svg`
- [ ] `/resharper/StructuralSearch/SeveritySuggestion.svg`
- [ ] `/resharper/StructuralSearch/SeverityWarning.svg`
- [ ] `/resharper/StructuralSearch/Statement.svg`; also: `/resharper/expui/StructuralSearch/Statement.svg`
- [ ] `/resharper/StructuralSearch/StructuralSearchPlaceholder.svg`
- [ ] `/resharper/StructuralSearch/Type.svg`; also: `/resharper/expui/StructuralSearch/Type.svg`
- [ ] `/resharper/StructuralSearchServices/EditPattern.svg`
- [ ] `/resharper/SystemModuleFolding/SystemModuleFolding.svg`
- [ ] `/resharper/TodoItems/TodoEdit.svg`
- [ ] `/resharper/TodoItems/TodoError.svg`
- [ ] `/resharper/TodoItems/TodoInfo.svg`
- [ ] `/resharper/TodoItems/ToDoItemsPage.svg`; also: `/resharper/expui/TodoItems/ToDoItemsPage.svg`
- [ ] `/resharper/TodoItems/ToDoItemsToolWindow.svg`
- [ ] `/resharper/TodoItems/TodoOptions.svg`
- [ ] `/resharper/TodoItems/TodoQuestion.svg`
- [ ] `/resharper/TodoItems/TodoWarning.svg`
- [ ] `/resharper/TreeProgress/Progress0.svg`
- [ ] `/resharper/TreeProgress/Progress1.svg`; also: `/resharper/Common/ProgressIndefinite.svg`
- [ ] `/resharper/TreeProgress/Progress2.svg`
- [ ] `/resharper/TreeProgress/Progress3.svg`
- [ ] `/resharper/TreeProgress/Progress4.svg`

## D60: ReSharper: common, inspections and services (11 of 11)

- [ ] `/resharper/TreeProgress/Progress5.svg`
- [ ] `/resharper/TreeProgress/Progress6.svg`
- [ ] `/resharper/TreeProgress/Progress7.svg`
- [ ] `/resharper/TreeProgress/Progress8.svg`
- [ ] `/resharper/TreeProgress/Progress9.svg`
- [ ] `/resharper/UnitTesting/BuildPolicy.svg`; also: `/resharper/expui/UnitTesting/BuildPolicy.svg`
- [ ] `/resharper/UnitTesting/Category.svg`; also: `/resharper/expui/UnitTesting/Category.svg`
- [ ] `/resharper/UnitTesting/LockSession.svg`; also: `/resharper/expui/UnitTesting/LockSession.svg`
- [ ] `/resharper/UnitTesting/Mstest.svg`; also: `/resharper/expui/UnitTesting/Mstest.svg`, `/resharper/VsOptionPages/VsShortcutOptionsPage.svg`, `/resharper/expui/VsOptionPages/VsShortcutOptionsPage.svg`
- [ ] `/resharper/UnitTesting/Outdated.svg`; also: `/resharper/expui/UnitTesting/Outdated.svg`
- [ ] `/resharper/UnitTesting/RunAborted.svg`; also: `/resharper/expui/UnitTesting/RunAborted.svg`
- [ ] `/resharper/UnitTesting/RunAll.svg`; also: `/resharper/expui/UnitTesting/RunAll.svg`
- [ ] `/resharper/UnitTesting/RunBroken.svg`; also: `/resharper/expui/UnitTesting/RunBroken.svg`
- [ ] `/resharper/UnitTesting/RunBrokenError.svg`; also: `/resharper/expui/UnitTesting/RunBrokenError.svg`
- [ ] `/resharper/UnitTesting/RunInconclusive.svg`; also: `/resharper/expui/UnitTesting/RunInconclusive.svg`
- [ ] `/resharper/UnitTesting/RunningError.svg`; also: `/resharper/expui/UnitTesting/RunningError.svg`
- [ ] `/resharper/UnitTesting/RunningTest.svg`; also: `/resharper/expui/UnitTesting/RunningTest.svg`
- [ ] `/resharper/UnitTesting/ScrollToBottom.svg`; also: `/resharper/expui/UnitTesting/ScrollToBottom.svg`
- [ ] `/resharper/UnitTesting/Session.svg`; also: `/resharper/expui/UnitTesting/Session.svg`
- [ ] `/resharper/UnitTesting/StatusAborted.svg`; also: `/resharper/expui/UnitTesting/StatusAborted.svg`
- [ ] `/resharper/UnitTesting/StatusBroken.svg`; also: `/resharper/expui/UnitTesting/StatusBroken.svg`
- [ ] `/resharper/UnitTesting/StatusBrokenError.svg`; also: `/resharper/expui/UnitTesting/StatusBrokenError.svg`
- [ ] `/resharper/UnitTesting/StatusInconclusive.svg`; also: `/resharper/expui/UnitTesting/StatusInconclusive.svg`
- [ ] `/resharper/UnitTesting/StatusSuccessPassive.svg`; also: `/resharper/expui/UnitTesting/StatusSuccessPassive.svg`
- [ ] `/resharper/UnitTesting/TestFixtureToolWindow.svg`; also: `/resharper/expui/UnitTesting/TestFixtureToolWindow.svg`
- [ ] `/resharper/UnitTesting/TestLinker.svg`; also: `/resharper/expui/UnitTesting/TestLinker.svg`
- [ ] `/resharper/UnitTesting/TestMethod.svg`; also: `/resharper/expui/UnitTesting/TestMethod.svg`
- [ ] `/resharper/UnitTesting/TestMethodAborted.svg`; also: `/resharper/UnitTesting/TestFixtureAborted.svg`, `/resharper/expui/UnitTesting/TestMethodAborted.svg`, `/resharper/expui/UnitTesting/TestFixtureAborted.svg`
- [ ] `/resharper/UnitTesting/TestMethodBroken.svg`; also: `/resharper/expui/UnitTesting/TestMethodBroken.svg`
- [ ] `/resharper/UnitTesting/TestMethodFail.svg`; also: `/resharper/UnitTesting/TestFixtureFail.svg`, `/resharper/expui/UnitTesting/TestMethodFail.svg`, `/resharper/expui/UnitTesting/TestFixtureFail.svg`
- [ ] `/resharper/UnitTesting/TestMethodIgnored.svg`; also: `/resharper/UnitTesting/TestFixtureIgnored.svg`, `/resharper/expui/UnitTesting/TestMethodIgnored.svg`, `/resharper/expui/UnitTesting/TestFixtureIgnored.svg`
- [ ] `/resharper/UnitTesting/TestMethodSuccess.svg`; also: `/resharper/UnitTesting/TestFixtureSuccess.svg`, `/resharper/expui/UnitTesting/TestMethodSuccess.svg`, `/resharper/expui/UnitTesting/TestFixtureSuccess.svg`
- [ ] `/resharper/UnitTesting/TestPending.svg`; also: `/resharper/expui/UnitTesting/TestPending.svg`
- [ ] `/resharper/UnitTesting/TrackRun.svg`; also: `/resharper/expui/UnitTesting/TrackRun.svg`
- [ ] `/resharper/UnitTesting/UnitSession.svg`; also: `/resharper/UnitTestingFeature/UnitSession.svg`
- [ ] `/resharper/UnitTesting/UnitTestingOptionsPage.svg`; also: `/resharper/expui/UnitTesting/UnitTestingOptionsPage.svg`
- [ ] `/resharper/UnitTesting/UnitTestRunner.svg`; also: `/resharper/expui/UnitTesting/UnitTestRunner.svg`; same name: `/resharper/UnitTestingFeature/UnitTestRunner.svg`
- [ ] `/resharper/UnitTestingFeature/Fatal.svg`
- [ ] `/resharper/UnitTestingFeature/Verbose.svg`
- [ ] `/resharper/UnitTestingJavaScript/Jsunit.svg`
- [ ] `/resharper/UnitTestingNunit/Nunit.svg`; also: `/resharper/expui/UnitTestingNunit/Nunit.svg`
- [ ] `/resharper/UnitTestingXunit/Xunit.svg`; also: `/resharper/expui/UnitTestingXunit/Xunit.svg`
- [ ] `/resharper/VsTest/VsTest.svg`; same name: `/resharper/UnitTestingVsTest/VsTest.svg`, `/resharper/expui/UnitTestingVsTest/VsTest.svg`

## D61: Docker, Kubernetes and cloud (1 of 3)

- [ ] `/icons/autoRefresh.svg`; also: `/icons/newui/autoRefresh.svg`
- [ ] `/icons/clusterRole.svg`; also: `/icons/newui/clusterRole.svg`
- [ ] `/icons/clusterRoleBinding.svg`; also: `/icons/newui/clusterRoleBinding.svg`
- [ ] `/icons/expui/colima.svg`
- [ ] `/icons/configMap.svg`; also: `/icons/newui/configMap.svg`
- [ ] `/icons/ContainersList_2_grey.svg`; also: `/icons/expui/composeProjectStopped.svg`
- [ ] `/icons/cronJobs.svg`; also: `/icons/newui/cronJobs.svg`
- [ ] `/icons/customResource.svg`; also: `/icons/newui/customResource.svg`
- [ ] `/icons/customResourceDefinition.svg`; also: `/icons/newui/customResourceDefinition.svg`
- [ ] `/icons/customResources.svg`; also: `/icons/newui/customResources.svg`
- [ ] `/icons/daemonSet.svg`; also: `/icons/newui/daemonSet.svg`
- [ ] `/icons/daemonSets.svg`; also: `/icons/newui/daemonSets.svg`
- [ ] `/icons/expui/dbmsInvisible.svg`; also: `/icons/newui/dbmsInvisible.svg`
- [ ] `/icons/debugWithTelepresence.svg`; also: `/icons/newui/debugWithTelepresence.svg`
- [ ] `/icons/defined.svg`
- [ ] `/icons/Docker_toolwin.svg` (13×13); also: `/icons/expui/toolWindowDocker.svg`, `/icons/expui/toolWindowDocker@20x20.svg`
- [ ] `/icons/DockerCompose.svg`; also: `/icons/DockerComposeFile.svg`, `/icons/expui/dockerCompose.svg`, `/icons/DockerComposeScaledService.svg`, `/icons/expui/dockerComposeScaledServiceUp.svg`
- [ ] `/icons/DockerComposeScaledServiceStopped.svg`; also: `/icons/expui/dockerComposeScaledServiceStopped.svg`
- [ ] `/icons/DockerComposeServiceStopped.svg`; also: `/icons/expui/dockerComposeServiceStopped.svg`
- [ ] `/icons/dockerRegistry.svg`; also: `/icons/expui/dockerRegistry.svg`
- [ ] `/icons/events.svg`; also: `/icons/newui/events.svg`
- [ ] `/icons/forwardPorts.svg`; also: `/icons/newui/forwardPorts.svg`
- [ ] `/icons/group.svg`; also: `/icons/newui/group.svg`
- [ ] `/icons/helm.svg`; also: `/icons/newui/helm.svg`
- [ ] `/icons/helmArchive.svg`; also: `/icons/newui/helmArchive.svg`
- [ ] `/icons/helmChart.svg`; also: `/icons/newui/helmChart.svg`
- [ ] `/icons/helmChartLock.svg`; also: `/icons/newui/helmChartLock.svg`
- [ ] `/icons/helmDirectory.svg`; also: `/icons/newui/helmDirectory.svg`
- [ ] `/icons/helmNotes.svg`; also: `/icons/newui/helmNotes.svg`
- [ ] `/icons/helmRequirementsLock.svg`; also: `/icons/newui/helmRequirementsLock.svg`

## D62: Docker, Kubernetes and cloud (2 of 3)

- [ ] `/icons/helmRequirementsYaml.svg`; also: `/icons/newui/helmRequirements.svg`
- [ ] `/icons/helmUndeployable.svg`; also: `/icons/newui/helmUndeployable.svg`
- [ ] `/icons/helmUpdateGutter.svg` (12×12)
- [ ] `/icons/helmValues.svg`; also: `/icons/newui/helmValues.svg`
- [ ] `/icons/helmValuesSchemaJson.svg`; also: `/icons/newui/helmValuesSchemaJson.svg`
- [ ] `/icons/ingress.svg`; also: `/icons/newui/ingress.svg`
- [ ] `/icons/jobs.svg`; also: `/icons/newui/jobs.svg`
- [ ] `/icons/kubernetes_J.svg`; also: `/icons/newui/kubernetesJ.svg`
- [ ] `/icons/kubernetes_Y.svg`; also: `/icons/newui/kubernetesY.svg`
- [ ] `/icons/kustomize.svg`; also: `/icons/newui/kustomize.svg`
- [ ] `/icons/labelsGutter.svg` (12×12)
- [ ] `/icons/expui/minikube.svg`
- [ ] `/icons/namespacedMark.svg`; also: `/icons/newui/namespacedMark.svg`
- [ ] `/icons/newui/blankStateDataBase.svg`
- [ ] `/icons/newui/blankStateDebug.svg`
- [ ] `/icons/newui/blankStateForwardPorts.svg`
- [ ] `/icons/newui/blankStateShowLogs.svg`
- [ ] `/icons/newui/close.svg`
- [ ] `/icons/newui/clusterError.svg`
- [ ] `/icons/newui/consoleCommand.svg`
- [ ] `/icons/newui/copyInvisible.svg`
- [ ] `/icons/newui/customResourceDefinitionNamespace.svg`
- [ ] `/icons/newui/deployment.svg`
- [ ] `/icons/newui/endpoints.svg`
- [ ] `/icons/newui/ephemeralContainer.svg`
- [ ] `/icons/newui/ephemeralStoppedContainer.svg`
- [ ] `/icons/newui/failedContainer.svg`
- [ ] `/icons/newui/failedPod.svg`
- [ ] `/icons/newui/failedScaled.svg`
- [ ] `/icons/newui/forwardPortsInvisible.svg`
- [ ] `/icons/newui/horizontalPodAutoscaler.svg`

## D63: Docker, Kubernetes and cloud (3 of 3)

- [ ] `/icons/newui/limits.svg`
- [ ] `/icons/newui/networkPolicy.svg`
- [ ] `/icons/newui/pendingScaled.svg`
- [ ] `/icons/newui/persistentVolumeClaim.svg`
- [ ] `/icons/newui/pod.svg`
- [ ] `/icons/newui/podSecurityPolicy.svg`
- [ ] `/icons/newui/quota.svg`
- [ ] `/icons/newui/replicaSet.svg`
- [ ] `/icons/newui/runningPod.svg`
- [ ] `/icons/newui/runningPodWithErrors.svg`
- [ ] `/icons/newui/serviceAccount.svg`
- [ ] `/icons/newui/showInvisible.svg`
- [ ] `/icons/newui/statefulSet.svg`
- [ ] `/icons/newui/storageClass.svg`
- [ ] `/icons/pending.svg`; also: `/icons/newui/pending.svg`
- [ ] `/icons/expui/podman.svg`
- [ ] `/icons/pods.svg`; also: `/icons/newui/pods.svg`, `/icons/ContainersList_3.svg`, `/icons/expui/containersList.svg`
- [ ] `/icons/expui/ppWebInvisible.svg`; also: `/icons/newui/ppWebInvisible.svg`
- [ ] `/icons/PullImage.svg`; also: `/icons/expui/pullImage.svg`
- [ ] `/icons/rebuildRecreate.svg`
- [ ] `/icons/refreshKubernetesConfiguration.svg`; also: `/icons/newui/refreshKubernetesConfiguration.svg`
- [ ] `/icons/replicaSets.svg`; also: `/icons/ContainersList_2.svg`, `/icons/newui/replicaSets.svg`, `/icons/expui/containersRunning.svg`
- [ ] `/icons/roleBinding.svg`; also: `/icons/newui/roleBinding.svg`
- [ ] `/icons/selectorGutter.svg` (12×12)
- [ ] `/icons/started.svg`
- [ ] `/icons/startResource.svg`
- [ ] `/icons/statusRunning.svg` (14×14)
- [ ] `/icons/succeeded.svg`; also: `/icons/newui/succeeded.svg`
- [ ] `/icons/toolWindowKubernetes.svg` (13×13); also: `/icons/newui/toolWindowKubernetes.svg`, `/icons/newui/toolWindowKubernetes@20x20.svg`
- [ ] `/icons/werf.svg`; also: `/icons/newui/werf.svg`
- [ ] `/icons/workloads.svg`; also: `/icons/ImagesList_2.svg`, `/icons/newui/workloads.svg`, `/icons/expui/imagesList.svg`

## D64: C, C++ and embedded (1 of 3)

- [ ] `/icons/actionQualifiedNames.svg`; also: `/icons/expui/actionQualifiedNames.svg`
- [ ] `/icons/addExecutable.svg`; also: `/icons/expui/addExecutable.svg`
- [ ] `/icons/addLibrary.svg`; also: `/icons/expui/addLibrary.svg`
- [ ] `/icons/addTest.svg`; also: `/icons/expui/addTest.svg`
- [ ] `/icons/assocFile.svg` (12×12)
- [ ] `/icons/BoostTest.svg`; also: `/icons/expui/boostTest.svg`
- [ ] `/icons/CatchTest.svg`; also: `/icons/expui/catchTest.svg`
- [ ] `/icons/clangdIndexerInProgress.svg` (8×8)
- [ ] `/icons/clangdIndexerOff.svg` (8×8)
- [ ] `/icons/clangdIndexerReady.svg` (8×8)
- [ ] `/icons/expui/clangFormat.svg`
- [ ] `/icons/cleanPlatformIO.svg`
- [ ] `/icons/CMake.svg`; also: `/icons/expui/CMake.svg`
- [ ] `/icons/CMake_Function.svg`; also: `/icons/expui/CMakeFunction.svg`
- [ ] `/icons/CMake_Macro.svg`; also: `/icons/expui/CMakeMacro.svg`
- [ ] `/icons/CMakeDebug.svg`; also: `/icons/expui/CMakeDebug.svg`
- [ ] `/icons/CMakeLoadChanges.svg`
- [ ] `/icons/CMakeToolWindow.svg` (13×13); also: `/icons/expui/CMakeToolWindow.svg`, `/icons/cmake/rider/templates/TemplateCMake.svg`, `/icons/expui/CMakeToolWindow@20x20.svg`
- [ ] `/icons/codeAssistantActor.svg`; also: `/icons/expui/codeAssistantActor.svg`
- [ ] `/icons/codeAssistantActorExtension.svg`; also: `/icons/expui/codeAssistantActorExtension.svg`
- [ ] `/icons/codeAssistantClassExtension.svg`; also: `/icons/expui/codeAssistantClassExtension.svg`
- [ ] `/icons/codeAssistantEnumExtension.svg`; also: `/icons/codeAssistantStructExtension.svg`, `/icons/expui/codeAssistantEnumExtension.svg`, `/icons/expui/codeAssistantStructExtension.svg`
- [ ] `/icons/codeAssistantFieldOptional.svg`; also: `/icons/expui/codeAssistantFieldOptional.svg`
- [ ] `/icons/codeAssistantFunction.svg`; also: `/icons/expui/codeAssistantFunction.svg`
- [ ] `/icons/codeAssistantFunctionAbstract.svg`; also: `/icons/expui/codeAssistantFunctionAbstract.svg`
- [ ] `/icons/expui/codeAssistantFunctionInvocation.svg`
- [ ] `/icons/codeAssistantGlobal.svg`; also: `/icons/expui/codeAssistantGlobal.svg`
- [ ] `/icons/codeAssistantLocal.svg`; also: `/icons/expui/codeAssistantLocal.svg`
- [ ] `/icons/codeAssistantMacro.svg`; also: `/icons/expui/codeAssistantMacro.svg`
- [ ] `/icons/codeAssistantMemberOptional.svg`; also: `/icons/expui/codeAssistantMemberOptional.svg`

## D65: C, C++ and embedded (2 of 3)

- [ ] `/icons/codeAssistantNamespace.svg`; also: `/icons/expui/codeAssistantNamespace.svg`
- [ ] `/icons/codeAssistantOperator.svg`; also: `/icons/expui/codeAssistantOperator.svg`
- [ ] `/icons/codeAssistantParameter.svg`; also: `/icons/expui/codeAssistantParameter.svg`
- [ ] `/icons/codeAssistantProperty.svg`; also: `/icons/expui/codeAssistantProperty.svg`
- [ ] `/icons/codeAssistantProtocol.svg`; also: `/icons/expui/codeAssistantProtocol.svg`
- [ ] `/icons/codeAssistantProtocolExtension.svg`; also: `/icons/expui/codeAssistantProtocolExtension.svg`
- [ ] `/icons/compDBLoadChanges.svg`
- [ ] `/icons/componentVendor.svg`
- [ ] `/icons/CTest.svg`; also: `/icons/expui/cTest.svg`
- [ ] `/icons/customTarget.svg`
- [ ] `/icons/cygwin.svg`
- [ ] `/icons/debugTargetComputer.svg`
- [ ] `/icons/debugTargetController.svg`
- [ ] `/icons/dependency.svg`; sister: actions/uml/dependency
- [ ] `/icons/DoctestTest.svg`; also: `/icons/expui/docTest.svg`
- [ ] `/icons/electronicBoard.svg`
- [ ] `/icons/executableTarget.svg`
- [ ] `/icons/framework.svg`; also: `/icons/expui/framework.svg`
- [ ] `/icons/groupQualifiedName.svg`; also: `/icons/expui/groupQualifiedName.svg`
- [ ] `/icons/gutterMultiArrows.svg` (12×12)
- [ ] `/icons/expui/importClangFormat.svg`
- [ ] `/icons/IOCFileType.svg`; also: `/icons/expui/IOCFileType.svg`
- [ ] `/icons/lauterbach.svg`
- [ ] `/icons/ld.svg` (15×15); also: `/icons/expui/ld.svg`
- [ ] `/icons/libraryTarget.svg`
- [ ] `/icons/logoPlatformIO.svg`
- [ ] `/icons/makefileApp.svg`; also: `/icons/expui/makefileApp.svg`
- [ ] `/icons/makefileLoadChanges.svg`; also: `/icons/expui/makefileLoadChanges.svg`
- [ ] `/icons/meson.svg`; also: `/icons/expui/meson.svg`
- [ ] `/icons/mesonRC.svg`; also: `/icons/expui/mesonRC.svg`
- [ ] `/icons/mesonReload.svg`; also: `/icons/expui/mesonReload.svg`

## D66: C, C++ and embedded (3 of 3)

- [ ] `/icons/minGW.svg`
- [ ] `/icons/modPlatformIO.svg`
- [ ] `/icons/moduleTarget.svg`
- [ ] `/icons/MSVC.svg`
- [ ] `/icons/nodes/abstractMethod.svg`; also: `/icons/groovy/abstractMethod.svg`, `/icons/expui/nodes/abstractMethod.svg`, `/icons/codeAssistantMemberAbstract.svg`, `/icons/groovy/newui/abstractMethod.svg`, `/icons/expui/codeAssistantMemberAbstract.svg`
- [ ] `/icons/nodes/enumVariant.svg`; also: `/icons/codeAssistantEnumConst.svg`, `/icons/expui/nodes/enumVariant.svg`, `/icons/expui/codeAssistantEnumConst.svg`
- [ ] `/icons/nodes/typeAlias.svg`; also: `/icons/codeAssistantType.svg`, `/icons/expui/nodes/typeAlias.svg`, `/icons/expui/codeAssistantType.svg`
- [ ] `/icons/nodes/union.svg`; also: `/icons/expui/nodes/union.svg`, `/icons/codeAssistantUnion.svg`, `/icons/expui/codeAssistantUnion.svg`
- [ ] `/icons/optionCommand.svg`
- [ ] `/icons/qml.svg`; also: `/icons/expui/qml.svg`
- [ ] `/icons/qnx.svg`
- [ ] `/icons/qrc.svg`; also: `/icons/expui/qrc.svg`
- [ ] `/icons/qt.svg`; also: `/icons/expui/qt.svg`
- [ ] `/icons/qtCMake.svg`; also: `/icons/expui/qtCMake.svg`
- [ ] `/icons/remoteToolSet.svg`; also: `/icons/expui/remoteToolSet.svg`
- [ ] `/icons/ResetMcu.svg`; also: `/icons/expui/resetMcu.svg`
- [ ] `/icons/run/unrealEngineConnected.svg`; also: `/icons/expui/run/unrealEngineConnected.svg`, `/icons/expui/run/unrealEngineConnected@20x20.svg`
- [ ] `/icons/run/unrealEngineDisconnected.svg`; also: `/icons/expui/run/unrealEngineDisconnected.svg`, `/icons/expui/run/unrealEngineDisconnected@20x20.svg`
- [ ] `/icons/run/unrealFrameSkip.svg`; also: `/icons/expui/run/unrealFrameSkip.svg`, `/icons/expui/run/unrealFrameSkip@20x20.svg`
- [ ] `/icons/run/unrealStatusOn.svg`; also: `/icons/expui/run/unrealStatusOn.svg`, `/icons/expui/run/unrealStatusOn@20x20.svg`
- [ ] `/icons/run/unrealStatusPause.svg`; also: `/icons/expui/run/unrealStatusPause.svg`, `/icons/expui/run/unrealStatusPause@20x20.svg`
- [ ] `/icons/run/unrealStatusPlay.svg`; also: `/icons/expui/run/unrealStatusPlay.svg`, `/icons/expui/run/unrealStatusPlay@20x20.svg`
- [ ] `/icons/run/unrealStatusStop.svg`; also: `/icons/expui/run/unrealStatusStop.svg`, `/icons/expui/run/unrealStatusStop@20x20.svg`
- [ ] `/icons/showCacheable.svg`; also: `/icons/OcdRunConfiguration.svg`, `/icons/expui/showCacheable.svg`, `/icons/expui/ocdRunConfiguration.svg`
- [ ] `/icons/softwareFramework.svg`
- [ ] `/icons/toolWindowMeson.svg` (13×13); also: `/icons/expui/toolWindowMeson.svg`, `/icons/expui/toolWindowMeson@20x20.svg`
- [ ] `/icons/toolWindowPlatformIO.svg`; also: `/icons/toolWindowPlatformIO@20x20.svg`
- [ ] `/icons/toolWindows/toolWindowUnrealLog.svg` (13×13); also: `/icons/expui/toolWindows/toolWindowUnrealLog.svg`, `/icons/expui/toolWindows/toolWindowUnrealLog@20x20.svg`
- [ ] `/icons/vcpkg.svg`
- [ ] `/icons/west.svg`
- [ ] `/icons/westToolWindow.svg`; also: `/icons/westToolWindow@20x20.svg`

## D67: JavaScript, TypeScript and Node.js (1 of 3)

- [ ] `/com/jetbrains/nodejs/icons/mocha.svg`
- [ ] `/com/jetbrains/nodejs/icons/Navigate_inMainTree.svg`
- [ ] `/com/jetbrains/nodejs/icons/nodejsTestRunner.svg`
- [ ] `/com/jetbrains/nodejs/icons/OpenV8HeapSnapshot.svg`
- [ ] `/com/jetbrains/nodejs/icons/OpenV8HeapSnapshot_ToolWin.svg` (13×13)
- [ ] `/com/jetbrains/nodejs/icons/OpenV8ProfilingLog.svg`
- [ ] `/com/jetbrains/nodejs/icons/OpenV8ProfilingLog_ToolWin.svg` (13×13)
- [ ] `/com/jetbrains/nodejs/icons/v8.svg` (17×16)
- [ ] `/com/jetbrains/nodejs/icons/v8_ToolWin.svg` (13×13)
- [ ] `/icons/addToContext.svg`
- [ ] `/icons/angular2.svg`
- [ ] `/icons/autoLayoutHorizontalBottom.svg`
- [ ] `/icons/autoLayoutHorizontalCenter.svg`
- [ ] `/icons/autoLayoutHorizontalTop.svg`
- [ ] `/icons/autoLayoutVerticalCenter.svg`
- [ ] `/icons/autoLayoutVerticalLeft.svg`
- [ ] `/icons/autoLayoutVerticalRight.svg`
- [ ] `/icons/buildTools/grunt/grunt.svg`
- [ ] `/icons/buildTools/grunt/grunt_toolwindow.svg` (13×13)
- [ ] `/icons/buildTools/gulp16.svg`
- [ ] `/icons/buildTools/gulp_toolwindow.svg` (13×13)
- [ ] `/icons/bun.svg`
- [ ] `/icons/classes/ActionScriptAlias.svg`; also: `/icons/expui/classes/actionScriptAlias.svg`
- [ ] `/icons/classes/ActionScriptClass.svg`; also: `/icons/expui/classes/actionScriptClass.svg`
- [ ] `/icons/classes/ActionScriptEnum.svg`; also: `/icons/expui/classes/actionScriptEnum.svg`
- [ ] `/icons/classes/ActionScriptInterface.svg`; also: `/icons/expui/classes/actionScriptInterface.svg`
- [ ] `/icons/classes/ActionScriptModule.svg`; also: `/icons/expui/classes/actionScriptModule.svg`
- [ ] `/icons/classes/alias.svg`; also: `/icons/expui/classes/alias.svg`
- [ ] `/icons/classes/javaScriptAlias.svg`; also: `/icons/expui/classes/javaScriptAlias.svg`
- [ ] `/icons/classes/javaScriptClass.svg`; also: `/icons/expui/classes/javaScriptClass.svg`

## D68: JavaScript, TypeScript and Node.js (2 of 3)

- [ ] `/icons/classes/javaScriptEnum.svg`; also: `/icons/expui/classes/javaScriptEnum.svg`
- [ ] `/icons/classes/javaScriptInterface.svg`; also: `/icons/expui/classes/javaScriptInterface.svg`
- [ ] `/icons/classes/javaScriptModule.svg`; also: `/icons/expui/classes/javaScriptModule.svg`
- [ ] `/icons/classes/typeScript_alias.svg`; also: `/icons/expui/classes/typeScriptAlias.svg`
- [ ] `/icons/classes/typescript_Enum.svg`; also: `/icons/expui/classes/typeScriptEnum.svg`
- [ ] `/icons/classes/typescript_Interface.svg`; also: `/icons/expui/classes/typeScriptInterface.svg`
- [ ] `/icons/classes/typescript_Module.svg`; also: `/icons/expui/classes/typeScriptModule.svg`
- [ ] `/icons/classes/typeScriptClass.svg`; also: `/icons/expui/classes/typeScriptClass.svg`
- [ ] `/icons/classes/XmlBackedClass.svg`; also: `/icons/expui/classes/xmlBackedClass.svg`
- [ ] `/icons/component.svg`
- [ ] `/icons/connecting.svg`
- [ ] `/icons/cucumberJS.svg`
- [ ] `/icons/cypress.svg`; also: `/icons/cypress@20x20.svg`
- [ ] `/icons/disconnected.svg`
- [ ] `/icons/ellipse.svg`
- [ ] `/icons/figma-colorful@20x20.svg` (20×20)
- [ ] `/icons/figma.svg`; also: `/icons/figma@20x20.svg`
- [ ] `/icons/flowjs/Flow16.svg`
- [ ] `/icons/frame.svg`
- [ ] `/icons/htmx.svg`
- [ ] `/icons/instance.svg`
- [ ] `/icons/jest/snapshotGutter.svg` (12×12)
- [ ] `/icons/karma2.svg`
- [ ] `/icons/language/tsDoc.svg`
- [ ] `/icons/library/jsCompact.svg`; also: `/icons/expui/library/jsCompact.svg`
- [ ] `/icons/library/jsLibrary.svg`; also: `/icons/expui/library/jsLibrary.svg`
- [ ] `/icons/line.svg`
- [ ] `/icons/logos/Foundation.svg`
- [ ] `/icons/logos/jsx_16.svg`; also: `/org/jetbrains/kotlin/idea/icons/wizard/react.svg`
- [ ] `/icons/logos/twitter-bootstrap-logo.svg`
- [ ] `/icons/mcp.svg`

## D69: JavaScript, TypeScript and Node.js (3 of 3)

- [ ] `/icons/members/typeScript_index_signature.svg`; also: `/icons/expui/members/typeScriptIndexSignature.svg`
- [ ] `/icons/nextJsGen.svg`
- [ ] `/icons/nodejs/express.svg`
- [ ] `/icons/nodejs/nodejs.svg`
- [ ] `/icons/expui/nodejs/nodeunit.svg`
- [ ] `/icons/nodejs/packageJson.svg`
- [ ] `/icons/nodejs/pnpm.svg`
- [ ] `/icons/nodejs/yarn.svg`; also: `/icons/expui/nodejs/yarn.svg`
- [ ] `/icons/nuxt.svg`
- [ ] `/icons/playwright.svg`
- [ ] `/icons/polygon.svg`
- [ ] `/icons/protractor/protractor.svg`
- [ ] `/icons/react/conditionalStatement.svg`
- [ ] `/icons/react/hook.svg`
- [ ] `/icons/rectangle.svg`
- [ ] `/icons/row.svg`
- [ ] `/icons/section.svg`
- [ ] `/icons/slot.svg`
- [ ] `/icons/testing/testRunnerWatch.svg`
- [ ] `/icons/testing/vitest/vitest.svg`
- [ ] `/icons/expui/typeEngine.svg`
- [ ] `/icons/expui/typeEngineDisabled.svg`
- [ ] `/icons/typescript/CompileTypeScript.svg`; also: `/icons/expui/typescript/compileTypeScript.svg`
- [ ] `/icons/typescript/TypeScript_Compiler.svg` (13×13); also: `/icons/expui/typescript/toolWindowTypeScript.svg`, `/icons/expui/typescript/toolWindowTypeScript@20x20.svg`
- [ ] `/icons/typescript/TypeScriptServiceBasedTypeEngine.svg`
- [ ] `/icons/typescript/TypeScriptServiceBasedTypeEngineOff.svg`
- [ ] `/icons/typescript/TypeScriptStatusBar.svg`
- [ ] `/icons/TypeScriptVue.svg`
- [ ] `/icons/TypeScriptVueStatusBar.svg`
- [ ] `/icons/vector.svg`
- [ ] `/icons/vite.svg`

## D70: Python and notebooks (1 of 2)

- [ ] `/icons/actions/runAndSelect.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/runAndSelect.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/runAndSelect.svg`
- [ ] `/icons/com/intellij/python/community/system/providers/expui/asdf.svg`
- [ ] `/icons/com/intellij/python/community/system/providers/expui/homebrew.svg`
- [ ] `/icons/com/intellij/python/community/system/providers/expui/pyenv.svg`
- [ ] `/icons/com/intellij/python/pyproject/expui/model/preview/poetry.svg`; same name: `/icons/intellij/python/community/impl/poetry/common/expui/poetry.svg`
- [ ] `/icons/com/intellij/python/pyproject/expui/toml.svg`
- [ ] `/icons/com/intellij/python/requirements/expui/requirements.svg`
- [ ] `/icons/com/jetbrains/python/packaging/addPackage.svg`
- [ ] `/icons/com/jetbrains/python/packaging/changeVersion.svg`
- [ ] `/icons/com/jetbrains/python/packaging/packageGray.svg`
- [ ] `/icons/com/jetbrains/python/packaging/packagePipInstalled.svg`
- [ ] `/icons/com/jetbrains/python/packaging/repository.svg`
- [ ] `/icons/com/jetbrains/python/packaging/repositoryFailed.svg`
- [ ] `/icons/com/jetbrains/python/psi/iPythonNotebook.svg`
- [ ] `/icons/com/jetbrains/python/psi/nodes/cyan-dot.svg`
- [ ] `/icons/com/jetbrains/python/psi/nodes/red-inv-triangle.svg`
- [ ] `/icons/com/jetbrains/python/psi/propertyDeleter.svg`
- [ ] `/icons/com/jetbrains/python/psi/propertyGetter.svg`
- [ ] `/icons/com/jetbrains/python/psi/propertySetter.svg`
- [ ] `/icons/com/jetbrains/pythonCore/cython/cythonFile.svg`
- [ ] `/icons/com/jetbrains/pythonCore/python/commandQueue.svg`; also: `/icons/com/jetbrains/pythonCore/python/expui/commandQueue.svg`
- [ ] `/icons/com/jetbrains/pythonCore/python/condaenv.svg`; also: `/icons/com/jetbrains/pythonCore/python/expui/condaEnv.svg`
- [ ] `/icons/com/jetbrains/pythonCore/python/DataView.svg` (13×13); also: `/icons/com/jetbrains/pythonCore/python/expui/sciView.svg`, `/icons/com/jetbrains/pythonCore/python/expui/sciView@20x20.svg`
- [ ] `/icons/com/jetbrains/pythonCore/python/origami.svg`
- [ ] `/icons/com/jetbrains/pythonCore/python/pythonClosed.svg`; also: `/icons/com/jetbrains/pythonCore/python/expui/pythonClosed.svg`, `/icons/com/intellij/python/pyproject/expui/model/pyProjectModule.svg`
- [ ] `/icons/com/jetbrains/pythonCore/python/pythonConsole.svg`; also: `/icons/com/jetbrains/pythonCore/python/expui/pythonConsole.svg`
- [ ] `/icons/com/jetbrains/pythonCore/python/pythonConsoleToolWindow.svg` (13×13); also: `/icons/com/jetbrains/pythonCore/python/expui/pythonConsoleToolWindow.svg`, `/icons/com/jetbrains/pythonCore/python/expui/pythonConsoleToolWindow@20x20.svg`
- [ ] `/icons/com/jetbrains/pythonCore/python/pythonTests.svg`; also: `/icons/com/jetbrains/pythonCore/python/expui/pythonTests.svg`
- [ ] `/icons/com/jetbrains/pythonCore/python/referencedFile.svg`
- [ ] `/icons/com/jetbrains/pythonCore/python/RemoteInterpreter.svg`; also: `/icons/com/jetbrains/pythonCore/python/expui/remoteInterpreter.svg`
- [ ] `/icons/dataframes/numPy.svg`; also: `/icons/com/jetbrains/pythonCore/python/numPy.svg`
- [ ] `/icons/dataframes/pandas.svg`; also: `/icons/com/jetbrains/pythonCore/python/pandas.svg`
- [ ] `/icons/dataframes/polars.svg`; also: `/icons/com/jetbrains/pythonCore/python/polars.svg`
- [ ] `/icons/dataframes/pyTorch.svg`
- [ ] `/icons/evo.svg`
- [ ] `/icons/fileIcon.svg`
- [ ] `/icons/fileIconGreyKotlin.svg`
- [ ] `/icons/fileIconRunning.svg`

## D71: Python and notebooks (2 of 2)

- [ ] `/icons/jupyterVariablesToolWindow.svg`; also: `/icons/jupyterVariablesToolWindow@20x20.svg`
- [ ] `/icons/logo.svg`; same name: `/images/intellij/python/hatch/common/expui/logo.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/addJupyterConnection.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/addJupyterConnection.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/consoleJupyter.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/duplicateCellBelow.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/jupyterNotebook.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/jupyterNotebook.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/jupyterStatusBar.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/jupyterNotebookRunning.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/server/jupyter_waiting.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/jupyterNotebookRunning.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/jupyterProject.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/statusBarJupyter.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/jupyterRunning.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/jupyterToolWindow.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/jupyterToolWindow@20x20.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/kernel.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/kernel.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/markdownCell.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/markdownCell.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/mergeCellAbove.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/mergeCellAbove.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/mergeCellBelow.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/mergeCellBelow.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/mergeCells.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/mergeCells.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/restartKernel.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/restartKernel.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/runAndAdd.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/runAndAdd.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/runningPythonNotebook.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/runningPythonNotebook.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/server/jupyter_busy.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/server/jupyter_error.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/server/jupyter_stopped.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/splitCell.svg` (16×18); also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/splitCell.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/sqlCell.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/sqlCell.svg`
- [ ] `/icons/org.jetbrains.plugins.notebooks.jupyter/toolWindowJupyter.svg` (13×13)
- [ ] `/icons/process.svg`
- [ ] `/icons/processHeavy.svg`
- [ ] `/icons/processMedium.svg`
- [ ] `/icons/resultIncorrect.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/resultIncorrect.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/resultIncorrect.svg`
- [ ] `/icons/toolWindowIcon.svg`
- [ ] `/images/intellij/python/black/common/expui/black.svg`
- [ ] `/images/intellij/python/community/impl/conda/common/expui/anaconda.svg`
- [ ] `/images/intellij/python/community/impl/pipenv/common/expui/pipenv.svg`
- [ ] `/images/intellij/python/pyright/common/expui/basedpyright.svg`
- [ ] `/images/intellij/python/pyright/common/expui/pyright.svg`
- [ ] `/images/intellij/python/pytools/frontend/expui/install.svg`
- [ ] `/images/intellij/python/pytools/frontend/expui/upgrade.svg`; sister: emblems/upgrade
- [ ] `/images/intellij/python/ruff/common/expui/ruff.svg`
- [ ] `/images/intellij/python/uv/common/expui/uv.svg`; also: `/icons/com/intellij/python/pyproject/expui/model/preview/uv.svg`
- [ ] `/images/intellij/python/venv/common/expui/virtualEnv.svg`

## D72: Go, Rust, Kotlin, Groovy and other languages (1 of 2)

- [ ] `/icons/actixRS.svg`
- [ ] `/icons/appEngine.svg`; also: `/icons/expui/appEngine.svg`
- [ ] `/icons/axum.svg`
- [ ] `/icons/cargo.svg`; also: `/icons/expui/cargo.svg`
- [ ] `/icons/cargoGenerate.svg`; also: `/icons/expui/cargoGenerate.svg`
- [ ] `/icons/cargoLock.svg`; also: `/icons/expui/cargoLock.svg`
- [ ] `/icons/CPU.svg`; sister: devices/cpu
- [ ] `/icons/dep.svg`
- [ ] `/icons/externalLinter.svg`; also: `/icons/expui/externalLinter.svg`
- [ ] `/icons/gearOff.svg`
- [ ] `/icons/go_template.svg`; also: `/icons/expui/goTemplate.svg`
- [ ] `/icons/goMod.svg`; also: `/icons/expui/goMod.svg`
- [ ] `/icons/goSum.svg`; also: `/icons/expui/goSum.svg`
- [ ] `/icons/goWork.svg`; also: `/icons/expui/goWork.svg`
- [ ] `/icons/groovy/abstractField.svg`; also: `/icons/groovy/newui/abstractField.svg`
- [ ] `/icons/groovy/abstractProperty.svg`; also: `/icons/groovy/newui/abstractProperty.svg`
- [ ] `/icons/groovy/annotationType.svg`; also: `/icons/groovy/newui/annotationType.svg`
- [ ] `/icons/groovy/classInitializer.svg`; also: `/icons/groovy/newui/classInitializer.svg`
- [ ] `/icons/groovy/gant_16x16.svg`
- [ ] `/icons/groovy/gant_sdk.svg`
- [ ] `/icons/groovy/gant_target.svg`
- [ ] `/icons/groovy/groovy_13x13.svg` (13×13)
- [ ] `/icons/groovy/property.svg`; also: `/icons/groovy/newui/property.svg`
- [ ] `/icons/groovy/record.svg`; also: `/icons/groovy/newui/record.svg`
- [ ] `/icons/importAlias.svg`; also: `/icons/expui/importAlias.svg`
- [ ] `/icons/nodes/abstractConstant.svg`; also: `/icons/expui/nodes/abstractConstant.svg`
- [ ] `/icons/nodes/abstractFunction.svg`; also: `/icons/expui/nodes/abstractFunction.svg`
- [ ] `/icons/nodes/abstractTypeAlias.svg`; also: `/icons/expui/nodes/abstractTypeAlias.svg`
- [ ] `/icons/nodes/impl.svg`; also: `/icons/expui/nodes/impl.svg`
- [ ] `/icons/nodes/macro.svg`; also: `/icons/expui/nodes/macro.svg`
- [ ] `/icons/nodes/macro2.svg`; also: `/icons/expui/nodes/macro2.svg`
- [ ] `/icons/nodes/macroP.svg`; also: `/icons/expui/nodes/macroP.svg`
- [ ] `/icons/nodes/static.svg`; also: `/icons/expui/nodes/static.svg`; sister: actions/code/static
- [ ] `/icons/nodes/trait.svg`; also: `/icons/expui/nodes/trait.svg`; same name: `/icons/groovy/trait.svg`, `/icons/groovy/newui/trait.svg`
- [ ] `/icons/expui/nodes/unsafeAbstractFunction.svg`
- [ ] `/icons/expui/nodes/unsafeAbstractMethod.svg`
- [ ] `/icons/expui/nodes/unsafeFunction.svg`
- [ ] `/icons/expui/nodes/unsafeMethod.svg`
- [ ] `/icons/recordDebug.svg`; also: `/icons/expui/recordDebug.svg`
- [ ] `/icons/remoteDebug.svg`; also: `/icons/expui/remoteDebug.svg`
- [ ] `/icons/resumeReverse.svg`; also: `/icons/expui/resumeReverse.svg`
- [ ] `/icons/runApplication.svg`; also: `/icons/expui/runApplication.svg`
- [ ] `/icons/runTest.svg`; also: `/icons/expui/runTest.svg`
- [ ] `/icons/rust.svg`; also: `/icons/expui/rust.svg`, `/icons/toolWindow.svg`, `/icons/expui/toolWindow.svg`, `/icons/expui/rust@20x20.svg`

## D73: Go, Rust, Kotlin, Groovy and other languages (2 of 2)

- [ ] `/icons/rustBuild.svg`; also: `/icons/expui/rustBuild.svg`
- [ ] `/icons/rustDocs.svg`; also: `/icons/expui/rustDocs.svg`
- [ ] `/icons/rustReload.svg`; also: `/icons/expui/rustReload.svg`
- [ ] `/icons/rustRepl.svg`; also: `/icons/expui/rustRepl.svg`
- [ ] `/icons/targetBench.svg`; also: `/icons/expui/targetBench.svg`
- [ ] `/icons/targetBin.svg`; also: `/icons/expui/targetBin.svg`
- [ ] `/icons/targetCustomBuild.svg`; also: `/icons/expui/targetCustomBuild.svg`
- [ ] `/icons/targetExample.svg`; also: `/icons/expui/targetExample.svg`
- [ ] `/icons/targetLib.svg`; also: `/icons/expui/targetLib.svg`
- [ ] `/icons/targets.svg`; also: `/icons/expui/targets.svg`
- [ ] `/icons/targetTest.svg`; also: `/icons/expui/targetTest.svg`
- [ ] `/icons/vendor.svg`; also: `/icons/expui/vendor.svg`
- [ ] `/icons/wasmPack.svg`; also: `/icons/expui/wasmPack.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/abstract_extension_function.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/abstractExtensionFunction.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/actual.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/actual.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/annotationKotlin.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/annotationKotlin.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/classInitializerKotlin.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/classInitializerKotlin.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/dslMarkerAnnotation.svg` (12×12)
- [ ] `/org/jetbrains/kotlin/idea/icons/expect.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/expect.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/field_variable.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/fieldVariable.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/fir.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/kotlin13.svg` (13×13); also: `/org/jetbrains/kotlin/idea/icons/expui/kotlinToolWindow.svg`, `/org/jetbrains/kotlin/idea/icons/expui/kotlinToolWindow@20x20.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/kotlin_js.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/kotlinJs.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/kotlin_multiplatform_project.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/kotlin_native.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/kotlinNative.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/lambda.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/lambda.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/loadScriptConfiguration.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/loadScriptConfiguration.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/objectKotlin.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/objectKotlin.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/suspendCall.svg` (12×12)
- [ ] `/org/jetbrains/kotlin/idea/icons/expui/suspendDeclaration.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/expui/suspendFunction.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/expui/suspendMethod.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/typeAlias.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/typeAlias.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/wizard/android.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/android.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/wizard/ios.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/wizard/jvm.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/jvm.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/wizard/macOS.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/wizard/multiplatform.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/multiplatform.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/wizard/multiplatformLibrary.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/multiplatformLibrary.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/wizard/multiplatformMobile.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/multiplatformMobile.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/wizard/multiplatformMobileLibrary.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/multiplatformMobileLibrary.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/wizard/native.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/native.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/wizard/nodejs.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/nodejs.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/wizard/windows.svg`; sister: logos/windows
- [ ] `/org/jetbrains/plugins/cucumber/icons/cucumber.svg`; also: `/org/jetbrains/plugins/cucumber/icons/newui/cucumber.svg`

## D74: Java and build tools (1 of 3)

- [ ] `/icons/abstract_advice.svg`; also: `/icons/expui/abstractAdvice.svg`; same name: `/icons/gutter/abstract_advice.svg`
- [ ] `/icons/add-db-from-config.svg` (12×12); also: `/icons/expui/add-db-from-config.svg`
- [ ] `/icons/after_advice.svg`; also: `/icons/expui/afterAdvice.svg`
- [ ] `/icons/after_returning_advice.svg`; also: `/icons/expui/afterReturningAdvice.svg`
- [ ] `/icons/after_throwing_advice.svg`; also: `/icons/expui/afterThrowingAdvice.svg`
- [ ] `/icons/around_advice.svg`; also: `/icons/expui/aroundAdvice.svg`
- [ ] `/icons/attributeId.svg`; also: `/icons/newui/attributeId.svg`, `/icons/javaee/persistenceId.svg`, `/icons/javaee/newui/persistenceId.svg`
- [ ] `/icons/before_advice.svg`; also: `/icons/expui/beforeAdvice.svg`
- [ ] `/icons/cdi/bean.svg`; also: `/icons/javaee/ejb.svg`, `/icons/cdi/newui/bean.svg`; same name: `/icons/cdi/gutter/bean.svg`
- [ ] `/icons/cdi/beanFactory.svg`; also: `/icons/cdi/newui/beanFactory.svg`; same name: `/icons/cdi/gutter/beanFactory.svg`
- [ ] `/icons/cdi/beanInfrastructure.svg`; also: `/icons/cdi/newui/beanInfrastructure.svg`; same name: `/icons/cdi/gutter/beanInfrastructure.svg`
- [ ] `/icons/cdi/beanMethod.svg`; also: `/icons/cdi/newui/beanMethod.svg`; same name: `/icons/cdi/gutter/beanMethod.svg`
- [ ] `/icons/cdi/beanProperty.svg`; also: `/icons/cdi/newui/beanProperty.svg`; same name: `/icons/cdi/gutter/beanProperty.svg`
- [ ] `/icons/cdi/cdi.svg`; also: `/icons/cdi/newui/cdi.svg`; same name: `/icons/cdi/gutter/cdi.svg`
- [ ] `/icons/cdi/cdiToolWindow.svg` (13×13); also: `/icons/cdi/newui/cdiToolWindow.svg`, `/icons/cdi/newui/cdiToolWindow@20x20.svg`
- [ ] `/icons/cdi/decorator.svg`; also: `/icons/cdi/newui/decorator.svg`
- [ ] `/icons/cdi/deployments.svg`; also: `/icons/cdi/newui/deployments.svg`; same name: `/icons/cdi/gutter/deployments.svg`
- [ ] `/icons/cdi/gutter/configurationScan.svg` (12×12)
- [ ] `/icons/cdi/gutter/scheduledEvent.svg` (12×12)
- [ ] `/icons/cdi/gutter/scheduledEventRun.svg` (12×12)
- [ ] `/icons/cdi/interceptors.svg`; also: `/icons/cdi/newui/interceptors.svg`; same name: `/icons/cdi/gutter/interceptors.svg`
- [ ] `/icons/cdi/listener.svg`; also: `/icons/cdi/newui/listener.svg`; same name: `/icons/cdi/gutter/listener.svg`
- [ ] `/icons/cdi/newui/publisher.svg`; same name: `/icons/cdi/gutter/publisher.svg`
- [ ] `/icons/cdi/newui/showAutowiredCandidates.svg`; same name: `/icons/cdi/gutter/showAutowiredCandidates.svg`
- [ ] `/icons/cdi/newui/showAutowiredDependencies.svg`; same name: `/icons/cdi/gutter/showAutowiredDependencies.svg`
- [ ] `/icons/cdi/newui/showCacheable.svg`; same name: `/icons/cdi/gutter/showCacheable.svg`
- [ ] `/icons/converter.svg`; also: `/icons/jsf/converter.svg`, `/icons/newui/converter.svg`, `/icons/jsf/newui/converter.svg`
- [ ] `/icons/ejb_artifact.svg`; also: `/icons/newui/ejbArtifact.svg`
- [ ] `/icons/embeddable.svg`; also: `/icons/newui/embeddable.svg`, `/icons/javaee/persistenceEmbeddable.svg`, `/icons/javaee/newui/persistenceEmbeddable.svg`
- [ ] `/icons/endpointsAction.svg`; also: `/icons/expui/endpoints.svg`, `/icons/toolWindowEndpoints.svg`, `/icons/expui/endpoints@20x20.svg`
- [ ] `/icons/from_arrow.svg`; also: `/icons/expui/fromArrow.svg`
- [ ] `/icons/gradients.svg`
- [ ] `/icons/gradleLoadChanges.svg`; also: `/icons/expui/gradleLoadChanges.svg`
- [ ] `/icons/gradleNavigate.svg`; also: `/icons/expui/gradleNavigate.svg`
- [ ] `/icons/gradleSubproject.svg`
- [ ] `/icons/gutter/introduction.svg` (12×12)
- [ ] `/icons/gutter/messageQueueReceiver.svg` (12×12)
- [ ] `/icons/hibernate.svg`; also: `/icons/javaee/hibernate.svg`, `/icons/javaee/newui/hibernate.svg`
- [ ] `/icons/inlayKtor.svg` (12×12)
- [ ] `/icons/javaee/application_xml.svg`; also: `/icons/javaee/newui/applicationXml.svg`
- [ ] `/icons/javaee/buildOnFrameDeactivation.svg`; also: `/icons/javaee/newui/buildOnFrameDeactivation.svg`

## D75: Java and build tools (2 of 3)

- [ ] `/icons/javaee/ejb-jar_xml.svg`; also: `/icons/javaee/newui/ejb-jarXml.svg`
- [ ] `/icons/javaee/ejbBusinessMethod.svg`; also: `/icons/javaee/newui/ejbBusinessMethod.svg`
- [ ] `/icons/javaee/ejbClass.svg`; also: `/icons/javaee/newui/ejbClass.svg`
- [ ] `/icons/javaee/ejbCmpField.svg`; also: `/icons/javaee/newui/ejbCmpField.svg`
- [ ] `/icons/javaee/ejbCmrField.svg`; also: `/icons/javaee/newui/ejbCmrField.svg`
- [ ] `/icons/javaee/ejbCreateMethod.svg`; also: `/icons/javaee/newui/ejbCreateMethod.svg`
- [ ] `/icons/javaee/ejbFinderMethod.svg`; also: `/icons/javaee/newui/ejbFinderMethod.svg`
- [ ] `/icons/javaee/ejbModule.svg`; also: `/icons/javaee/newui/ejbModule.svg`
- [ ] `/icons/javaee/ejbPrimaryKeyClass.svg`; also: `/icons/javaee/newui/ejbPrimaryKeyClass.svg`
- [ ] `/icons/javaee/ejbReference.svg`; also: `/icons/javaee/newui/ejbReference.svg`
- [ ] `/icons/javaee/embeddedAttributeOverlay.svg`; also: `/icons/javaee/newui/embeddedAttributeOverlay.svg`; same name: `/icons/javaee/gutter/embeddedAttributeOverlay.svg`
- [ ] `/icons/javaee/entityBean.svg`; also: `/icons/javaee/newui/entityBean.svg`
- [ ] `/icons/javaee/gutter/persistenceAttribute.svg` (12×12)
- [ ] `/icons/javaee/gutter/persistenceEmbeddable.svg` (12×12)
- [ ] `/icons/javaee/gutter/persistenceEntity.svg` (12×12)
- [ ] `/icons/javaee/gutter/persistenceId.svg` (12×12)
- [ ] `/icons/javaee/gutter/persistenceMappedSuperclass.svg` (12×12)
- [ ] `/icons/javaee/gutter/persistenceRelationship.svg` (12×12)
- [ ] `/icons/javaee/inheritedAttributeOverlay.svg`; also: `/icons/javaee/newui/inheritedAttributeOverlay.svg`
- [ ] `/icons/javaee/interceptorClass.svg`; also: `/icons/javaee/newui/interceptorClass.svg`
- [ ] `/icons/javaee/interceptorMethod.svg`; also: `/icons/javaee/newui/interceptorMethod.svg`
- [ ] `/icons/javaee/jakartaEE.svg`; also: `/icons/javaee/newui/jakartaEE.svg`
- [ ] `/icons/javaee/JavaeeAppModule.svg`; also: `/icons/javaee/newui/javaeeAppModule.svg`; same name: `/icons/javaee/gutter/javaeeAppModule.svg`
- [ ] `/icons/javaee/jpaFacet.svg`; also: `/icons/javaee/newui/jpaFacet.svg`; same name: `/icons/javaee/gutter/jpaFacet.svg`
- [ ] `/icons/javaee/messageBean.svg`; also: `/icons/javaee/newui/messageBean.svg`
- [ ] `/icons/javaee/persistenceIdRelationship.svg`; also: `/icons/javaee/newui/persistenceIdRelationship.svg`; same name: `/icons/javaee/gutter/persistenceIdRelationship.svg`
- [ ] `/icons/javaee/remote.svg`; also: `/icons/javaee/newui/remote.svg`
- [ ] `/icons/javaee/sessionBean.svg`; also: `/icons/javaee/newui/sessionBean.svg`
- [ ] `/icons/javaee/web_xml.svg`; also: `/icons/javaee/newui/webXml.svg`
- [ ] `/icons/javaee_artifact.svg`; also: `/icons/newui/javaeeArtifact.svg`
- [ ] `/icons/javaeeToolWindow.svg` (13×13); also: `/icons/newui/javaeeToolWindow.svg`, `/icons/newui/javaeeToolWindow@20x20.svg`
- [ ] `/icons/jpaConsoleToolWindow.svg` (13×13); also: `/icons/newui/jpaConsoleToolWindow.svg`, `/icons/newui/jpaConsoleToolWindow@20x20.svg`
- [ ] `/icons/jpaToolWindow.svg` (13×13); also: `/icons/ormToolWindow.svg`, `/icons/newui/jpaToolWindow.svg`, `/icons/newui/ormToolWindow.svg`, `/icons/newui/jpaToolWindow@20x20.svg`, `/icons/newui/ormToolWindow@20x20.svg`
- [ ] `/icons/jsf/component.svg`; also: `/icons/jsf/newui/component.svg`
- [ ] `/icons/jsf/validator.svg`; also: `/icons/jsf/newui/validator.svg`
- [ ] `/icons/ktor.svg`
- [ ] `/icons/ktorGutter.svg` (14×14)
- [ ] `/icons/lombok.svg`; also: `/icons/expui/lombok.svg`
- [ ] `/icons/mappedSuperclass.svg`; also: `/icons/newui/mappedSuperclass.svg`, `/icons/javaee/persistenceMappedSuperclass.svg`, `/icons/javaee/newui/persistenceMappedSuperclass.svg`
- [ ] `/icons/expui/maven.svg`; also: `/images/mavenProject.svg`, `/images/mavenRepoLocal.svg`, `/icons/repositoryLibraryLogo.svg`, `/images/expui/build/mavenProject.svg`
- [ ] `/icons/mavenBind.svg`; also: `/icons/expui/mavenBind.svg`

## D76: Java and build tools (3 of 3)

- [ ] `/icons/mavenBindChecksum.svg`; also: `/icons/expui/mavenBindChecksum.svg`
- [ ] `/icons/mavenChecksum.svg`; also: `/icons/expui/mavenChecksum.svg`
- [ ] `/icons/micronautLogo.svg`; also: `/icons/newui/micronautLogo.svg`
- [ ] `/icons/microprofile.svg`
- [ ] `/icons/newui/micronautInlay.svg` (12×12)
- [ ] `/icons/nodes/lombokClass.svg`; also: `/icons/expui/nodes/lombokClass.svg`
- [ ] `/icons/nodes/lombokField.svg`; also: `/icons/expui/nodes/lombokField.svg`
- [ ] `/icons/nodes/lombokMethod.svg`; also: `/icons/expui/nodes/lombokMethod.svg`
- [ ] `/icons/persistenceUnit.svg`; also: `/icons/newui/persistenceUnit.svg`, `/icons/javaee/persistenceUnit.svg`, `/icons/javaee/newui/persistenceUnit.svg`
- [ ] `/icons/pointcut.svg`; also: `/icons/expui/pointcut.svg`
- [ ] `/icons/projectReactor.svg`
- [ ] `/icons/quarkus.svg`
- [ ] `/icons/quarkusInlay.svg` (12×12)
- [ ] `/icons/relationship.svg`; also: `/icons/newui/relationship.svg`, `/icons/javaee/persistenceRelationship.svg`, `/icons/javaee/newui/persistenceRelationship.svg`
- [ ] `/icons/source-icon.svg`
- [ ] `/icons/spring.svg`; also: `/icons/expui/spring.svg`, `/icons/spring-promo.svg`, `/icons/newui/spring-promo.svg`
- [ ] `/icons/standardBasic.svg`; also: `/icons/attributeBasic.svg`, `/icons/newui/standardBasic.svg`, `/icons/newui/attributeBasic.svg`, `/icons/javaee/persistenceAttribute.svg`, `/icons/javaee/newui/persistenceAttribute.svg`
- [ ] `/icons/to_arrow.svg`; also: `/icons/expui/toArrow.svg`
- [ ] `/icons/toggleCycles.svg`
- [ ] `/icons/toolWindowDsm.svg` (13×13)
- [ ] `/icons/web/requestMapping.svg`; also: `/icons/web/newui/requestMapping.svg`; same name: `/icons/web/gutter/requestMapping.svg`
- [ ] `/icons/web/webModule.svg`; also: `/icons/web/newui/webModule.svg`; same name: `/icons/web/gutter/webModule.svg`
- [ ] `/icons/web/xmlService.svg`; also: `/icons/web/newui/xmlService.svg`
- [ ] `/icons/web_artifact.svg`; also: `/icons/newui/webArtifact.svg`
- [ ] `/images/childrenProjects.svg` (12×12); also: `/images/expui/build/mavenChildrenProjects.svg`
- [ ] `/images/mavenIgnored.svg`; also: `/images/toolWindowMaven.svg`, `/images/executeMavenGoal.svg`, `/images/expui/build/mavenGoal.svg`, `/images/expui/toolwindow/maven.svg`, `/images/expui/fileTypes/mavenIgnored.svg`, `/images/expui/toolwindow/maven@20x20.svg`
- [ ] `/images/mavenLoadChanges.svg`; also: `/images/expui/build/mavenLoadChanges.svg`
- [ ] `/images/mavenModule.svg`; also: `/images/modulesClosed.svg`, `/images/profilesClosed.svg`, `/images/mavenRepoFolder.svg`, `/images/expui/build/mavenModule.svg`, `/images/expui/build/mavenProfiles.svg`
- [ ] `/images/mavenPlugin.svg`; also: `/images/expui/build/mavenPlugin.svg`
- [ ] `/images/parentProject.svg` (12×12); also: `/images/expui/build/mavenParentProjects.svg`
- [ ] `/images/pluginGoal.svg`; also: `/images/mavenRepoRemote.svg`, `/images/expui/build/mavenPluginGoal.svg`
- [ ] `/images/updateFolders.svg`; also: `/images/expui/build/updateFolders.svg`
- [ ] `/resources/icons/beanValidation.svg`; also: `/resources/icons/constraintValidator.svg`, `/resources/icons/expui/constraintValidator.svg`; same name: `/resources/icons/gutter/beanValidation.svg`
- [ ] `/resources/icons/bvToolWindow.svg` (13×13); also: `/resources/icons/expui/toolWindowBeanValidator.svg`, `/resources/icons/expui/toolWindowBeanValidator@20x20.svg`
- [ ] `/resources/icons/constraintMappings.svg`; also: `/resources/icons/expui/constraintMappings.svg`
- [ ] `/resources/icons/constraints.svg`; also: `/resources/icons/expui/constraints.svg`
- [ ] `/resources/icons/fieldInXml.svg`; also: `/resources/icons/expui/fieldInXml.svg`
- [ ] `/resources/icons/getterInXml.svg`; also: `/resources/icons/expui/getterInXml.svg`
- [ ] `/resources/icons/libAnnotation.svg`; also: `/resources/icons/expui/libAnnotation.svg`
- [ ] `/resources/icons/libValidator.svg`; also: `/resources/icons/expui/libValidator.svg`
- [ ] `/resources/jboss.svg`

## D77: Spring

- [ ] `/icons/expui/gutter/conditionError.svg` (14×14)
- [ ] `/icons/expui/gutter/conditionSuccess.svg` (14×14)
- [ ] `/icons/gutter/liveBean.svg` (12×12); also: `/icons/gutter/autowiredLiveBean.svg`
- [ ] `/icons/expui/gutter/liveError.svg` (14×14)
- [ ] `/icons/expui/gutter/liveSuccess.svg` (14×14)
- [ ] `/icons/inlaySpring.svg` (12×12)
- [ ] `/icons/packageInternal.svg`
- [ ] `/icons/packageNested.svg`
- [ ] `/icons/packagePublic.svg`
- [ ] `/icons/SpringBoot.svg`; also: `/icons/SpringInitializr.svg`, `/icons/expui/springBoot.svg`; same name: `/icons/gutter/springBoot.svg`
- [ ] `/icons/SpringBoot_Overlay.svg`; also: `/icons/expui/springBootOverlay.svg`
- [ ] `/icons/SpringBootEndpoint.svg`; same name: `/icons/expui/springBootEndpoint.svg`
- [ ] `/icons/SpringBootHealth.svg`; same name: `/icons/expui/springBootHealth.svg`
- [ ] `/icons/springCloud.svg`; also: `/icons/expui/springCloud.svg`
- [ ] `/icons/springCloudFileSet.svg`; also: `/icons/expui/springCloudFileSet.svg`
- [ ] `/icons/springCloudStream.svg`; also: `/icons/expui/springCloudStream.svg`
- [ ] `/icons/springCloudStreamFileSet.svg`; also: `/icons/expui/springCloudStreamFileSet.svg`
- [ ] `/icons/SpringIntegration.svg`; also: `/icons/expui/springIntegration.svg`
- [ ] `/icons/springRepositoryRun.svg` (12×12); also: `/icons/expui/springRepositoryRun.svg`
- [ ] `/icons/expui/springRepositoryRunMongo.svg` (14×14)
- [ ] `/icons/SpringSecurity.svg`; same name: `/icons/expui/springSecurity.svg`

## D78: JPA (1 of 2)

- [ ] `/icons/addChangelog.svg`; also: `/icons/newui/addChangelog.svg`
- [ ] `/icons/addChangeset.svg`; also: `/icons/newui/addChangeset.svg`
- [ ] `/icons/changeset.svg`; also: `/icons/newui/changeset.svg`
- [ ] `/icons/createColumn.svg`; also: `/icons/newui/createColumn.svg`
- [ ] `/icons/createConstraint.svg`; also: `/icons/newui/createConstraint.svg`
- [ ] `/icons/createIndex.svg`; also: `/icons/newui/createIndex.svg`
- [ ] `/icons/createSequence.svg`; also: `/icons/newui/createSequence.svg`
- [ ] `/icons/createTable.svg`; also: `/icons/newui/createTable.svg`
- [ ] `/icons/ddlScripts.svg`; also: `/icons/newui/ddlScripts.svg`
- [ ] `/icons/diffLiquibaseChangelog.svg`; also: `/icons/newui/diffLiquibaseChangelog.svg`
- [ ] `/icons/dropColumn.svg`; also: `/icons/newui/dropColumn.svg`
- [ ] `/icons/dropConstraint.svg`; also: `/icons/newui/dropConstraint.svg`
- [ ] `/icons/dropIndex.svg`; also: `/icons/newui/dropIndex.svg`
- [ ] `/icons/dropSequence.svg`; also: `/icons/newui/dropSequence.svg`
- [ ] `/icons/dropTable.svg`; also: `/icons/newui/dropTable.svg`
- [ ] `/icons/EJB_QL.svg`; also: `/icons/JPA_QL.svg`, `/icons/Hibernate_QL.svg`, `/icons/EclispeLink_QL.svg`, `/icons/newui/jpaQueryFile.svg`
- [ ] `/icons/flyway.svg`
- [ ] `/icons/include.svg`; also: `/icons/newui/include.svg`
- [ ] `/icons/initLiquibaseChangelog.svg`; also: `/icons/newui/initLiquibaseChangelog.svg`
- [ ] `/icons/liquibaseSnapshot.svg`; also: `/icons/newui/liquibaseSnapshot.svg`
- [ ] `/icons/liquibaseUpdate.svg`; also: `/icons/newui/liquibaseUpdate.svg`
- [ ] `/icons/mainChangelog.svg`; also: `/icons/newui/mainChangelog.svg`
- [ ] `/icons/moveToAnotherChangelog.svg`; also: `/icons/newui/moveToAnotherChangelog.svg`
- [ ] `/icons/newui/relations/manyToMany.svg`

## D79: JPA (2 of 2)

- [ ] `/icons/newui/relations/manyToOne.svg`
- [ ] `/icons/newui/renameConstraint.svg`
- [ ] `/icons/newui/spring_data/customRepositoryMethod.svg`
- [ ] `/icons/newui/spring_data/modifyingRepositoryMethod.svg`
- [ ] `/icons/newui/spring_data/transientEntityAttribute.svg`
- [ ] `/icons/relations/embedded.svg`; also: `/icons/newui/relations/embedded.svg`
- [ ] `/icons/relations/referenceBy.svg`; also: `/icons/newui/relations/referenceBy.svg`
- [ ] `/icons/relations/referenceTo.svg`; also: `/icons/newui/relations/referenceTo.svg`
- [ ] `/icons/relations/toMany.svg`; also: `/icons/newui/relations/toMany.svg`, `/icons/newui/relations/oneToMany.svg`
- [ ] `/icons/relations/toOne.svg`; also: `/icons/newui/relations/toOne.svg`, `/icons/newui/relations/oneToOne.svg`
- [ ] `/icons/renameColumn.svg`; also: `/icons/newui/renameColumn.svg`
- [ ] `/icons/renameIndex.svg`; also: `/icons/newui/renameIndex.svg`
- [ ] `/icons/renameSequence.svg`; also: `/icons/newui/renameSequence.svg`
- [ ] `/icons/renameTable.svg`; also: `/icons/newui/renameTable.svg`
- [ ] `/icons/repository.svg`; also: `/icons/repositoryBean.svg`, `/icons/newui/repository.svg`, `/icons/expui/repositoryBean.svg`, `/icons/spring_data/repository.svg`, `/icons/newui/spring_data/repository.svg`
- [ ] `/icons/restoreFromIgnore.svg`; also: `/icons/newui/restoreFromIgnore.svg`
- [ ] `/icons/setContext.svg`; also: `/icons/newui/setContext.svg`
- [ ] `/icons/setLabel.svg`; also: `/icons/newui/setLabel.svg`
- [ ] `/icons/spring_data/autowire.svg`; also: `/icons/showAutowiredDependencies.svg`, `/icons/newui/spring_data/autowire.svg`, `/icons/expui/showAutowiredDependencies.svg`
- [ ] `/icons/spring_data/count.svg`; also: `/icons/newui/spring_data/count.svg`
- [ ] `/icons/spring_data/findCollection.svg`; also: `/icons/newui/spring_data/findCollection.svg`
- [ ] `/icons/spring_data/findInstance.svg`; also: `/icons/newui/spring_data/findInstance.svg`
- [ ] `/icons/spring_data/projection.svg`; also: `/icons/newui/spring_data/projection.svg`
- [ ] `/icons/spring_data/queryMethod.svg`; also: `/icons/newui/spring_data/queryMethod.svg`
- [ ] `/icons/sqlFile.svg`; also: `/icons/newui/sqlFile.svg`

## D80: Unity, Godot and game development

- [ ] `/resharper/Icons/TemplateGodot.svg`
- [ ] `/unityIcons/actions/attachToUnityProcess.svg`; also: `/expui/unityIcons/actions/attachToUnityProcess.svg`, `/expui/unityIcons/actions/attachToUnityProcess@20x20.svg`
- [ ] `/unityIcons/actions/execute.svg`; also: `/expui/unityIcons/actions/execute.svg`, `/expui/unityIcons/actions/execute@20x20.svg`
- [ ] `/unityIcons/actions/refreshInUnity.svg`; also: `/expui/unityIcons/actions/refreshInUnity.svg`, `/expui/unityIcons/actions/refreshInUnity@20x20.svg`
- [ ] `/unityIcons/actions/step.svg`; also: `/expui/unityIcons/actions/step.svg`, `/expui/unityIcons/actions/step@20x20.svg`; sister: apps/step
- [ ] `/unityIcons/common/unityEditMode.svg`; also: `/expui/unityIcons/common/unityEditMode.svg`, `/expui/unityIcons/common/unityEditMode@20x20.svg`
- [ ] `/unityIcons/common/unityPlayMode.svg`; also: `/expui/unityIcons/common/unityPlayMode.svg`, `/expui/unityIcons/common/unityPlayMode@20x20.svg`
- [ ] `/unityIcons/common/unityToolWindow.svg` (13×13); also: `/expui/unityIcons/common/unityToolWindow.svg`, `/expui/unityIcons/common/unityToolWindow@20x20.svg`
- [ ] `/unityIcons/debugger/db_dep_line_pausepoint.svg` (12×12)
- [ ] `/unityIcons/debugger/db_disabled_pausepoint.svg` (12×12)
- [ ] `/unityIcons/debugger/db_invalid_pausepoint.svg` (12×12)
- [ ] `/unityIcons/debugger/db_muted_dep_pausepoint.svg` (12×12)
- [ ] `/unityIcons/debugger/db_muted_disabled_pausepoint.svg` (12×12)
- [ ] `/unityIcons/debugger/db_muted_pausepoint.svg` (12×12)
- [ ] `/unityIcons/debugger/db_no_suspend_pausepoint.svg` (12×12)
- [ ] `/unityIcons/debugger/db_verified_no_suspend_pausepoint.svg` (12×12)
- [ ] `/unityIcons/devices/pico.svg`; also: `/expui/unityIcons/devices/pico.svg`
- [ ] `/unityIcons/Explorer/FolderAssets.svg`; also: `/expui/unityIcons/Explorer/FolderAssets.svg`
- [ ] `/unityIcons/Explorer/FolderAssetsAlt.svg`; also: `/expui/unityIcons/Explorer/FolderAssetsAlt.svg`
- [ ] `/unityIcons/Explorer/FolderEditor.svg`; also: `/expui/unityIcons/Explorer/FolderEditor.svg`
- [ ] `/unityIcons/Explorer/FolderEditorResources.svg`; also: `/expui/unityIcons/Explorer/FolderEditorResources.svg`
- [ ] `/unityIcons/Explorer/FolderGizmos.svg`; also: `/expui/unityIcons/Explorer/FolderGizmos.svg`
- [ ] `/unityIcons/Explorer/FolderModules.svg`; also: `/expui/unityIcons/Explorer/FolderModules.svg`
- [ ] `/unityIcons/Explorer/FolderPackageEmbedded.svg`; also: `/expui/unityIcons/Explorer/FolderPackageEmbedded.svg`
- [ ] `/unityIcons/Explorer/FolderPackageLocal.svg` (16×16.007); also: `/expui/unityIcons/Explorer/FolderPackageLocal.svg`
- [ ] `/unityIcons/Explorer/FolderPlugins.svg`; also: `/expui/unityIcons/Explorer/FolderPlugins.svg`
- [ ] `/unityIcons/Explorer/FolderReadOnly.svg`; also: `/expui/unityIcons/Explorer/FolderReadOnly.svg`
- [ ] `/unityIcons/Explorer/FolderStreamingAssets.svg`; also: `/expui/unityIcons/Explorer/FolderStreamingAssets.svg`
- [ ] `/unityIcons/Explorer/FolderUnloaded.svg`; also: `/expui/unityIcons/Explorer/FolderUnloaded.svg`
- [ ] `/unityIcons/Explorer/UnityAssets.svg`; also: `/expui/unityIcons/Explorer/UnityAssets.svg`
- [ ] `/unityIcons/Explorer/UnityModule.svg`; also: `/expui/unityIcons/Explorer/UnityModule.svg`
- [ ] `/unityIcons/fileTypes/uss.svg`; also: `/expui/unityIcons/fileTypes/uss.svg`
- [ ] `/unityIcons/fileTypes/uxml.svg`; also: `/expui/unityIcons/fileTypes/uxml.svg`
- [ ] `/unityIcons/logView/filterBeforePlay.svg`; also: `/expui/unityIcons/logView/filterBeforePlay.svg`
- [ ] `/unityIcons/logView/filterBeforeRefresh.svg`; also: `/expui/unityIcons/logView/filterBeforeRefresh.svg`
- [ ] `/unityIcons/profiler/snapshotStatusDisabled.svg`; also: `/expui/unityIcons/profiler/snapshotStatusDisabled.svg`
- [ ] `/unityIcons/profiler/snapshotStatusFetchInProgress.svg`; also: `/expui/unityIcons/profiler/snapshotStatusFetchInProgress.svg`
- [ ] `/unityIcons/profiler/snapshotStatusHasNewData.svg`; also: `/expui/unityIcons/profiler/snapshotStatusHasNewData.svg`
- [ ] `/unityIcons/profiler/snapshotStatusNoDataAvailable.svg`; also: `/expui/unityIcons/profiler/snapshotStatusNoDataAvailable.svg`
- [ ] `/unityIcons/profiler/snapshotStatusUpToDate.svg`; also: `/expui/unityIcons/profiler/snapshotStatusUpToDate.svg`

## D81: dotMemory, dotTrace and dotCover (1 of 10)

- [ ] `/icons/flame.svg` (14×14); also: `/icons/expui/flame.svg`, `/resharper/DpaCore/Flame.svg`, `/resharper/expui/DpaCore/Flame.svg`
- [ ] `/resharper/CodeCompletion/Abbreviation.svg`; also: `/resharper/DotCover/CoverageTreeNodeSolutionFolder.svg`
- [ ] `/resharper/DotCover/CodeInsightsNeutral.svg`
- [ ] `/resharper/DotCover/ContinuousTestingPause.svg`; also: `/resharper/expui/DotCover/ContinuousTestingPause.svg`
- [ ] `/resharper/DotCover/CoverageAnalysisUnavailable.svg`; also: `/resharper/expui/DotCover/CoverageAnalysisUnavailable.svg`
- [ ] `/resharper/DotCover/CoverageToolWindow.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeAssembly.svg`; also: `/resharper/DotTraceCore/PlainListGroupByAssembly.svg`, `/resharper/expui/DotCover/CoverageTreeNodeAssembly.svg`, `/resharper/expui/DotTraceCore/PlainListGroupByAssembly.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeClass.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeConstructor.svg`; also: `/resharper/expui/DotCover/CoverageTreeNodeConstructor.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeEvent.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeExtensionMethod.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeLocalFunction.svg`; also: `/resharper/expui/DotCover/CoverageTreeNodeLocalFunction.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeMethod.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeModifierInternal.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeModifierPrivate.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeModifierProtected.svg`; also: `/resharper/DotCover/CoverageTreeNodeModifierProtectedInternal.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeModifierStatic.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeNamespace.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeOwnCoverage.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeProject.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeProperty.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeRegularRoot.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeSolutionRoot.svg`
- [ ] `/resharper/DotCover/CoverageTreeNodeStruct.svg`
- [ ] `/resharper/DotCover/DocumentSummaryFailure.svg`; also: `/resharper/expui/DotCover/DocumentSummaryFailure.svg`
- [ ] `/resharper/DotCover/DocumentSummaryNeutral.svg`; also: `/resharper/expui/DotCover/DocumentSummaryNeutral.svg`
- [ ] `/resharper/DotCover/DocumentSummarySuccess.svg`; also: `/resharper/expui/DotCover/DocumentSummarySuccess.svg`
- [ ] `/resharper/DotCover/FilterEditorAssembly.svg`
- [ ] `/resharper/DotCover/FilterEditorAttribute.svg`
- [ ] `/resharper/DotCover/FilterEditorClass.svg`
- [ ] `/resharper/DotCover/FilterEditorCreate.svg`
- [ ] `/resharper/DotCover/FilterEditorError.svg`
- [ ] `/resharper/DotCover/FilterEditorExclude.svg`
- [ ] `/resharper/DotCover/FilterEditorExcludeByAttribute.svg`
- [ ] `/resharper/DotCover/FilterEditorInclude.svg`
- [ ] `/resharper/DotCover/FilterEditorInfo.svg`
- [ ] `/resharper/DotCover/FilterEditorRemove.svg`
- [ ] `/resharper/DotCover/NotificationsError.svg`
- [ ] `/resharper/DotCover/NotificationsInfo.svg`
- [ ] `/resharper/DotCover/NotificationsWarning.svg`
- [ ] `/resharper/DotCover/OptionsContinuousTesting.svg`
- [ ] `/resharper/DotCover/OptionsEditor.svg`

## D82: dotMemory, dotTrace and dotCover (2 of 10)

- [ ] `/resharper/DotCover/OptionsFiltering.svg`
- [ ] `/resharper/DotCover/OptionsGeneral.svg`; also: `/resharper/Options/DotCoverIntegration.svg`
- [ ] `/resharper/DotCover/StatusBarCompleteFailure.svg`; also: `/resharper/expui/DotCover/StatusBarCompleteFailure.svg`
- [ ] `/resharper/DotCover/StatusBarCompleteSuccess.svg`; also: `/resharper/expui/DotCover/StatusBarCompleteSuccess.svg`
- [ ] `/resharper/DotCover/StatusBarOngoingFailure.svg`; also: `/resharper/expui/DotCover/StatusBarOngoingFailure.svg`
- [ ] `/resharper/DotCover/StatusBarOngoingSuccess.svg`; also: `/resharper/expui/DotCover/StatusBarOngoingSuccess.svg`
- [ ] `/resharper/DotCover/ToolbarCoverageTree.svg`
- [ ] `/resharper/DotCover/ToolbarDropCoverageData.svg`; also: `/resharper/expui/DotCover/ToolbarDropCoverageData.svg`
- [ ] `/resharper/DotCover/ToolbarExportReport.svg`; also: `/resharper/expui/DotCover/ToolbarExportReport.svg`
- [ ] `/resharper/DotCover/ToolbarExportReportHtml.svg`; also: `/resharper/expui/DotCover/ToolbarExportReportHtml.svg`
- [ ] `/resharper/DotCover/ToolbarExportReportJson.svg`; also: `/resharper/expui/DotCover/ToolbarExportReportJson.svg`
- [ ] `/resharper/DotCover/ToolbarExportReportXml.svg`; also: `/resharper/expui/DotCover/ToolbarExportReportXml.svg`
- [ ] `/resharper/DotCover/ToolbarExportSnapshot.svg`; also: `/resharper/expui/DotCover/ToolbarExportSnapshot.svg`
- [ ] `/resharper/DotCover/ToolbarFilterSettings.svg`
- [ ] `/resharper/DotCover/ToolbarHighlightedFilterSettings.svg`
- [ ] `/resharper/DotCover/ToolbarHotSpots.svg`
- [ ] `/resharper/DotCover/ToolbarInternalToolkit.svg`
- [ ] `/resharper/DotCover/ToolbarMatchWithProjectStructure.svg`
- [ ] `/resharper/DotCover/ToolbarTargetFramework.svg`; also: `/resharper/expui/DotCover/ToolbarTargetFramework.svg`
- [ ] `/resharper/DotCover/UnitTestingAppendToContinuousTestingSession.svg`; also: `/resharper/expui/DotCover/UnitTestingAppendToContinuousTestingSession.svg`
- [ ] `/resharper/DotCover/UnitTestingCoverAll.svg`; also: `/resharper/expui/DotCover/UnitTestingCoverAll.svg`
- [ ] `/resharper/DotCover/UnitTestingDebugWithBreakpoint.svg`
- [ ] `/resharper/DotCoverProduct/DotCover.svg`
- [ ] `/resharper/DotMemoryPublic/DotMemory.svg`
- [ ] `/resharper/DotMemoryPublic/Feedback.svg`
- [ ] `/resharper/DotMemoryPublic/OnlineHelp.svg`
- [ ] `/resharper/DotMemoryPublic/ProfileApplication.svg`
- [ ] `/resharper/DotMemoryUnitPrivate/DotMemoryUnitRun.svg`; also: `/resharper/expui/DotMemoryUnitPrivate/DotMemoryUnitRun.svg`
- [ ] `/resharper/DotMemoryUnitPrivate/DotMemoryUnitRunAll.svg`; also: `/resharper/expui/DotMemoryUnitPrivate/DotMemoryUnitRunAll.svg`
- [ ] `/resharper/DotProfiler/AddGrey.svg`
- [ ] `/resharper/DotProfiler/Attach.svg`
- [ ] `/resharper/DotProfiler/ConfiguratorClosedList.svg`
- [ ] `/resharper/DotProfiler/ConfiguratorError.svg`
- [ ] `/resharper/DotProfiler/ConfiguratorHomeHide.svg`
- [ ] `/resharper/DotProfiler/ConfiguratorOpenedList.svg`
- [ ] `/resharper/DotProfiler/ConfiguratorTransparentIntegration.svg`
- [ ] `/resharper/DotProfiler/ControllerPinOff.svg`
- [ ] `/resharper/DotProfiler/ControllerPinOn.svg`
- [ ] `/resharper/DotProfiler/Detach.svg`; also: `/resharper/expui/DotProfiler/Detach.svg`; same name: `/resharper/RiderDotMemorySvg/Detach.svg`
- [ ] `/resharper/DotProfiler/DotMemoryProfiling.svg`
- [ ] `/resharper/DotProfiler/EditName.svg` (14×13)
- [ ] `/resharper/DotProfiler/ExportWorkspace.svg` (12×12)

## D83: dotMemory, dotTrace and dotCover (3 of 10)

- [ ] `/resharper/DotProfiler/InactiveProcess.svg`
- [ ] `/resharper/DotProfiler/InfoNotification.svg`
- [ ] `/resharper/DotProfiler/Kill.svg`; also: `/resharper/expui/DotProfiler/Kill.svg`; same name: `/resharper/RiderDotMemorySvg/Kill.svg`
- [ ] `/resharper/DotProfiler/Magnifier.svg`
- [ ] `/resharper/DotProfiler/MonoTimeline.svg`; also: `/resharper/expui/DotProfiler/MonoTimeline.svg`
- [ ] `/resharper/DotProfiler/Next.svg`
- [ ] `/resharper/DotProfiler/NonFavorite.svg`
- [ ] `/resharper/DotProfiler/Prev.svg`
- [ ] `/resharper/DotProfiler/Profile.svg`
- [ ] `/resharper/DotProfiler/ProfileAll.svg`
- [ ] `/resharper/DotProfiler/ProfileAttach.svg`; also: `/resharper/expui/DotProfiler/ProfileAttach.svg`
- [ ] `/resharper/DotProfiler/ProfileLineByLine.svg`; also: `/resharper/expui/DotProfiler/ProfileLineByLine.svg`
- [ ] `/resharper/DotProfiler/ProfileSamplingNet3.svg`; also: `/resharper/expui/DotProfiler/ProfileSamplingNet3.svg`
- [ ] `/resharper/DotProfiler/ProfileTracing.svg`; also: `/resharper/expui/DotProfiler/ProfileTracing.svg`
- [ ] `/resharper/DotProfiler/ProfilingNotAvailable.svg`; also: `/resharper/expui/DotProfiler/ProfilingNotAvailable.svg`
- [ ] `/resharper/DotProfiler/RemoveRed.svg`
- [ ] `/resharper/DotProfiler/Restart.svg`; also: `/resharper/expui/DotProfiler/Restart.svg`
- [ ] `/resharper/DotProfiler/Shield.svg`
- [ ] `/resharper/DotProfiler/StartRecording.svg`; also: `/resharper/expui/DotProfiler/StartRecording.svg`
- [ ] `/resharper/DotProfiler/TempStorage.svg`; also: `/resharper/expui/DotProfiler/TempStorage.svg`
- [ ] `/resharper/DotProfiler/UnityTimeline.svg`; also: `/resharper/expui/DotProfiler/UnityTimeline.svg`
- [ ] `/resharper/DotProfilerAppKind/AnyDotNet.svg`
- [ ] `/resharper/DotProfilerAppKind/AnyDotNetMin.svg`
- [ ] `/resharper/DotProfilerAppKind/Azure.svg`
- [ ] `/resharper/DotProfilerAppKind/Coreclr.svg`
- [ ] `/resharper/DotProfilerAppKind/CoreclrMin.svg`; also: `/resharper/expui/DotProfilerAppKind/CoreclrMin.svg`
- [ ] `/resharper/DotProfilerAppKind/Iis.svg`
- [ ] `/resharper/DotProfilerAppKind/IisExpress.svg`
- [ ] `/resharper/DotProfilerAppKind/IisExpressMin.svg`
- [ ] `/resharper/DotProfilerAppKind/IisMin.svg`
- [ ] `/resharper/DotProfilerAppKind/Maui.svg`
- [ ] `/resharper/DotProfilerAppKind/MauiMin.svg`
- [ ] `/resharper/DotProfilerAppKind/MetroApp.svg`
- [ ] `/resharper/DotProfilerAppKind/MetroMin.svg`
- [ ] `/resharper/DotProfilerAppKind/MonoApp.svg`
- [ ] `/resharper/DotProfilerAppKind/MonoAppMin.svg`; also: `/resharper/expui/DotProfilerAppKind/MonoAppMin.svg`
- [ ] `/resharper/DotProfilerAppKind/Obsolete.svg`
- [ ] `/resharper/DotProfilerAppKind/ObsoleteMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteAnyDotNet.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteAnyDotNetMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteCoreclr.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteCoreclrMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteIis.svg`

## D84: dotMemory, dotTrace and dotCover (4 of 10)

- [ ] `/resharper/DotProfilerAppKind/RemoteIisExpress.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteIisExpressMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteIisMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteMetroApp.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteMetroMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteMonoApp.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteMonoAppMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteSilverlightApp.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteSilverlightMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteStandaloneApp.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteStandaloneMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteUnityAppMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteWcfMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteWcfServiceApp.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteWebDev.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteWebDevMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteWindowsService.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteWindowsServiceMin.svg`
- [ ] `/resharper/DotProfilerAppKind/SilverlightApp.svg`
- [ ] `/resharper/DotProfilerAppKind/SilverlightMin.svg`
- [ ] `/resharper/DotProfilerAppKind/StandaloneApp.svg`
- [ ] `/resharper/DotProfilerAppKind/StandaloneMin.svg`
- [ ] `/resharper/DotProfilerAppKind/UnitTestMin.svg`
- [ ] `/resharper/DotProfilerAppKind/UnityAppMin.svg`
- [ ] `/resharper/DotProfilerAppKind/UnrealEngine.svg`
- [ ] `/resharper/DotProfilerAppKind/UnrealEngine2.svg`
- [ ] `/resharper/DotProfilerAppKind/UnrealEngineMin.svg`
- [ ] `/resharper/DotProfilerAppKind/WcfMin.svg`
- [ ] `/resharper/DotProfilerAppKind/WcfServiceApp.svg`
- [ ] `/resharper/DotProfilerAppKind/WebDev.svg`
- [ ] `/resharper/DotProfilerAppKind/WebDevMin.svg`
- [ ] `/resharper/DotProfilerAppKind/WindowsService.svg`
- [ ] `/resharper/DotProfilerAppKind/WindowsServiceMin.svg`
- [ ] `/resharper/DotTraceCore/AddComparisonSnapshot.svg`
- [ ] `/resharper/DotTraceCore/BackTraces.svg`; also: `/resharper/expui/DotTraceCore/BackTraces.svg`
- [ ] `/resharper/DotTraceCore/BackTracesDisable.svg`
- [ ] `/resharper/DotTraceCore/CallTreeBack.svg`
- [ ] `/resharper/DotTraceCore/CallTreeClose.svg`
- [ ] `/resharper/DotTraceCore/CallTreeSearch.svg`
- [ ] `/resharper/DotTraceCore/CallTreeSearchVs.svg`
- [ ] `/resharper/DotTraceCore/CalltreeTransitionDown.svg`
- [ ] `/resharper/DotTraceCore/ChangeSnapshotOrder.svg`

## D85: dotMemory, dotTrace and dotCover (5 of 10)

- [ ] `/resharper/DotTraceCore/ClearFilters.svg`; also: `/resharper/expui/DotTraceCore/ClearFilters.svg`
- [ ] `/resharper/DotTraceCore/CompareMode.svg`
- [ ] `/resharper/DotTraceCore/DatailsTableOpen.svg`
- [ ] `/resharper/DotTraceCore/DebugOutputEvent.svg`
- [ ] `/resharper/DotTraceCore/DotInstantProcess.svg`
- [ ] `/resharper/DotTraceCore/DotInstantRun.svg`
- [ ] `/resharper/DotTraceCore/DotTrace16.svg`
- [ ] `/resharper/DotTraceCore/DotTraceBackDisable.svg`
- [ ] `/resharper/DotTraceCore/DotTraceForwardDisable.svg`
- [ ] `/resharper/DotTraceCore/DotTraceNoBuild.svg`
- [ ] `/resharper/DotTraceCore/DotTraceWindowsIcon.svg`
- [ ] `/resharper/DotTraceCore/Events.svg`
- [ ] `/resharper/DotTraceCore/ExceptionEvent.svg`
- [ ] `/resharper/DotTraceCore/FileInputEvent.svg`
- [ ] `/resharper/DotTraceCore/FileOperationEvent.svg`
- [ ] `/resharper/DotTraceCore/FileOutputEvent.svg`
- [ ] `/resharper/DotTraceCore/FlameGraph.svg`; also: `/resharper/expui/DotTraceCore/FlameGraph.svg`
- [ ] `/resharper/DotTraceCore/FoundMethod.svg`; also: `/resharper/expui/DotTraceCore/FoundMethod.svg`
- [ ] `/resharper/DotTraceCore/HttpRequestEvent.svg`
- [ ] `/resharper/DotTraceCore/InfoVs.svg`
- [ ] `/resharper/DotTraceCore/JitEvent.svg`
- [ ] `/resharper/DotTraceCore/LegendBlockingGc.svg`
- [ ] `/resharper/DotTraceCore/LegendCpuUtilization.svg`
- [ ] `/resharper/DotTraceCore/LegendCurrent.svg`
- [ ] `/resharper/DotTraceCore/LegendReady.svg`
- [ ] `/resharper/DotTraceCore/LegendUiFreeze.svg`
- [ ] `/resharper/DotTraceCore/LegendWaiting.svg`
- [ ] `/resharper/DotTraceCore/Linked.svg`; also: `/resharper/expui/DotTraceCore/Linked.svg`
- [ ] `/resharper/DotTraceCore/Loading.svg`
- [ ] `/resharper/DotTraceCore/Methods.svg`; also: `/resharper/expui/DotTraceCore/Methods.svg`
- [ ] `/resharper/DotTraceCore/NoSystemCode.svg`; also: `/resharper/expui/DotTraceCore/NoSystemCode.svg`
- [ ] `/resharper/DotTraceCore/OpenExtraSnapshot.svg`
- [ ] `/resharper/DotTraceCore/PlainListGroupByClass.svg`
- [ ] `/resharper/DotTraceCore/PlainListToolwindow.svg`
- [ ] `/resharper/DotTraceCore/ProcessOverview.svg`
- [ ] `/resharper/DotTraceCore/RecursionFoldable.svg`; also: `/resharper/expui/DotTraceCore/RecursionFoldable.svg`
- [ ] `/resharper/DotTraceCore/RecursionFolded.svg`; also: `/resharper/expui/DotTraceCore/RecursionFolded.svg`
- [ ] `/resharper/DotTraceCore/SearchClose.svg`
- [ ] `/resharper/DotTraceCore/SearchDoubleNext.svg`
- [ ] `/resharper/DotTraceCore/SearchNext.svg`
- [ ] `/resharper/DotTraceCore/SearchReview.svg`
- [ ] `/resharper/DotTraceCore/SnapshotOverview.svg`
- [ ] `/resharper/DotTraceCore/SortArrowDown.svg`

## D86: dotMemory, dotTrace and dotCover (6 of 10)

- [ ] `/resharper/DotTraceCore/SortArrowUp.svg`
- [ ] `/resharper/DotTraceCore/SqlCommandEvent.svg`
- [ ] `/resharper/DotTraceCore/SqlFilterMore.svg`
- [ ] `/resharper/DotTraceCore/SqlFilterMoreHover.svg`
- [ ] `/resharper/DotTraceCore/SystemCodeDisable.svg`
- [ ] `/resharper/DotTraceCore/SystemFoldingFold.svg`; also: `/resharper/expui/DotTraceCore/SystemFoldingFold.svg`
- [ ] `/resharper/DotTraceCore/SystemFoldingUnfold.svg`; also: `/resharper/expui/DotTraceCore/SystemFoldingUnfold.svg`
- [ ] `/resharper/DotTraceCore/TableSearch.svg`
- [ ] `/resharper/DotTraceCore/TimelineCallStacks.svg`; also: `/resharper/expui/DotTraceCore/TimelineCallStacks.svg`
- [ ] `/resharper/DotTraceCore/TimelineFileIO.svg`
- [ ] `/resharper/DotTraceCore/TimelineFilters.svg`
- [ ] `/resharper/DotTraceCore/TimelineHttpRequests.svg`
- [ ] `/resharper/DotTraceCore/TimelineSql.svg`
- [ ] `/resharper/DotTraceCore/TimeRangeInterval.svg`
- [ ] `/resharper/DotTraceCore/TimeRangeSelectedInterval.svg`
- [ ] `/resharper/DotTraceCore/TimeRangeTimestamp.svg`
- [ ] `/resharper/DotTraceCore/TimeRangeTotalTime.svg`
- [ ] `/resharper/DotTraceCore/TimeRangeVisible.svg`
- [ ] `/resharper/DotTraceCore/TreePath.svg`
- [ ] `/resharper/DotTraceCore/UtrProfileAll.svg`; also: `/resharper/expui/DotTraceCore/UtrProfileAll.svg`
- [ ] `/resharper/DotTraceLegacy/BackTrace.svg`
- [ ] `/resharper/DotTraceLegacy/CallTree.svg`
- [ ] `/resharper/DotTraceLegacy/ClassId.svg`
- [ ] `/resharper/DotTraceLegacy/CompareSnapshots.svg`; same name: `/resharper/RiderDotMemorySvg/CompareSnapshots.svg`
- [ ] `/resharper/DotTraceLegacy/CopyIcon.svg`
- [ ] `/resharper/DotTraceLegacy/DiffTabPage.svg`
- [ ] `/resharper/DotTraceLegacy/EventWaiting.svg`
- [ ] `/resharper/DotTraceLegacy/FindFunction.svg`
- [ ] `/resharper/DotTraceLegacy/HotSpot.svg`
- [ ] `/resharper/DotTraceLegacy/HotSpots.svg`
- [ ] `/resharper/DotTraceLegacy/InfoView.svg`
- [ ] `/resharper/DotTraceLegacy/ModeHotspotsView.svg`
- [ ] `/resharper/DotTraceLegacy/ModeNamedRoots.svg`
- [ ] `/resharper/DotTraceLegacy/ModePlainView.svg`
- [ ] `/resharper/DotTraceLegacy/ModeReversedView.svg`
- [ ] `/resharper/DotTraceLegacy/ModeStraightView.svg`
- [ ] `/resharper/DotTraceLegacy/ModeStraightViewPerThread.svg`
- [ ] `/resharper/DotTraceLegacy/OpenSnapshot.svg`
- [ ] `/resharper/DotTraceLegacy/OpenTab.svg`
- [ ] `/resharper/DotTraceLegacy/PlainList.svg`
- [ ] `/resharper/DotTraceLegacy/SaveSnapshot.svg`
- [ ] `/resharper/DotTraceLegacy/ShowHideZeroPercent.svg`

## D87: dotMemory, dotTrace and dotCover (7 of 10)

- [ ] `/resharper/DpaCore/AspControllerActionDuration.svg`; also: `/resharper/expui/DpaCore/AspControllerActionDuration.svg`
- [ ] `/resharper/DpaCore/AspHandlerDuration.svg`; also: `/resharper/expui/DpaCore/AspHandlerDuration.svg`
- [ ] `/resharper/DpaCore/AspViewComponentDuration.svg`; also: `/resharper/expui/DpaCore/AspViewComponentDuration.svg`
- [ ] `/resharper/DpaCore/DPALogo.svg`
- [ ] `/resharper/DpaCore/DpaOff.svg`; also: `/resharper/expui/DpaCore/DpaOff.svg`
- [ ] `/resharper/DpaCore/DpaProgress1.svg`; also: `/resharper/DpaCore/DpaProgress2.svg`, `/resharper/DpaCore/DpaProgress3.svg`, `/resharper/DpaCore/DpaProgress4.svg`, `/resharper/DpaCore/DpaProgress5.svg`, `/resharper/DpaCore/DpaProgress6.svg`, `/resharper/expui/DpaCore/DpaProgress1.svg`, `/resharper/expui/DpaCore/DpaProgress2.svg`, `/resharper/expui/DpaCore/DpaProgress3.svg`, `/resharper/expui/DpaCore/DpaProgress4.svg`, `/resharper/expui/DpaCore/DpaProgress5.svg`, `/resharper/expui/DpaCore/DpaProgress6.svg`
- [ ] `/resharper/DpaCore/DpaWarning.svg`; also: `/resharper/expui/DpaCore/DpaWarning.svg`
- [ ] `/resharper/DpaCore/Loh.svg`; also: `/resharper/expui/DpaCore/Loh.svg`
- [ ] `/resharper/DpaCore/ScrollDown.svg`; also: `/resharper/expui/DpaCore/ScrollDown.svg`
- [ ] `/resharper/DpaCore/ScrollMiddle.svg`; also: `/resharper/expui/DpaCore/ScrollMiddle.svg`
- [ ] `/resharper/DpaCore/ScrollUp.svg`; also: `/resharper/expui/DpaCore/ScrollUp.svg`
- [ ] `/resharper/DpaCore/Soh.svg`; also: `/resharper/expui/DpaCore/Soh.svg`
- [ ] `/resharper/DpaCore/SqlCommandCount.svg`; also: `/resharper/expui/DpaCore/SqlCommandCount.svg`
- [ ] `/resharper/DpaCore/SqlCommandDuration.svg`; also: `/resharper/expui/DpaCore/SqlCommandDuration.svg`
- [ ] `/resharper/DpaCore/SqlConnectionCount.svg`; also: `/resharper/expui/DpaCore/SqlConnectionCount.svg`
- [ ] `/resharper/DpaCore/SqlRecordCount.svg`; also: `/resharper/expui/DpaCore/SqlRecordCount.svg`
- [ ] `/resharper/MessageBox/CloseNotification.svg`; also: `/resharper/DotProfiler/CloseNotification.svg`
- [ ] `/resharper/RiderDotMemorySvg/AddToFavourite.svg`
- [ ] `/resharper/RiderDotMemorySvg/AddToFavouriteDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/AddToFavouriteRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/AddToFavouriteRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ArrayIndicatorDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ArrayIndicatorLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ArrowDownDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ArrowDownLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/AssemblyDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/AssemblyLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartAllocatedInLoh.svg`; also: `/resharper/RiderDotMemorySvg/ChartAllocatedInLohRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartAllocatedInLohDark.svg`; also: `/resharper/RiderDotMemorySvg/ChartAllocatedInLohRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartFullAllocations.svg`; also: `/resharper/RiderDotMemorySvg/ChartFullAllocationsRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartFullAllocationsDark.svg`; also: `/resharper/RiderDotMemorySvg/ChartFullAllocationsRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartGCTime.svg`; also: `/resharper/RiderDotMemorySvg/ChartGCTimeRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartGCTimeDark.svg`; also: `/resharper/RiderDotMemorySvg/ChartGCTimeRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartHeapGen0.svg`; also: `/resharper/RiderDotMemorySvg/ChartHeapGen0RiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartHeapGen0Dark.svg`; also: `/resharper/RiderDotMemorySvg/ChartHeapGen0RiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartHeapGen1.svg`; also: `/resharper/RiderDotMemorySvg/ChartHeapGen1RiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartHeapGen1Dark.svg`; also: `/resharper/RiderDotMemorySvg/ChartHeapGen1RiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartHeapGen2.svg`; also: `/resharper/RiderDotMemorySvg/ChartHeapGen2RiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartHeapGen2Dark.svg`; also: `/resharper/RiderDotMemorySvg/ChartHeapGen2RiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartLOHandPoh.svg`; also: `/resharper/RiderDotMemorySvg/ChartLOHandPohRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartLOHandPohDark.svg`; also: `/resharper/RiderDotMemorySvg/ChartLOHandPohRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartSampledAllocations.svg`; also: `/resharper/RiderDotMemorySvg/ChartSampledAllocationsRiderLight.svg`

## D88: dotMemory, dotTrace and dotCover (8 of 10)

- [ ] `/resharper/RiderDotMemorySvg/ChartSampledAllocationsDark.svg`; also: `/resharper/RiderDotMemorySvg/ChartSampledAllocationsRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartSplitRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartSplitRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartTotalUsed.svg`; also: `/resharper/RiderDotMemorySvg/ChartTotalUsedRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartTotalUsedDark.svg`; also: `/resharper/RiderDotMemorySvg/ChartTotalUsedRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartUnmanagedMemory.svg`; also: `/resharper/RiderDotMemorySvg/ChartUnmanagedMemoryRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartUnmanagedMemoryDark.svg`; also: `/resharper/RiderDotMemorySvg/ChartUnmanagedMemoryRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ClassDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ClassLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ClearSearchDarcula.svg`
- [ ] `/resharper/RiderDotMemorySvg/ClearSearchIdeaLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ClearSearchRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ClearSearchRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/CloneAnalysisIconRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/CloneAnalysisIconRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/CloseSmallRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/CloseSmallRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/CollapseTree.svg`
- [ ] `/resharper/RiderDotMemorySvg/CollapsibleDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/CollapsibleLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/CompareSnapshotsDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/CompareSnapshotsRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/CompareSnapshotsRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ComparisonDarcula.svg`; also: `/resharper/RiderDotMemorySvg/ComparisonIdeaLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ComparisonRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ComparisonRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ConstructorDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ConstructorLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/DelegateDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/DelegateLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/DetachDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/DetachRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/DetachRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/DotMemoryProfiler.svg`
- [ ] `/resharper/RiderDotMemorySvg/DotMemoryProfilerDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/DotMemoryProfilerRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/DotMemoryProfilerRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/EditPencilDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/EditPencilLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/EnumDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/EnumLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ExpandableDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ExpandableLight.svg`

## D89: dotMemory, dotTrace and dotCover (9 of 10)

- [ ] `/resharper/RiderDotMemorySvg/ExpandTree.svg`
- [ ] `/resharper/RiderDotMemorySvg/Favourite.svg`; also: `/resharper/RiderDotMemorySvg/FavouriteDark.svg`, `/resharper/RiderDotMemorySvg/FavouriteRiderDark.svg`, `/resharper/RiderDotMemorySvg/FavouriteRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/FieldDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/FieldLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/FilterDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/FilterRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/FilterRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ForceGC.svg`
- [ ] `/resharper/RiderDotMemorySvg/ForceGCDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ForceGCRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ForceGCRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/GetSnapshot.svg`
- [ ] `/resharper/RiderDotMemorySvg/GetSnapshotByConditionOnRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/GetSnapshotByConditionOnRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/GetSnapshotByConditionPauseRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/GetSnapshotByConditionPauseRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/GetSnapshotByConditionRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/GetSnapshotByConditionRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/GetSnapshotRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/GetSnapshotRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/GroupByDarcula.svg`
- [ ] `/resharper/RiderDotMemorySvg/GroupByIdeaLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/GroupByRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/GroupByRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/InterfaceDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/InterfaceLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/KillDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/KillRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/KillRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/MethodDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/MethodLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/NamespaceDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/NamespaceLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ObjectDarkula.svg`; also: `/resharper/RiderDotMemorySvg/ObjectIdeaLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ObjectRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ObjectRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ObjectSetDarkula.svg`; also: `/resharper/RiderDotMemorySvg/ObjectSetIdeaLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ObjectSetRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ObjectSetRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/OpenAllocatedObjectsBtnRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/OpenAllocatedObjectsBtnRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/OpenAnalysisIconRiderDark.svg`

## D90: dotMemory, dotTrace and dotCover (10 of 10)

- [ ] `/resharper/RiderDotMemorySvg/OpenAnalysisIconRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/OpenProcessDump.svg`
- [ ] `/resharper/RiderDotMemorySvg/OpenProcessDumpDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/OpenProcessDumpRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/OpenProcessDumpRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/OpenWorkspace.svg`
- [ ] `/resharper/RiderDotMemorySvg/OpenWorkspaceDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/OpenWorkspaceRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/OpenWorkspaceRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/PreviewDetailsDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/PreviewDetailsRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/PreviewDetailsRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/RunningProcess.svg`
- [ ] `/resharper/RiderDotMemorySvg/RunningProcessActive.svg`
- [ ] `/resharper/RiderDotMemorySvg/RunningProcessActiveRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/RunningProcessActiveRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/RunningProcessDark.svg`; also: `/resharper/RiderDotMemorySvg/RunningProcessActiveDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/RunningProcessRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/RunningProcessRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/SearchDarcula.svg`; also: `/resharper/RiderDotMemorySvg/SearchIdeaLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/SearchFieldWithHistory.svg`
- [ ] `/resharper/RiderDotMemorySvg/SearchRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/SearchRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ShowInfoDarcula.svg`; also: `/resharper/RiderDotMemorySvg/ShowInfoIdeaLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ShowInfoRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ShowInfoRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ShowRetainedObjectsDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ShowRetainedObjectsLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/StructDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/StructLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/SubsystemsResetIcon.svg`
- [ ] `/resharper/RiderDotMemorySvg/SwitchSubsystemsKindIcon.svg`
- [ ] `/resharper/RiderDotMemorySvg/TrafficDarcula.svg`; also: `/resharper/RiderDotMemorySvg/TrafficIdeaLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/TrafficRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/TrafficRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/UnresolvedFieldDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/UnresolvedFieldLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/UnselectallDark.svg`; also: `/resharper/RiderDotMemorySvg/UnselectallRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ViewMemoryAllocations.svg`
- [ ] `/resharper/RiderDotMemorySvg/ViewMemoryAllocationsDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ViewMemoryAllocationsRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ViewMemoryAllocationsRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/WarningDark.svg`; also: `/resharper/RiderDotMemorySvg/WarningLight.svg`

## D91: ReSharper: options, Visual Studio and product UI (1 of 5)

- [ ] `/icons/ContextAction(RiderDark).svg`; also: `/icons/themes/dark/ContextAction.svg`
- [ ] `/icons/ContextAction(RiderNight).svg`
- [ ] `/icons/RefactorThis(RiderDark).svg`; also: `/icons/themes/dark/RefactorThis.svg`
- [ ] `/icons/RefactorThis(RiderLight).svg`; also: `/icons/themes/light/RefactorThis.svg`
- [ ] `/icons/RefactorThis(RiderNight).svg`
- [ ] `/icons/remove-hover.svg` (18×18)
- [ ] `/icons/tree_black_right_arrow.svg`
- [ ] `/icons/tree_white_down_arrow.svg`
- [ ] `/icons/tree_white_right_arrow.svg`
- [ ] `/icons/treeDownArrow.svg`
- [ ] `/icons/treeRightArrow.svg`
- [ ] `/resharper/AzureAppService/MicrosoftWebFunctions.svg`; also: `/resharper/expui/AzureAppService/MicrosoftWebFunctions.svg`
- [ ] `/resharper/AzureFrontend/FunctionAppRun.svg`; also: `/resharper/expui/AzureFrontend/FunctionAppRun.svg`
- [ ] `/resharper/AzureFrontend/FunctionAppTemplateAzureFunc.svg`; also: `/resharper/expui/AzureFrontend/FunctionAppTemplateAzureFunc.svg`
- [ ] `/resharper/AzureStorage/MicrosoftStorageAzuriteDefault.svg`; also: `/resharper/expui/AzureStorage/MicrosoftStorageAzuriteDefault.svg`
- [ ] `/resharper/AzureStorage/MicrosoftStorageAzuriteRunning.svg`; also: `/resharper/expui/AzureStorage/MicrosoftStorageAzuriteRunning.svg`
- [ ] `/resharper/AzureStorage/MicrosoftStorageAzuriteStopped.svg`; also: `/resharper/expui/AzureStorage/MicrosoftStorageAzuriteStopped.svg`
- [ ] `/resharper/CommonFeaturesOptions/CodeStyleSharing.svg`
- [ ] `/resharper/CommonFeaturesOptions/CsharpOptionPage.svg`; also: `/resharper/expui/CommonFeaturesOptions/CsharpOptionPage.svg`
- [ ] `/resharper/CommonFeaturesOptions/Inc.svg`
- [ ] `/resharper/CommonFeaturesOptions/LanguagesCommon.svg`
- [ ] `/resharper/CommonFeaturesOptions/Master.svg`
- [ ] `/resharper/CommonFeaturesOptions/Vbnet.svg`; also: `/resharper/expui/CommonFeaturesOptions/Vbnet.svg`
- [ ] `/resharper/DesignSystem/BackMenu16.svg`
- [ ] `/resharper/DesignSystem/CancelSearch12.svg`
- [ ] `/resharper/DesignSystem/ErrorIcons16.svg`
- [ ] `/resharper/DesignSystem/InformationIcons16.svg`
- [ ] `/resharper/DesignSystem/MoreMenu16.svg`
- [ ] `/resharper/DesignSystem/SearchIconSearch12.svg`
- [ ] `/resharper/DesignSystem/ShevronMenu12.svg`
- [ ] `/resharper/DesignSystem/SuccessIcons16.svg`
- [ ] `/resharper/DesignSystem/WarningIcons16.svg`
- [ ] `/resharper/DockPlacement/DocingRightHalf.svg`
- [ ] `/resharper/DockPlacement/DocingToBottom.svg`
- [ ] `/resharper/DockPlacement/DockingBottomHalf.svg`
- [ ] `/resharper/DockPlacement/DockingCenter.svg`
- [ ] `/resharper/DockPlacement/DockingLeftHalf.svg`
- [ ] `/resharper/DockPlacement/DockingToLeft.svg`

## D92: ReSharper: options, Visual Studio and product UI (2 of 5)

- [ ] `/resharper/DockPlacement/DockingTopHalf.svg`
- [ ] `/resharper/DockPlacement/DockingToRight.svg`
- [ ] `/resharper/DockPlacement/DockingToTop.svg`
- [ ] `/resharper/EntityFramework/EntityFramework.svg`; also: `/resharper/expui/EntityFramework/EntityFramework.svg`
- [ ] `/resharper/ExtensionManager/ExtensionBlank.svg`
- [ ] `/resharper/ExtensionManager/ExtensionDownlodCounter.svg`
- [ ] `/resharper/ExtensionManager/ExtensionInstall.svg`
- [ ] `/resharper/ExtensionManager/ExtensionLastPublished.svg`
- [ ] `/resharper/ExtensionManager/ExtensionLink.svg`
- [ ] `/resharper/ExtensionManager/ExtensionTags.svg`
- [ ] `/resharper/ExtensionManager/ExtensionViewInformation.svg`
- [ ] `/resharper/FeatureAltering/NullChecking.svg`; also: `/resharper/expui/FeatureAltering/NullChecking.svg`
- [ ] `/resharper/HomeMode/GeneralGrey32.svg`
- [ ] `/resharper/HomeMode/UnrealEngineWhite40.svg`
- [ ] `/resharper/Ide/ExportText.svg`; also: `/resharper/expui/Ide/ExportText.svg`
- [ ] `/resharper/Ide/ExportXml.svg`; also: `/resharper/Ide/XmlDocument.svg`, `/resharper/expui/Ide/ExportXml.svg`, `/resharper/expui/Ide/XmlDocument.svg`
- [ ] `/resharper/Ide/HtmlDocument.svg`; also: `/resharper/expui/Ide/HtmlDocument.svg`
- [ ] `/resharper/Ide/InternalPage.svg`; also: `/resharper/expui/Ide/InternalPage.svg`
- [ ] `/resharper/Ide/PreviewToggle.svg`; also: `/resharper/expui/Ide/PreviewToggle.svg`
- [ ] `/resharper/Ide/SearchResults.svg`; also: `/resharper/expui/Ide/SearchResults.svg`
- [ ] `/resharper/Ide/TextDocument.svg`; also: `/resharper/expui/Ide/TextDocument.svg`
- [ ] `/resharper/Ide/UsageAll.svg`; also: `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowAll.svg`
- [ ] `/resharper/InsightUnity/InsightHot.svg`
- [ ] `/resharper/InsightUnity/InsightOdin.svg`; also: `/resharper/expui/InsightUnity/InsightOdin.svg`
- [ ] `/resharper/InsightUnity/InsightUnity.svg`; also: `/resharper/expui/InsightUnity/InsightUnity.svg`
- [ ] `/resharper/Options/ConnectionSettings.svg`; also: `/resharper/expui/Options/ConnectionSettings.svg`
- [ ] `/resharper/Options/CopyBetweenLayers.svg`
- [ ] `/resharper/Options/CopySettingsLarge.svg`
- [ ] `/resharper/Options/EditLayer.svg`; also: `/resharper/expui/Options/EditLayer.svg`
- [ ] `/resharper/Options/EnvironmentGeneral.svg`
- [ ] `/resharper/Options/ExportLayerLarge.svg`
- [ ] `/resharper/Options/ExtensionManager.svg`; also: `/resharper/expui/Options/ExtensionManager.svg`
- [ ] `/resharper/Options/ImportExportLayer.svg`
- [ ] `/resharper/Options/ImportExportLayer3.svg`
- [ ] `/resharper/Options/ImportLayerLarge.svg`
- [ ] `/resharper/Options/LayerThisComputer.svg`
- [ ] `/resharper/Options/MountLayer.svg`
- [ ] `/resharper/Options/Plugins.svg`

## D93: ReSharper: options, Visual Studio and product UI (3 of 5)

- [ ] `/resharper/Options/ResetLayerLarge.svg`
- [ ] `/resharper/Options/SettingsLayersLarge.svg`
- [ ] `/resharper/Options/Snail.svg`
- [ ] `/resharper/Options/Updates.svg`; also: `/resharper/expui/Options/Updates.svg`; sister: apps/updates
- [ ] `/resharper/Qodana/Qodana.svg`
- [ ] `/resharper/RealtimeChart/ConfiguratorLegendCpu.svg`
- [ ] `/resharper/RealtimeChart/ConfiguratorLegendMemory.svg`
- [ ] `/resharper/RealtimeChart/ConfiguratorLegendSS.svg`
- [ ] `/resharper/ReSharperAiui/AILogo16.svg`
- [ ] `/resharper/ReSharperAiui/ReSharperAI16.svg`
- [ ] `/resharper/SkipItemsDialog/SkipItemsAddMask.svg`
- [ ] `/resharper/SkipItemsDialog/SkipItemsEditMask.svg`
- [ ] `/resharper/SkipItemsDialog/SkipItemsRemoveMask.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoBuild.svg`; also: `/resharper/expui/SolBuilderDuo/SolBuilderDuoBuild.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoBuildSelection.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoBuildStatusUpToDate.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoCancel.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoClean.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoCleanSelection.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoDebugDontBuild.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoDebugSelection.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowConsole.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowErrors.svg`; also: `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowErrorsOnly.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowOutput.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowService.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowWarnings.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowWarningsAndErrors.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoRebuild.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoRebuildSelection.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoRepeat.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoRun.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoRunDontBuild.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoRunningBuild.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoRunningBuildError.svg`
- [ ] `/resharper/SolBuilderDuo/SolBuilderDuoRunSelection.svg`
- [ ] `/resharper/SolBuilderDuo/VsShortcutOptionsPage.svg`
- [ ] `/resharper/Special/InvalidIcon.svg`
- [ ] `/resharper/Special/Placeholder.svg`
- [ ] `/resharper/SubsystemsManagementCore/Subsystems.svg`

## D94: ReSharper: options, Visual Studio and product UI (4 of 5)

- [ ] `/resharper/SubsystemsManagementCore/SubsystemSettings.svg`
- [ ] `/resharper/ToolWindowButtons/AutoHideOff.svg`
- [ ] `/resharper/ToolWindowButtons/AutoHideOffHover.svg`
- [ ] `/resharper/ToolWindowButtons/AutoHideOffUnfocused.svg`
- [ ] `/resharper/ToolWindowButtons/AutoHideOn.svg`
- [ ] `/resharper/ToolWindowButtons/AutoHideOnHover.svg`
- [ ] `/resharper/ToolWindowButtons/AutoHideOnUnfocused.svg`
- [ ] `/resharper/ToolWindowButtons/Close.svg`
- [ ] `/resharper/ToolWindowButtons/CloseHover.svg`
- [ ] `/resharper/ToolWindowButtons/CloseUnfocused.svg`
- [ ] `/resharper/ToolWindowButtons/OptionsHover.svg`
- [ ] `/resharper/ToolWindowButtons/OptionsUnfocused.svg`
- [ ] `/resharper/ToolWindowPattern/Pattern.svg`
- [ ] `/resharper/ToolWindowPattern/PatternUnfocused.svg`
- [ ] `/resharper/ToolWindowSizeButton/Maximize.svg`
- [ ] `/resharper/ToolWindowSizeButton/MaximizeHover.svg`
- [ ] `/resharper/ToolWindowSizeButton/MaximizeUnfocused.svg`
- [ ] `/resharper/ToolWindowSizeButton/Minimize.svg`
- [ ] `/resharper/ToolWindowSizeButton/MinimizeHover.svg`
- [ ] `/resharper/ToolWindowSizeButton/MinimizeUnfocused.svg`
- [ ] `/resharper/UsageStatistics/ProductUsagePage.svg`; also: `/resharper/expui/UsageStatistics/ProductUsagePage.svg`
- [ ] `/resharper/VisualStudio/IncompleteOverlay.svg`
- [ ] `/resharper/VisualStudio/Vs0x10.svg`
- [ ] `/resharper/VisualStudio/Vs0x10Preview.svg`
- [ ] `/resharper/VisualStudio/Vs0x10Previewunavailable.svg`
- [ ] `/resharper/VisualStudio/Vs0x10unavailable.svg`
- [ ] `/resharper/VisualStudio/Vs15.svg`
- [ ] `/resharper/VisualStudio/Vs15unavailable.svg`
- [ ] `/resharper/VisualStudio/Vs2005.svg`
- [ ] `/resharper/VisualStudio/Vs2005unavailable.svg`
- [ ] `/resharper/VisualStudio/Vs2008.svg`
- [ ] `/resharper/VisualStudio/Vs2008unavailable.svg`
- [ ] `/resharper/VisualStudio/Vs2010.svg`
- [ ] `/resharper/VisualStudio/Vs2010unavailable.svg`
- [ ] `/resharper/VisualStudio/Vs2012.svg`; same name: `/resharper/VisualStudio/Vs2013.svg`
- [ ] `/resharper/VisualStudio/Vs2012unavailable.svg`
- [ ] `/resharper/VisualStudio/Vs2013unavailable.svg`
- [ ] `/resharper/VisualStudio/Vs2015.svg`

## D95: ReSharper: options, Visual Studio and product UI (5 of 5)

- [ ] `/resharper/VisualStudio/Vs2015unavailable.svg`
- [ ] `/resharper/VisualStudio/Vs2017.svg`
- [ ] `/resharper/VisualStudio/Vs2017Preview.svg`
- [ ] `/resharper/VisualStudio/Vs2017Previewunavailable.svg`
- [ ] `/resharper/VisualStudio/Vs2017unavailable.svg`
- [ ] `/resharper/VisualStudio/Vs2019.svg`
- [ ] `/resharper/VisualStudio/Vs2019Preview.svg`
- [ ] `/resharper/VisualStudio/Vs2019Previewunavailable.svg`
- [ ] `/resharper/VisualStudio/Vs2019unavailable.svg`
- [ ] `/resharper/VisualStudio/Vs2022.svg`
- [ ] `/resharper/VisualStudio/Vs2022Preview.svg`
- [ ] `/resharper/VisualStudio/Vs2022Previewunavailable.svg`
- [ ] `/resharper/VisualStudio/Vs2022unavailable.svg`
- [ ] `/resharper/VisualStudio/VsNoname.svg`
- [ ] `/resharper/VisualStudio/VsNonameunavailable.svg`
- [ ] `/resharper/VsDebugger/BreakpointConditionalDisabled.svg`
- [ ] `/resharper/VsDebugger/BreakpointConditionalEnabled.svg`
- [ ] `/resharper/VsDebugger/BreakpointDeleted.svg`
- [ ] `/resharper/VsDebugger/BreakpointDisabled.svg`
- [ ] `/resharper/VsDebugger/BreakpointEnabled.svg`
- [ ] `/resharper/VsDebugger/BreakpointTraceConditionalDisabled.svg`
- [ ] `/resharper/VsDebugger/BreakpointTraceConditionalEnabled.svg`
- [ ] `/resharper/VsDebugger/BreakpointTraceDisabled.svg`
- [ ] `/resharper/VsDebugger/BreakpointTraceEnabled.svg`
- [ ] `/resharper/VsDebugger/CallStack.svg`
- [ ] `/resharper/VsDebugger/CallStackActiveFrame.svg`
- [ ] `/resharper/VsOptionPages/Keyboard.svg`; also: `/resharper/expui/VsOptionPages/Keyboard.svg`; sister: devices/keyboard
- [ ] `/resharper/VsOptionPages/ProductSuspended.svg`
- [ ] `/resharper/WinForms/Component.svg`
- [ ] `/resharper/WinForms/UserControl.svg`
- [ ] `/resharper/Xamarin/AssetsColors.svg`
- [ ] `/resharper/Xamarin/AssetsIcons.svg`
- [ ] `/resharper/Xamarin/AssetsImages.svg`
- [ ] `/resharper/Xamarin/StoryboardFile.svg`; also: `/resharper/expui/Xamarin/StoryboardFile.svg`
- [ ] `/resharper/Xamarin/XamarinAndroid.svg`; also: `/resharper/expui/Xamarin/XamarinAndroid.svg`
- [ ] `/resharper/Xamarin/XamarinApple.svg`; also: `/resharper/expui/Xamarin/XamarinApple.svg`
- [ ] `/resharper/Xamarin/XamarinArchiveAab.svg`; also: `/resharper/Xamarin/XamarinArchiveApk.svg`, `/resharper/expui/Xamarin/XamarinArchiveAab.svg`, `/resharper/expui/Xamarin/XamarinArchiveApk.svg`
- [ ] `/resharper/Xamarin/XamarinArchiveIos.svg`; also: `/resharper/expui/Xamarin/XamarinArchiveIos.svg`
- [ ] `/resharper/Xamarin/XibFile.svg`; also: `/resharper/expui/Xamarin/XibFile.svg`

## D96: Other platform icons (1 of 2)

- [ ] `/icons/abstractBean.svg`; also: `/icons/expui/abstractBean.svg`
- [ ] `/icons/backTrace.svg`; also: `/icons/arrowTopLeft.svg`, `/icons/expui/backTrace.svg`
- [ ] `/icons/conflict.svg`; also: `/icons/expui/conflict.svg`
- [ ] `/icons/dictionary.svg`; also: `/icons/newui/dictionary.svg`; sister: preferences/dictionary
- [ ] `/icons/factoryMethodBean.svg`; also: `/icons/expui/factoryMethodBean.svg`; same name: `/icons/gutter/factoryMethodBean.svg`
- [ ] `/icons/fileSet.svg`; also: `/icons/expui/fileSet.svg`
- [ ] `/icons/expui/google.svg`
- [ ] `/icons/gutter/parentBeanGutter.svg` (12×12)
- [ ] `/icons/gutter/publisher.svg` (12×12)
- [ ] `/icons/gutter/showAutowiredDependencies.svg` (12×12)
- [ ] `/icons/gutter/showCacheable.svg` (12×12)
- [ ] `/icons/gutter/spring.svg` (12×12)
- [ ] `/icons/gutter/springBeanMethod.svg` (12×12)
- [ ] `/icons/gutter/springScan.svg` (12×12)
- [ ] `/icons/ide/nextStep.svg` (12×12)
- [ ] `/icons/ide/nextStepInverted.svg` (12×12)
- [ ] `/icons/implicitBean.svg`; also: `/icons/expui/implicitBean.svg`
- [ ] `/icons/infrastructureBean.svg`; also: `/icons/expui/infrastructureBean.svg`; same name: `/icons/gutter/infrastructureBean.svg`
- [ ] `/icons/integration.svg`; also: `/icons/expui/integration.svg`
- [ ] `/icons/keyboard.svg`; sister: devices/keyboard
- [ ] `/icons/listener.svg`; also: `/icons/expui/listener.svg`; same name: `/icons/gutter/listener.svg`
- [ ] `/icons/memoryView/active.svg`
- [ ] `/icons/mergeCallees.svg`; also: `/icons/arrowDownRight.svg`, `/icons/expui/mergeCallees.svg`
- [ ] `/icons/parallelStacks/parallelStacks.svg`
- [ ] `/icons/prototypeBean.svg`; also: `/icons/expui/prototypeBean.svg`

## D97: Other platform icons (2 of 2)

- [ ] `/icons/recent.svg`
- [ ] `/icons/expui/recordSpringEvent.svg`
- [ ] `/icons/expui/replaySpringEvent.svg`
- [ ] `/icons/RequestMapping.svg`; also: `/icons/expui/requestMapping.svg`; same name: `/icons/gutter/requestMapping.svg`
- [ ] `/icons/resumeScaled.svg`
- [ ] `/icons/serversToolWindow.svg` (13×13)
- [ ] `/icons/showAutowiredCandidates.svg`; also: `/icons/expui/showAutowiredCandidates.svg`; same name: `/icons/gutter/showAutowiredCandidates.svg`
- [ ] `/icons/springBean.svg`; also: `/icons/expui/springBean.svg`; same name: `/icons/gutter/springBean.svg`
- [ ] `/icons/springBeanFactory.svg`; also: `/icons/expui/springBeanFactory.svg`
- [ ] `/icons/springConfig.svg`; also: `/icons/expui/springConfig.svg`; same name: `/icons/gutter/springConfig.svg`
- [ ] `/icons/SpringData.svg`; also: `/icons/expui/springData.svg`
- [ ] `/icons/springDiagrams.svg`; also: `/icons/expui/springDiagrams.svg`; same name: `/icons/gutter/springDiagrams.svg`
- [ ] `/icons/springJavaBean.svg`; also: `/icons/expui/springJavaBean.svg`; same name: `/icons/gutter/springJavaBean.svg`
- [ ] `/icons/springJavaConfig.svg`; also: `/icons/expui/springJavaConfig.svg`
- [ ] `/icons/SpringProfile.svg`; also: `/icons/expui/springProfile.svg`
- [ ] `/icons/springProperty.svg`; also: `/icons/expui/springProperty.svg`; same name: `/icons/gutter/springProperty.svg`
- [ ] `/icons/springSessionFactory.svg`; also: `/icons/expui/springSessionFactory.svg`
- [ ] `/icons/springToolWindow.svg` (13×13); also: `/icons/expui/springToolWindow.svg`, `/icons/expui/springToolWindow@20x20.svg`
- [ ] `/icons/SpringWeb.svg`; also: `/icons/expui/springWeb.svg`
- [ ] `/icons/expui/toolwindows/toolWindowClassLayout.svg`; also: `/icons/expui/toolwindows/toolWindowClassLayout@20x20.svg`
- [ ] `/icons/transactionManager.svg`; also: `/icons/expui/transactionManager.svg`
- [ ] `/linux/linux.svg`
- [ ] `/resources/icons/hibConsoleToolWindow.svg` (13×13)
- [ ] `/resources/icons/Thymeleaf.svg`
- [ ] `/resources/testNG.svg`

## A01: Known twins (1 of 1)

- [x] `actions/code/branch` <- `/icons/new/vcs.svg`, `/expui/toolwindows/vcs.svg`, `/expui/toolwindows/vcs@20x20.svg` **[choose]** or: actions/code/git
- [x] `actions/code/project` <- `/runConfigurations/applet.svg`, `/expui/runConfigurations/application.svg` **[choose]** or: apps/application
- [x] `actions/code/threads` <- `/debugger/threadGroup.svg`, `/debugger/threadSuspended.svg`
- [x] `actions/edit/edit` <- `/expui/general/edit.svg` **[choose]** or: actions/file/edit-scheme, actions/file/document-edit
- [x] `actions/file/store-document` <- `/icons/Stash.svg`, `/icons/Shelve.svg`, `/ide/incomingChangesOn.svg`
- [x] `actions/folder/folder-open` <- `/expui/general/open.svg`, `/expui/toolwindows/project.svg`, `/expui/toolwindows/project@20x20.svg` **[choose]** or: actions/code/project
- [x] `actions/localization/character-set` <- `/toolbar/locale.svg` **[choose]** or: preferences/localization
- [x] `actions/navigation/collapse` <- `/general/arrowUp.svg`, `/general/chevron-up.svg`, `/ide/notification/collapse.svg`, `/actions/findAndShowPrevMatches.svg`, `/ide/notification/collapseHover.svg`, `/actions/findAndShowPrevMatchesSmall.svg`
- [x] `actions/navigation/expand` <- `/general/arrowDown.svg`, `/general/chevron-down.svg`, `/ide/notification/expand.svg`, `/general/linkDropTriangle.svg`, `/ide/notification/expandHover.svg`, `/actions/findAndShowNextMatches.svg`, `/actions/findAndShowNextMatchesSmall.svg`
- [x] `actions/navigation/external-link` <- `/expui/ide/externalLink.svg`, `/ide/external_link_arrow.svg`, `/icons/expui/externalLink.svg`, `/icons/external_link_arrow.svg`
- [x] `actions/player/pause` <- `/process/progressPause.svg`, `/process/progressPauseSmall.svg`
- [x] `actions/run/run` <- `/expui/gutter/run.svg`
- [x] `actions/symbols/add` <- `/expui/general/add.svg`, `/expui/general/add@20x20.svg` **[choose]** or: actions/edit/caret-add
- [x] `actions/symbols/cancel` <- `/expui/general/close.svg`, `/ide/notification/close.svg`, `/codeWithMe/cwmTerminate.svg`, `/ide/notification/closeHover.svg`
- [x] `actions/symbols/commit` <- `/icons/commit.svg`, `/vcs/commitNode.svg`, `/expui/vcs/commit.svg`, `/icons/expui/commit.svg`, `/icons/statusEnabled.svg`, `/expui/run/testPassed.svg`, `/expui/toolwindows/commit.svg`, `/icons/expui/statusEnabled.svg`, `/runConfigurations/toolbarPassed.svg`, `/expui/general/inspections/inspectionsOK.svg`, `/expui/toolwindows/commit@20x20.svg` **[choose]** or: emblems/checkmark
- [x] `actions/symbols/create` <- `/rider/nuget/nugetInstall.svg`, `/resharper/expui/Common/Create.svg`, `/rider/expui/nuget/nugetInstall.svg`, `/resharper/UnitTesting/AppendSession.svg`, `/resharper/LiveTemplates/AddLiveTemplate.svg`, `/resharper/expui/UnitTesting/AppendSession.svg`, `/resharper/expui/LiveTemplates/AddLiveTemplate.svg`
- [ ] `actions/symbols/eye` <- `/actions/groupBy.svg`, `/icons/newui/show.svg`, `/expui/general/show.svg`
- [x] `actions/symbols/note` <- `/expui/status/infoOutline.svg` **[choose]** or: actions/symbols/information
- [x] `actions/symbols/warning` <- `/unityIcons/ide/warning.svg`, `/expui/unityIcons/ide/warning.svg`, `/resharper/expui/Common/Warning.svg`, `/resharper/ProjectModel/MissingFile.svg`, `/resharper/expui/ProjectModel/MissingFile.svg`, `/unityIcons/Explorer/UnityPackageUnresolved.svg`, `/expui/unityIcons/Explorer/UnityPackageUnresolved.svg`
- [x] `actions/tag/tag` <- `/expui/general/listFiles.svg` **[choose]** or: mime/list-file
- [x] `actions/test/unit-test` <- `/resharper/UnitTesting/TestFixture.svg`, `/resharper/expui/UnitTesting/StatusAll.svg`, `/resharper/expui/UnitTesting/TestFixture.svg`
- [x] `actions/tools/configure` <- `/expui/general/moreVertical.svg` **[choose]** or: actions/menu/menu-more
- [x] `actions/virtual-machine/virtual-machines` <- `/icons/Docker.svg`, `/expui/fileTypes/docker.svg`, `/icons/DockerComposeService.svg`, `/icons/expui/dockerComposeServiceUp.svg` **[choose]** or: mime/virtual-machine-file
- [x] `actions/window/view-list-tree` <- `/expui/general/showAsTree.svg`
- [x] `actions/window/window-maximize` <- `/actions/MoveTo2.svg`
- [x] `actions/zoom/zoom-original` <- `/general/actualZoom.svg`
- [x] `apps/calculator` <- `/debugger/db_evaluateNode.svg`, `/debugger/evaluateExpression.svg`
- [x] `apps/console` <- `/actions/runAnything.svg`, `/icons/expui/consoleRun.svg`, `/expui/general/runAnything.svg` **[choose]** or: actions/run/run
- [x] `apps/console` <- `/nodes/ssh.svg`, `/expui/nodes/ssh.svg`, `/icons/CMakeTarget_Executable.svg`, `/org/jetbrains/kotlin/idea/icons/wizard/console.svg`, `/org/jetbrains/kotlin/idea/icons/expui/wizard/console.svg` **[choose]** or: mime/script-file, apps/application
- [x] `mime/archive` <- `/expui/fileTypes/archive.svg`
- [x] `mime/config-file` <- `/icons/gear.svg`, `/icons/task.svg`, `/icons/newui/task.svg`, `/icons/otherActions.svg`, `/icons/configuration.svg`, `/expui/general/settings.svg`, `/icons/newui/otherActions.svg`, `/icons/newui/configuration.svg`, `/expui/fileTypes/properties.svg`, `/expui/general/settings@20x20.svg` **[choose]** or: actions/tools/configure
- [x] `mime/core-dump` <- `/icons/register.svg`, `/icons/binaryData.svg`, `/fileTypes/binaryData.svg`, `/icons/expui/register.svg`, `/debugger/db_primitive.svg`, `/icons/expui/binaryData.svg`, `/expui/fileTypes/javaClass.svg`, `/expui/fileTypes/binaryData.svg` **[choose]** or: actions/code/class
- [x] `mime/document` <- `/expui/toolwindows/documentation@20x20.svg`
- [x] `mime/library` <- `/objectBrowser/showLibraryContents.svg`, `/expui/objectBrowser/showLibraryContents.svg`
- [x] `mime/resource-file` <- `/resharper/expui/PsiResx/ResxFile.svg`
- [x] `mime/signature-file` <- `/resharper/expui/ProjectModel/Certificate.svg` **[choose]** or: mime/certificate
- [ ] `mime/text-file` <- `/icons/rule.svg`, `/actions/minimap.svg`, `/fileTypes/custom.svg`, `/expui/fileTypes/text.svg`, `/expui/actions/minimap.svg`
- [ ] `objects/chart/line-chart` <- `/expui/stub.svg`, `/resharper/DpaCore/ToolWindowIcon.svg`, `/resharper/expui/DpaCore/Monitoring.svg`, `/resharper/expui/DpaCore/ToolWindowIcon.svg`, `/expui/stub@20x20.svg`, `/resharper/DpaCore/ToolWindowIcon@20x20.svg`, `/resharper/expui/DpaCore/Monitoring@20x20.svg`, `/resharper/expui/DpaCore/ToolWindowIcon@20x20.svg`
- [x] `objects/database` <- `/icons/Volume.svg`, `/icons/expui/dbms.svg`, `/icons/newui/dbms.svg`, `/icons/newui/volume.svg`, `/icons/newui/dbmsAction.svg`, `/icons/persistentVolumes.svg`, `/icons/newui/persistentVolume.svg`, `/icons/newui/persistentVolumes.svg`, `/icons/welcome/welcomeDatabase.svg`, `/icons/expui/dbms@20x20.svg` **[choose]** or: devices/hard-disk
- [ ] `objects/plugin` <- `/expui/nodes/plugin.svg`, `/nodes/pluginRestart.svg`, `/nodes/pluginobsolete.svg`, `/nodes/pluginnotinstalled.svg`
- [x] `places/document-folder` <- `/icons/expui/objectGroup.svg` **[choose]** or: places/folder
- [x] `places/folder` <- `/rider/nodes/FolderSolution.svg`, `/rider/expui/nodes/FolderSolution.svg`, `/resharper/expui/ProjectModel/SolutionFolder.svg`

## A02: Same name, to be checked (1 of 5)

- [x] `actions/build/build` <- `/expui/run/widget/build.svg` **[check]**
- [ ] `actions/build/build` <- `/modifiers/build.svg` **[check]**
- [x] `actions/build/build` <- `/rider/expui/actions/compile.svg`, `/rider/expui/actions/compile@20x20.svg` **[check]**
- [x] `actions/clock/history` <- `/resharper/AIChat/History.svg`, `/resharper/expui/AIChat/History.svg` **[check]**
- [x] `actions/code/abstract-class` <- `/icons/groovy/abstractClass.svg`, `/icons/groovy/newui/abstractClass.svg` **[check]**
- [x] `actions/code/brackets` <- `/icons/namespace.svg`, `/icons/newui/namespace.svg` **[check]**
- [ ] `actions/code/branch` <- `/icons/branch.svg` **[check]**
- [x] `actions/code/class` <- `/hierarchy/class.svg`, `/general/inheritedMethod.svg`, `/expui/hierarchy/classHierarchy.svg` **[check]**
- [x] `actions/code/class` <- `/icons/groovy/class.svg`, `/icons/codeAssistantClass.svg`, `/icons/groovy/newui/class.svg`, `/icons/expui/codeAssistantClass.svg` **[check]**
- [x] `actions/code/constant` <- `/icons/constant.svg` **[check]**
- [x] `actions/code/constant` <- `/icons/nodes/constant.svg`, `/icons/expui/nodes/constant.svg` **[check]**
- [x] `actions/code/constant` <- `/nodes/constant.svg`, `/expui/nodes/constant.svg` **[check]**
- [x] `actions/code/constructor` <- `/icons/constructor.svg`, `/nodes/constructor.svg`, `/expui/nodes/constructor.svg`, `/icons/expui/constructor.svg` **[check]**
- [x] `actions/code/constructor` <- `/rider/Diagramming/constructor.svg`, `/rider/expui/Diagramming/constructor.svg` **[check]**
- [x] `actions/code/enum` <- `/icons/groovy/enum.svg`, `/icons/groovy/newui/enum.svg` **[check]**
- [x] `actions/code/enum` <- `/icons/nodes/enum.svg`, `/icons/expui/nodes/enum.svg`, `/icons/codeAssistantEnum.svg`, `/icons/expui/codeAssistantEnum.svg` **[check]**
- [x] `actions/code/event` <- `/icons/cdi/event.svg`, `/icons/cdi/newui/event.svg` **[check]**
- [x] `actions/code/event` <- `/icons/cdi/gutter/event.svg` **[check]**
- [ ] `actions/code/function` <- `/icons/fileTypes/closure.svg` **[check]**
- [x] `actions/code/function` <- `/icons/function.svg`, `/icons/expui/function.svg` **[check]**
- [x] `actions/code/function` <- `/icons/groovy/method.svg`, `/icons/codeAssistantMember.svg`, `/icons/groovy/newui/method.svg`, `/icons/expui/codeAssistantMember.svg` **[check]**
- [x] `actions/code/function` <- `/icons/nodes/function.svg`, `/icons/expui/nodes/function.svg` **[check]**
- [x] `actions/code/function` <- `/icons/nodes/method.svg`, `/icons/expui/nodes/method.svg` **[check]**
- [x] `actions/code/function` <- `/resharper/CallHierarchy/Closure.svg` **[check]**
- [x] `actions/code/function` <- `/resharper/DotTraceLegacy/Method.svg` **[check]**
- [x] `actions/code/function` <- `/resharper/PsiBuildScripts/Function.svg` **[check]**
- [ ] `actions/code/git` <- `/modifiers/git.svg` **[check]**
- [x] `actions/code/interface` <- `/icons/groovy/interface.svg`, `/icons/groovy/newui/interface.svg` **[check]**
- [x] `actions/code/interface` <- `/resharper/PsiSymbols/Interface.svg`, `/resharper/expui/PsiSymbols/Interface.svg`, `/resharper/DotCover/CoverageTreeNodeInterface.svg`, `/resharper/expui/DotCover/CoverageTreeNodeInterface.svg` **[check]**
- [x] `actions/code/keyword` <- `/actions/highlighting.svg`, `/expui/actions/highlighting.svg` **[check]**
- [ ] `actions/code/module` <- `/expui/nodes/module8x8.svg` **[check]**
- [x] `actions/code/module` <- `/icons/nodes/module.svg`, `/icons/expui/nodes/module.svg` **[check]**
- [ ] `actions/code/module` <- `/modifiers/module.svg` **[check]**
- [ ] `actions/code/module` <- `/nodes/Module.svg`, `/expui/nodes/module.svg`, `/actions/moduleDirectory.svg` **[check]**
- [x] `actions/code/package` <- `/icons/com/jetbrains/python/packaging/package.svg` **[check]**
- [x] `actions/code/package` <- `/icons/pythonPackages.svg`, `/icons/com/jetbrains/pythonCore/python/pythonPackages.svg`, `/icons/com/jetbrains/pythonCore/python/expui/pythonPackages.svg`, `/icons/com/jetbrains/pythonCore/python/expui/pythonPackages@20x20.svg` **[check]**
- [ ] `actions/code/package` <- `/modifiers/package.svg` **[check]**
- [ ] `actions/code/package` <- `/nodes/models.svg`, `/icons/package.svg`, `/icons/STM32CubeMX.svg`, `/expui/nodes/models.svg`, `/icons/expui/package.svg`, `/icons/expui/STM32CubeMX.svg` **[check]**
- [ ] `actions/code/package` <- `/rider/android/sdk_manager.svg` **[check]**
- [x] `actions/code/solution` <- `/resharper/DotTraceCore/Solution.svg` **[check]**
- [x] `actions/code/struct` <- `/icons/nodes/struct.svg`, `/icons/expui/nodes/struct.svg`, `/icons/codeAssistantStruct.svg`, `/icons/expui/codeAssistantStruct.svg` **[check]**
- [x] `actions/code/threads` <- `/resharper/DotTraceCore/Threads.svg` **[check]**
- [x] `actions/code/threads` <- `/resharper/DotTraceLegacy/Threads.svg` **[check]**
- [x] `actions/code/variable` <- `/icons/argument.svg`, `/icons/expui/argument.svg` **[check]**
- [x] `actions/code/variable` <- `/icons/groovy/field.svg`, `/icons/groovy/newui/field.svg` **[check]**
- [x] `actions/code/variable` <- `/icons/groovy/variable.svg`, `/icons/groovy/newui/variable.svg`, `/org/jetbrains/kotlin/idea/icons/value.svg`, `/org/jetbrains/kotlin/idea/icons/expui/value.svg` **[check]** or: actions/code/constant
- [x] `actions/code/variable` <- `/icons/nodes/field.svg`, `/icons/expui/nodes/field.svg`, `/icons/codeAssistantField.svg`, `/icons/expui/codeAssistantField.svg` **[check]**
- [x] `actions/code/variable` <- `/icons/variables.svg`, `/icons/expui/variables.svg` **[check]**

## A03: Same name, to be checked (2 of 5)

- [x] `actions/code/variable` <- `/nodes/field.svg`, `/expui/nodes/field.svg` **[check]**
- [x] `actions/code/variable` <- `/nodes/variable.svg`, `/expui/nodes/variable.svg` **[check]**
- [ ] `actions/code/variable` <- `/resharper/ExternalSources/FieldValue.svg` **[check]**
- [ ] `actions/code/watch` <- `/modifiers/watch.svg` **[check]**
- [x] `actions/draw/color-picker` <- `/icons/colorPicker.svg` **[check]**
- [x] `actions/edit/copy` <- `/icons/newui/copy.svg` **[check]**
- [x] `actions/edit/copy` <- `/resharper/DotProfiler/Copy.svg` **[check]**
- [x] `actions/edit/delete` <- `/actions/uninstall.svg`, `/expui/actions/uninstall.svg` **[check]**
- [x] `actions/edit/delete` <- `/icons/delete.svg` **[check]**
- [ ] `actions/edit/delete` <- `/icons/spring_data/delete.svg`, `/icons/newui/spring_data/delete.svg` **[check]**
- [x] `actions/edit/delete` <- `/icons/tools/delete.svg` **[check]**
- [x] `actions/edit/delete` <- `/resharper/Common/Delete.svg`, `/resharper/expui/Common/Delete.svg` **[check]**
- [x] `actions/edit/delete` <- `/resharper/DotProfiler/Delete.svg` **[check]**
- [x] `actions/edit/delete` <- `/unityIcons/actions/gc.svg`, `/expui/unityIcons/actions/gc.svg`, `/expui/unityIcons/actions/gc@20x20.svg` **[check]**
- [x] `actions/edit/edit` <- `/icons/tools/edit.svg` **[check]**
- [x] `actions/edit/edit` <- `/images/intellij/python/pytools/frontend/expui/edit.svg` **[check]**
- [ ] `actions/edit/edit` <- `/modifiers/edit.svg` **[check]**
- [x] `actions/edit/edit` <- `/resharper/DotProfiler/Edit.svg` **[check]**
- [x] `actions/edit/filter` <- `/icons/filterHistory.svg`, `/icons/expui/filterHistory.svg` **[check]**
- [x] `actions/edit/filter` <- `/resharper/Common/Filter.svg`, `/resharper/expui/Common/Filter.svg` **[check]**
- [x] `actions/edit/filter` <- `/resharper/RiderDotMemorySvg/Filter.svg` **[check]**
- [x] `actions/edit/paste` <- `/resharper/Common/Paste16x16.svg`, `/resharper/expui/Common/Paste16x16.svg` **[check]**
- [x] `actions/edit/redo` <- `/resharper/Common/Redo.svg` **[check]**
- [x] `actions/edit/reset` <- `/icons/rollbackDB.svg`, `/icons/expui/rollback.svg` **[check]**
- [ ] `actions/edit/search` <- `/modifiers/search.svg` **[check]**
- [x] `actions/edit/search` <- `/rider/gdScript/search.svg`, `/rider/expui/gdScript/search.svg` **[check]**
- [x] `actions/edit/undo` <- `/resharper/Common/Undo.svg`, `/resharper/expui/Common/Undo.svg` **[check]**
- [x] `actions/favourites/favourites` <- `/icons/star.svg` **[check]**
- [x] `actions/favourites/favourites` <- `/ide/rating.svg` **[check]**
- [ ] `actions/favourites/favourites` <- `/modifiers/star.svg` **[check]**
- [x] `actions/favourites/favourites` <- `/resharper/DotProfiler/Favorite.svg` **[check]**
- [x] `actions/favourites/favourites` <- `/resharper/FeaturesInspections/Bookmarks.svg` **[check]**
- [x] `actions/file/add-file` <- `/resharper/FeaturesEnvironment/AddFile.svg`, `/resharper/expui/FeaturesEnvironment/AddFile.svg` **[check]**
- [x] `actions/file/diff` <- `/resharper/LocalHistory/Diff.svg`, `/resharper/expui/LocalHistory/Diff.svg` **[check]**
- [x] `actions/file/document-edit` <- `/resharper/Common/DocumentEdit.svg` **[check]**
- [x] `actions/file/document-edit` <- `/scope/changedFiles.svg`, `/expui/fileTypes/changedFile.svg` **[check]**
- [x] `actions/file/document-left` <- `/resharper/PsiFeaturesUnsorted/AutoScrollToSource.svg`, `/resharper/expui/PsiFeaturesUnsorted/AutoScrollToSource.svg` **[check]**
- [ ] `actions/file/document-preview` <- `/icons/preview.svg` **[check]** or: actions/view/preview
- [x] `actions/file/document-preview` <- `/rider/gdScript/preview.svg`, `/rider/expui/gdScript/preview.svg` **[check]** or: actions/view/preview
- [x] `actions/file/export` <- `/resharper/Common/Export.svg`, `/resharper/expui/Common/Export.svg` **[check]**
- [x] `actions/file/export` <- `/resharper/DotProfiler/Export.svg` **[check]**
- [x] `actions/folder/folder-move` <- `/icons/tools/move.svg` **[check]**
- [ ] `actions/folder/folder-share` <- `/modifiers/share.svg` **[check]**
- [x] `actions/folder/import` <- `/resharper/DotProfiler/Import.svg` **[check]**
- [x] `actions/folder/import` <- `/resharper/Options/ImportLayer4.svg`, `/resharper/StructuralSearch/Import.svg`, `/resharper/LiveTemplates/ImportLiveTemplate.svg` **[check]**
- [x] `actions/folder/new-folder` <- `/resharper/LiveTemplates/NewFolderLiveTemplate.svg`, `/resharper/PsiFeaturesVisualStudioBackend/NewFolder.svg` **[check]**
- [ ] `actions/im/chat` <- `/modifiers/chat.svg` **[check]**
- [x] `actions/im/chat` <- `/resharper/Common/Chat.svg` **[check]**
- [ ] `actions/layout/checkbox` <- `/resharper/PsiServices/Switch.svg` **[check]**

## A04: Same name, to be checked (3 of 5)

- [ ] `actions/menu/dropdown` <- `/general/dropdown.svg`, `/expui/general/dropdown.svg` **[check]**
- [x] `actions/menu/dropdown` <- `/resharper/Common/DropDown.svg` **[check]**
- [ ] `actions/menu/dropdown` <- `/resharper/DotProfiler/Spinner.svg` **[check]**
- [x] `actions/menu/menu-more` <- `/expui/general/windowsMenu@20x20.svg` **[check]**
- [x] `actions/menu/menu-more` <- `/resharper/Common/More.svg`, `/resharper/expui/Common/More.svg` **[check]**
- [x] `actions/navigation/collapse` <- `/resharper/PsiServices/Collapse.svg` **[check]**
- [x] `actions/navigation/expand` <- `/icons/pinChatTab.svg`, `/icons/expui/expand.svg` **[check]**
- [x] `actions/navigation/expand` <- `/resharper/Common/Expand.svg` **[check]**
- [x] `actions/navigation/external-link` <- `/resharper/DotProfiler/ExternalLink.svg` **[check]**
- [x] `actions/navigation/move-back` <- `/resharper/Common/Left.svg`, `/resharper/expui/Common/Left.svg`, `/resharper/DotTraceCore/DotTraceBack.svg`, `/resharper/expui/DotTraceCore/DotTraceBack.svg` **[check]**
- [ ] `actions/navigation/move-down` <- `/modifiers/down.svg` **[check]**
- [ ] `actions/navigation/move-forward` <- `/ide/link.svg`, `/general/arrowRight.svg`, `/actions/arrowExpand.svg`, `/icons/ide/menuArrow.svg`, `/general/chevron-right.svg`, `/expui/general/chevronRight.svg`, `/icons/ide/menuArrowSelected.svg` **[check]**
- [ ] `actions/navigation/move-forward` <- `/modifiers/arrowright.svg` **[check]**
- [x] `actions/navigation/move-forward` <- `/resharper/Common/Forward.svg` **[check]**
- [x] `actions/navigation/move-forward` <- `/vcs/arrow_right.svg`, `/expui/vcs/arrowRight.svg` **[check]**
- [x] `actions/player/pause` <- `/unityIcons/actions/pause.svg`, `/expui/unityIcons/actions/pause.svg`, `/expui/unityIcons/actions/pause@20x20.svg` **[check]**
- [x] `actions/player/start` <- `/actions/resume.svg`, `/expui/run/resume.svg` **[check]**
- [ ] `actions/player/stop` <- `/modifiers/stop.svg`, `/icons/newui/modStop.svg`, `/expui/remoteServers/suspendScaled.svg` **[check]**
- [ ] `actions/player/stop` <- `/modifiers/suspend.svg` **[check]**
- [x] `actions/player/stop` <- `/resharper/AIChat/Stop.svg`, `/resharper/expui/AIChat/Stop.svg` **[check]**
- [x] `actions/player/stop` <- `/resharper/Common/Stop.svg` **[check]**
- [x] `actions/player/stop` <- `/rider/schemaComparison/stop.svg`, `/resharper/UnitTesting/StopTest.svg`, `/rider/expui/schemaComparison/stop.svg`, `/resharper/expui/UnitTesting/StopTest.svg` **[check]**
- [ ] `actions/refresh/refresh` <- `/modifiers/refresh.svg` **[check]**
- [x] `actions/refresh/refresh` <- `/plugins/refresh.svg` **[check]**
- [x] `actions/refresh/refresh` <- `/resharper/Common/Refresh.svg`, `/resharper/expui/Common/Refresh.svg` **[check]**
- [x] `actions/refresh/refresh` <- `/resharper/DotProfiler/Refresh.svg` **[check]**
- [x] `actions/run/run` <- `/expui/run/run.svg`, `/actions/execute.svg`, `/debugger/executeCurrentStatement.svg`, `/expui/debugger/executeCurrentStatement.svg` **[check]**
- [x] `actions/run/run` <- `/expui/toolwindows/run.svg`, `/toolwindows/toolWindowRun.svg`, `/expui/toolwindows/run@20x20.svg` **[check]**
- [x] `actions/run/run` <- `/icons/run.svg` **[check]**
- [ ] `actions/run/run` <- `/modifiers/run.svg`, `/expui/remoteServers/resumeScaled.svg` **[check]**
- [x] `actions/run/run` <- `/resharper/PsiBuildScripts/Run.svg`, `/resharper/SolBuilderDuo/SolBuilderDuoDebug.svg` **[check]**
- [ ] `actions/save/save-all` <- `/icons/spring_data/save.svg`, `/icons/newui/spring_data/save.svg` **[check]**
- [ ] `actions/save/save-all` <- `/modifiers/save.svg` **[check]**
- [ ] `actions/save/save-all` <- `/resharper/Common/Save.svg`, `/resharper/expui/Common/Save.svg` **[check]**
- [ ] `actions/save/save-all` <- `/resharper/DotProfiler/Save.svg` **[check]**
- [ ] `actions/security/lock` <- `/icons/com/jetbrains/python/psi/nodes/lock.svg` **[check]**
- [ ] `actions/security/lock` <- `/icons/locked.svg`, `/icons/expui/locked.svg` **[check]**
- [ ] `actions/security/lock` <- `/nodes/locked.svg`, `/modifiers/locked.svg`, `/expui/nodes/locked.svg` **[check]**
- [ ] `actions/security/unlock` <- `/resharper/CallHierarchy/ReadWrite.svg`, `/resharper/PsiSymbols/ModifiersReadWrite.svg`, `/resharper/expui/CallHierarchy/ReadWrite.svg`, `/resharper/expui/PsiSymbols/ModifiersReadWrite.svg` **[check]**
- [x] `actions/selection/select-none` <- `/resharper/RiderDotMemorySvg/Unselectall.svg`, `/resharper/RiderDotMemorySvg/UnselectallRiderLight.svg` **[check]**
- [x] `actions/step/step-out` <- `/resharper/Debugger/StepOut.svg` **[check]**
- [x] `actions/step/step-over` <- `/resharper/Debugger/TraceOver.svg` **[check]**
- [x] `actions/step/trace-into` <- `/resharper/Debugger/TraceInto.svg` **[check]**
- [x] `actions/symbols/add` <- `/icons/add.svg` **[check]**
- [x] `actions/symbols/add` <- `/resharper/AIChat/Add.svg`, `/resharper/AIChat/Attach.svg`, `/resharper/expui/AIChat/Add.svg`, `/resharper/expui/AIChat/Attach.svg` **[check]**
- [ ] `actions/symbols/add` <- `/resharper/CallHierarchy/Add.svg` **[check]**
- [x] `actions/symbols/add` <- `/resharper/DotProfiler/Add.svg` **[check]**
- [x] `actions/symbols/error` <- `/general/inspectionsErrorEmpty.svg`, `/expui/general/inspections/inspectionsErrorEmpty.svg` **[check]**

## A05: Same name, to be checked (4 of 5)

- [x] `actions/symbols/error` <- `/icons/failed.svg`, `/icons/newui/failed.svg`, `/icons/inspectionKts/error.svg` **[check]**
- [x] `actions/symbols/error` <- `/resharper/AIChat/Error.svg` **[check]**
- [x] `actions/symbols/error` <- `/resharper/Common/Error.svg`, `/resharper/expui/Common/Error.svg` **[check]**
- [x] `actions/symbols/error` <- `/resharper/MessageBox/ErrorDialog.svg` **[check]**
- [x] `actions/symbols/error` <- `/unityIcons/ide/error.svg`, `/expui/unityIcons/ide/error.svg` **[check]**
- [ ] `actions/symbols/eye` <- `/resharper/CallHierarchy/Read.svg`, `/resharper/PsiSymbols/ModifiersRead.svg`, `/resharper/expui/CallHierarchy/Read.svg`, `/resharper/expui/PsiSymbols/ModifiersRead.svg` **[check]**
- [x] `actions/symbols/help` <- `/icons/ContextHelp.svg` **[check]**
- [ ] `actions/symbols/information` <- `/expui/toolwindows/messages.svg`, `/toolwindows/toolWindowMessages.svg`, `/expui/toolwindows/messages@20x20.svg` **[check]**
- [x] `actions/symbols/information` <- `/icons/info.svg`, `/icons/severityNone.svg` **[check]**
- [x] `actions/symbols/information` <- `/resharper/AIChat/Information.svg` **[check]**
- [x] `actions/symbols/information` <- `/resharper/Common/Info.svg`, `/resharper/expui/Common/Info.svg` **[check]**
- [x] `actions/symbols/information` <- `/resharper/DesignSystem/Info.svg` **[check]**
- [x] `actions/symbols/information` <- `/resharper/DotProfiler/Info.svg` **[check]**
- [x] `actions/symbols/information` <- `/resharper/DotTraceCore/Info.svg` **[check]**
- [x] `actions/symbols/information` <- `/resharper/MessageBox/InformationDialog.svg` **[check]**
- [x] `actions/symbols/information` <- `/unityIcons/ide/info.svg`, `/expui/unityIcons/ide/info.svg` **[check]**
- [x] `actions/symbols/question` <- `/icons/newui/unknown.svg` **[check]** or: mime/unknown-file
- [x] `actions/symbols/question` <- `/resharper/DotCover/Unknown.svg` **[check]** or: mime/unknown-file
- [x] `actions/symbols/question` <- `/resharper/MessageBox/QuestionDialog.svg` **[check]**
- [x] `actions/symbols/remove` <- `/debugger/killProcess.svg`, `/expui/run/killProcess.svg` **[check]**
- [x] `actions/symbols/remove` <- `/diff/remove.svg` **[check]** or: actions/symbols/remove-inline, actions/edit/delete
- [x] `actions/symbols/remove` <- `/icons/remove.svg` **[check]** or: actions/symbols/remove-inline, actions/edit/delete
- [x] `actions/symbols/remove` <- `/resharper/DotProfiler/Remove.svg` **[check]** or: actions/symbols/remove-inline, actions/edit/delete
- [x] `actions/symbols/remove` <- `/welcome/recentProjects/remove.svg` **[check]** or: actions/symbols/remove-inline, actions/edit/delete
- [x] `actions/symbols/warning` <- `/resharper/DotProfiler/Warning.svg` **[check]**
- [x] `actions/symbols/warning` <- `/resharper/MessageBox/WarningDialog.svg` **[check]**
- [ ] `actions/system/activities` <- `/icons/categories/Activities.svg`, `/org/jetbrains/plugins/emojipicker/icons/categories/Activities.svg` **[check]**
- [x] `actions/system/shutdown` <- `/resharper/DpaCore/Power.svg`, `/resharper/expui/DpaCore/Power.svg` **[check]**
- [x] `actions/table/table` <- `/icons/editor_actions/table.svg`, `/icons/expui/editorActions/table.svg` **[check]**
- [ ] `actions/table/table` <- `/modifiers/table.svg` **[check]**
- [x] `actions/tag/tag` <- `/nodes/tag.svg`, `/expui/nodes/tag.svg` **[check]**
- [x] `actions/test/unit-test` <- `/resharper/DotProfilerAppKind/UnitTest.svg` **[check]**
- [ ] `actions/tools/configure` <- `/icons/categories/Flags.svg`, `/org/jetbrains/plugins/emojipicker/icons/categories/Flags.svg` **[check]**
- [x] `actions/tools/configure` <- `/icons/settings.svg` **[check]**
- [x] `actions/tools/configure` <- `/images/intellij/python/pytools/frontend/expui/settings.svg` **[check]**
- [ ] `actions/tools/configure` <- `/modifiers/gear.svg` **[check]**
- [x] `actions/tools/configure` <- `/resharper/AlteringFeatu/Gear.svg`, `/resharper/PsiBuildScripts/Settings.svg` **[check]**
- [x] `actions/tools/configure` <- `/resharper/Common/Settings.svg` **[check]**
- [ ] `actions/tools/configure` <- `/resharper/ToolWindowButtons/Options.svg` **[check]**
- [x] `actions/tools/pin` <- `/resharper/Common/Pin.svg`, `/resharper/expui/Common/Pin.svg` **[check]**
- [x] `actions/user/users` <- `/codeWithMe/users.svg`, `/icons/expui/userGroup.svg`, `/expui/codeWithMe/cwmUsers.svg`, `/expui/codeWithMe/cwmUsers@20x20.svg` **[check]**
- [x] `actions/window/view-right` <- `/resharper/RiderDotMemorySvg/PreviewDetails.svg` **[check]**
- [x] `actions/window/window-minimize` <- `/resharper/Common/Hide.svg` **[check]**
- [x] `actions/zoom/zoom-in` <- `/resharper/Diagramming/ZoomIn.svg` **[check]**
- [x] `actions/zoom/zoom-out` <- `/resharper/Diagramming/ZoomOut.svg` **[check]**
- [x] `apps/application` <- `/rider/runConfigurations/application.svg`, `/rider/expui/runConfigurations/application.svg` **[check]**
- [x] `apps/console` <- `/icons/terminal.svg` **[check]**
- [ ] `apps/console` <- `/modifiers/console.svg` **[check]**
- [x] `apps/console` <- `/rider/welcome/terminal.svg`, `/rider/expui/welcome/terminal.svg` **[check]**

## A06: Same name, to be checked (5 of 5)

- [x] `apps/learn` <- `/expui/general/learn.svg` **[check]**
- [x] `apps/services` <- `/icons/services.svg`, `/icons/newui/services.svg` **[check]**
- [x] `devices/cellphone` <- `/resharper/Xamarin/XamarinApplePhone.svg`, `/resharper/expui/Xamarin/XamarinApplePhone.svg` **[check]**
- [x] `devices/dram` <- `/resharper/DotProfiler/ProfileMemory.svg`, `/resharper/expui/DotProfiler/ProfileMemory.svg` **[check]**
- [x] `devices/hard-disk` <- `/icons/toolwindowFileSystem.svg` **[check]**
- [x] `devices/hard-disk` <- `/rider/toolwindows/toolwindowFileSystem.svg` **[check]**
- [x] `emblems/checkmark` <- `/resharper/AIChat/Success.svg` **[check]**
- [x] `emblems/checkmark` <- `/resharper/Common/Success.svg` **[check]**
- [x] `emblems/checkmark` <- `/resharper/DotTraceCore/Checked.svg`, `/resharper/expui/DotTraceCore/Checked.svg` **[check]**
- [ ] `emblems/error-mark` <- `/nodes/errorMark.svg` **[check]**
- [ ] `emblems/warning-mark` <- `/nodes/warningMark.svg` **[check]**
- [ ] `mime/config-file` <- `/fileTypes/manifest.svg`, `/expui/fileTypes/manifest.svg` **[check]**
- [ ] `mime/config-file` <- `/icons/config.svg`, `/icons/expui/config.svg` **[check]**
- [x] `mime/config-file` <- `/icons/configFile.svg` **[check]**
- [ ] `mime/config-file` <- `/modifiers/config.svg` **[check]**
- [x] `mime/core-dump` <- `/rider/toolwindows/toolWindowILViewer.svg`, `/rider/expui/toolwindows/toolWindowILViewer.svg`, `/rider/expui/toolwindows/toolWindowILViewer@20x20.svg` **[check]**
- [x] `mime/html` <- `/resharper/Ide/Html.svg`, `/resharper/Ide/ExportHtml.svg`, `/resharper/expui/Ide/Html.svg`, `/resharper/expui/Ide/ExportHtml.svg`, `/resharper/LiveTemplatesHtml/ScopeHtml.svg`, `/resharper/LiveTemplatesHtml/ScopeHtmlLike.svg`, `/resharper/expui/LiveTemplatesHtml/ScopeHtml.svg`, `/resharper/expui/LiveTemplatesHtml/ScopeHtmlLike.svg` **[check]**
- [x] `mime/html` <- `/resharper/PsiHtml/Html.svg` **[check]**
- [x] `mime/image-file` <- `/icons/image.svg` **[check]**
- [x] `mime/json` <- `/resharper/PsiJavaScript/Json.svg`, `/resharper/expui/PsiJavaScript/Json.svg` **[check]**
- [ ] `mime/library` <- `/modifiers/library.svg` **[check]**
- [x] `mime/library` <- `/resharper/Options/Library.svg`, `/resharper/expui/Options/Library.svg`, `/resharper/GrammarAndSpelling/Spelling.svg`, `/resharper/expui/GrammarAndSpelling/Spelling.svg` **[check]**
- [ ] `mime/schema` <- `/modifiers/schema.svg` **[check]**
- [ ] `mime/text-file` <- `/icons/text.svg` **[check]**
- [x] `network/globe` <- `/gutter/web.svg`, `/expui/gutter/web.svg` **[check]**
- [x] `network/globe` <- `/icons/embeds/web.svg` **[check]**
- [ ] `network/globe` <- `/modifiers/web.svg`, `/icons/WebOverlay.svg`, `/icons/expui/webOverlay.svg` **[check]**
- [x] `objects/clock` <- `/icons/clock.svg`, `/icons/expui/toolWindowTimer.svg`, `/icons/newui/toolWindowTimer.svg`, `/icons/expui/toolWindowTimer@20x20.svg` **[check]**
- [ ] `objects/clock` <- `/modifiers/clock.svg` **[check]**
- [x] `objects/database` <- `/icons/sql.svg`, `/icons/expui/sql.svg`, `/icons/newui/sql.svg`, `/expui/fileTypes/sql.svg` **[check]**
- [ ] `objects/key` <- `/modifiers/key.svg` **[check]**
- [x] `objects/plugin` <- `/icons/plugin.svg` **[check]**
- [x] `objects/plugin` <- `/rider/welcome/plugin.svg`, `/rider/expui/welcome/plugin.svg` **[check]**
- [x] `objects/script` <- `/rider/schemaComparison/script.svg`, `/rider/expui/schemaComparison/script.svg` **[check]**
- [x] `objects/stopwatch` <- `/actions/stopWatch.svg`, `/expui/actions/stopWatch.svg` **[check]**
- [x] `objects/stopwatch` <- `/debugger/overhead.svg`, `/expui/debugger/overhead.svg`, `/expui/toolwindows/profiler.svg`, `/toolwindows/toolWindowProfiler.svg`, `/expui/toolwindows/profiler@20x20.svg` **[check]**
- [ ] `objects/tools` <- `/nodes/toolbox.svg` **[check]**
- [x] `objects/tools` <- `/resharper/Ide/Tools.svg` **[check]**
- [x] `objects/update` <- `/icons/ideUpdate.svg` **[check]**
- [ ] `objects/update` <- `/icons/spring_data/update.svg`, `/icons/newui/spring_data/update.svg` **[check]**
- [x] `objects/update` <- `/rider/schemaComparison/update.svg`, `/rider/expui/schemaComparison/update.svg` **[check]**
- [x] `objects/update` <- `/vcs/clone.svg`, `/actions/checkOut.svg`, `/expui/vcs/update.svg`, `/expui/vcs/update@20x20.svg` **[check]**
- [x] `objects/wand` <- `/rider/gdScript/aiAssistant.svg`, `/rider/expui/gdScript/aiAssistant.svg` **[check]** or: actions/im/chat
- [x] `places/folder` <- `/icons/folder.svg`, `/icons/expui/folder.svg` **[check]**
- [x] `places/folder` <- `/icons/folders/folder.svg` **[check]**
- [x] `places/folder` <- `/resharper/DotProfiler/Folder.svg` **[check]**
- [x] `places/home` <- `/expui/general/home.svg` **[check]**
- [ ] `places/home` <- `/javaee/home.svg`, `/expui/javaee/home.svg`, `/icons/javaee/home.svg`, `/icons/javaee/newui/home.svg` **[check]**
- [x] `preferences/preferences` <- `/resharper/Common/Properties.svg`, `/resharper/expui/Common/Properties.svg` **[check]** or: mime/config-file
