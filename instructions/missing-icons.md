# Icon work list

> Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

Work list for the clean slate. The icons inside the installed IDEs, their pictures
and their names, are the only basis; every icon is made in or brought from KDE-plasma-luna. Made by
`python3 instructions/icon-batches.py build` on 2026-12-27, which compares
those icons with `luna.theme.json`. It does not update itself. D01 to D98 are done. Android Studio was
added on 2026-12-29 with `build --append`: D99 to D115 and A10 to A12. What didn't fit in those went into D116.
The plugins installed in addition to the bundled ones were added the same day in the same way: D117 to D119, A13 and A14.
Then what had been left out until then, where a theme can replace it: D120 to D156 and A15 to A21.

IDEs compared: JetBrains Rider 2026.3.2, CLion 2026.3.2, Android Studio 2026.2.3, WebStorm 2026.2.0.1, IntelliJ IDEA 2025.2, GoLand 2024.3.5, plugins installed in them.

| Batches | Icons | Designs to make in the sister | IDE paths |
|---|---|---|---|
| **D01 to D98**, done: new picture for missing IDE icons | 3784 | 3784 | 6286 |
| **D99 to D116**, done: the same, for Android Studio | 585 | 585 | 693 |
| **A10 to A12**, done: only mappings for Android Studio | 0 | 0 | 182 |
| **D117 to D119**: new pictures for installed plugins | 98 | 98 | 122 |
| **A13 and A14**: only mappings for installed plugins, to be checked | 0 | 0 | 90 |
| **D120**: window buttons, check boxes and other controls. Try one in a running IDE first | 36 | 36 | 94 |
| **D121 to D130**: logos | 408 | 408 | 597 |
| **D131 and D132**: analysis rings, promotion and single icons | 71 | 71 | 78 |
| **D133 to D156**: GitHub Actions, internal tools and Godot node types | 1010 | 1010 | 1034 |
| **A15 to A21**: only mappings for all of these and for the 12 to 24 px variants, to be checked | 0 | 0 | 369 |

Already done: 1765 icons for 8537 IDE paths. The number of D designs is an upper limit: many
lines can share a picture with another line, with an existing icon or with one of the sister's.

## How to use it

- Ask for a batch by its ID, for example "do D03". Follow [batch-icons.md](batch-icons.md).
- **D** comes first what every IDE shows, then single languages and
  products. Skip those of IDEs you don't use. Do **A** batches at any time.
- A **D** line is one picture to make: the IDE path, its size if it isn't
  16×16, then more paths for the same picture.
  - **[overlay]**: a small mark in a corner of another icon. Draw only the mark, in the
    IDE's corner and about its size; the rest stays empty.
  - **also**: the IDE's own twins (New UI, `@20x20`, identical files).
  - **same name**: other icons with that name in the same topic. Check that
    they mean the same; leave them out if not.
  - **sister**: KDE-plasma-luna has an SVG with that name. Look at it first.
- An **A** line needs no drawing: `existing image` <- IDE paths to map to it.
  - **[choose]**: the twins are mapped to different images today.
  - **[check]**: only the name matches. Look at both pictures first.
  - Paths for which no existing icon fits go into `needs-drawing.json`, with the reason.
    The next `build` puts them into the D batches.

## Spare images

No IDE path uses these 7 images now. Look here first when a D line needs a picture:

- actions/alignment/align-horizontal-baseline
- actions/clock/recent
- actions/favourites/favourites-remove
- actions/layout/service-layout
- actions/map/coordinate
- actions/shop/cart
- actions/window/window-disabled

## Left out

| What | IDE paths |
|---|---|
| Pictures of web pages, which no theme can replace | 92 |
| Shadows, mouse pointers and Touch Bar | 20 |
| Narrow separators, 2 to 5 px wide | 3 |
| Parts of the chat bubbles in the AI Assistant plugin | 3 |
| Empty placeholder, a 4 px dot | 1 |
| Empty frame that ReSharper draws around its bulb | 1 |
| Blank icons of ReSharper, empty on purpose | 6 |
| Colours of dotTrace's charts, for their legends | 6 |
| Dot pattern that ReSharper repeats in the title of its tool windows | 2 |
| Colours of dotMemory's charts, for their legends | 40 |
| Legend samples of ReSharper's live charts | 3 |
| Checkerboard texture behind transparent pictures | 1 |
| Colour swatches that ReSharper tints itself | 2 |
| Pictures larger than 24 px (illustrations and large logos) | 402 |
| Blank icons | 42 |

Dark versions (`_dark.svg`) are not counted. 220 paths in the theme are in none of these
IDEs, for example those of Android Studio or older versions; they do no harm.

## Batches

| Batch | Contents | Icons | IDE paths |
|---|---|---|---|
| D01 (done) | Editor, actions and general controls (1 of 5) | 39 | 67 |
| D02 (done) | Editor, actions and general controls (2 of 5) | 39 | 71 |
| D03 (done) | Editor, actions and general controls (3 of 5) | 38 | 70 |
| D04 (done) | Editor, actions and general controls (4 of 5) | 39 | 61 |
| D05 (done) | Editor, actions and general controls (5 of 5) | 37 | 87 |
| D06 (done) | Tool windows, notifications and status (1 of 3) | 30 | 36 |
| D07 (done) | Tool windows, notifications and status (2 of 3) | 31 | 66 |
| D08 (done) | Tool windows, notifications and status (3 of 3) | 31 | 61 |
| D09 (done) | Gutter, hierarchy and code symbols (1 of 5) | 41 | 88 |
| D10 (done) | Gutter, hierarchy and code symbols (2 of 5) | 38 | 42 |
| D11 (done) | Gutter, hierarchy and code symbols (3 of 5) | 39 | 58 |
| D12 (done) | Gutter, hierarchy and code symbols (4 of 5) | 40 | 81 |
| D13 (done) | Gutter, hierarchy and code symbols (5 of 5) | 42 | 91 |
| D14 (done) | Run, debug, test and profile (1 of 3) | 37 | 68 |
| D15 (done) | Run, debug, test and profile (2 of 3) | 36 | 67 |
| D16 (done) | Run, debug, test and profile (3 of 3) | 35 | 76 |
| D17 (done) | Version control, diff and review (1 of 3) | 27 | 44 |
| D18 (done) | Version control, diff and review (2 of 3) | 30 | 32 |
| D19 (done) | Version control, diff and review (3 of 3) | 28 | 36 |
| D20 (done) | File types and languages (1 of 2) | 27 | 56 |
| D21 (done) | File types and languages (2 of 2) | 25 | 61 |
| D22 (done) | Code With Me | 35 | 62 |
| D23 (done) | Databases (1 of 4) | 41 | 79 |
| D24 (done) | Databases (2 of 4) | 43 | 69 |
| D25 (done) | Databases (3 of 4) | 42 | 79 |
| D26 (done) | Databases (4 of 4) | 41 | 80 |
| D27 (done) | Terminal, web, markup and built-in tools (1 of 5) | 34 | 51 |
| D28 (done) | Terminal, web, markup and built-in tools (2 of 5) | 39 | 64 |
| D29 (done) | Terminal, web, markup and built-in tools (3 of 5) | 38 | 50 |
| D30 (done) | Terminal, web, markup and built-in tools (4 of 5) | 36 | 55 |
| D31 (done) | Terminal, web, markup and built-in tools (5 of 5) | 34 | 47 |
| D32 (done) | AI Assistant and Air (1 of 5) | 34 | 37 |
| D33 (done) | AI Assistant and Air (2 of 5) | 34 | 41 |
| D34 (done) | AI Assistant and Air (3 of 5) | 38 | 49 |
| D35 (done) | AI Assistant and Air (4 of 5) | 41 | 50 |
| D36 (done) | AI Assistant and Air (5 of 5) | 39 | 48 |
| D37 (done) | Rider (1 of 6) | 35 | 85 |
| D38 (done) | Rider (2 of 6) | 40 | 69 |
| D39 (done) | Rider (3 of 6) | 42 | 69 |
| D40 (done) | Rider (4 of 6) | 38 | 77 |
| D41 (done) | Rider (5 of 6) | 37 | 75 |
| D42 (done) | Rider (6 of 6) | 35 | 76 |
| D43 (done) | ReSharper: symbols, projects and files (1 of 8) | 40 | 72 |
| D44 (done) | ReSharper: symbols, projects and files (2 of 8) | 44 | 62 |
| D45 (done) | ReSharper: symbols, projects and files (3 of 8) | 43 | 61 |
| D46 (done) | ReSharper: symbols, projects and files (4 of 8) | 44 | 88 |
| D47 (done) | ReSharper: symbols, projects and files (5 of 8) | 43 | 77 |
| D48 (done) | ReSharper: symbols, projects and files (6 of 8) | 43 | 62 |
| D49 (done) | ReSharper: symbols, projects and files (7 of 8) | 43 | 90 |
| D50 (done) | ReSharper: symbols, projects and files (8 of 8) | 43 | 80 |
| D51 (done) | ReSharper: common, inspections and services (1 of 11) | 41 | 63 |
| D52 (done) | ReSharper: common, inspections and services (2 of 11) | 40 | 61 |
| D53 (done) | ReSharper: common, inspections and services (3 of 11) | 42 | 54 |
| D54 (done) | ReSharper: common, inspections and services (4 of 11) | 42 | 54 |
| D55 (done) | ReSharper: common, inspections and services (5 of 11) | 43 | 54 |
| D56 (done) | ReSharper: common, inspections and services (6 of 11) | 36 | 66 |
| D57 (done) | ReSharper: common, inspections and services (7 of 11) | 43 | 69 |
| D58 (done) | ReSharper: common, inspections and services (8 of 11) | 41 | 111 |
| D59 (done) | ReSharper: common, inspections and services (9 of 11) | 12 | 61 |
| D60 (done) | ReSharper: common, inspections and services (10 of 11) | 41 | 54 |
| D61 (done) | ReSharper: common, inspections and services (11 of 11) | 43 | 90 |
| D62 (done) | Docker, Kubernetes and cloud (1 of 3) | 29 | 61 |
| D63 (done) | Docker, Kubernetes and cloud (2 of 3) | 31 | 41 |
| D64 (done) | Docker, Kubernetes and cloud (3 of 3) | 29 | 46 |
| D65 (done) | C, C++ and embedded (1 of 3) | 31 | 58 |
| D66 (done) | C, C++ and embedded (2 of 3) | 25 | 39 |
| D67 (done) | C, C++ and embedded (3 of 3) | 21 | 59 |
| D68 (done) | JavaScript, TypeScript and Node.js (1 of 3) | 22 | 31 |
| D69 (done) | JavaScript, TypeScript and Node.js (2 of 3) | 21 | 32 |
| D70 (done) | JavaScript, TypeScript and Node.js (3 of 3) | 22 | 25 |
| D71 (done) | Python and notebooks (1 of 2) | 29 | 42 |
| D72 (done) | Python and notebooks (2 of 2) | 31 | 51 |
| D73 (done) | Go, Rust, Kotlin, Groovy and other languages (1 of 2) | 40 | 75 |
| D74 (done) | Go, Rust, Kotlin, Groovy and other languages (2 of 2) | 43 | 77 |
| D75 (done) | Java and build tools (1 of 3) | 39 | 91 |
| D76 (done) | Java and build tools (2 of 3) | 36 | 78 |
| D77 (done) | Java and build tools (3 of 3) | 33 | 81 |
| D78 (done) | Spring | 20 | 32 |
| D79 (done) | JPA (1 of 2) | 25 | 50 |
| D80 (done) | JPA (2 of 2) | 26 | 57 |
| D81 (done) | Unity, Godot and game development | 35 | 67 |
| D82 (done) | dotMemory, dotTrace and dotCover (1 of 10) | 42 | 57 |
| D83 (done) | dotMemory, dotTrace and dotCover (2 of 10) | 40 | 57 |
| D84 (done) | dotMemory, dotTrace and dotCover (3 of 10) | 40 | 53 |
| D85 (done) | dotMemory, dotTrace and dotCover (4 of 10) | 32 | 33 |
| D86 (done) | dotMemory, dotTrace and dotCover (5 of 10) | 36 | 44 |
| D87 (done) | dotMemory, dotTrace and dotCover (6 of 10) | 42 | 47 |
| D88 (done) | dotMemory, dotTrace and dotCover (7 of 10) | 29 | 58 |
| D89 (done) | dotMemory, dotTrace and dotCover (8 of 10) | 37 | 38 |
| D90 (done) | dotMemory, dotTrace and dotCover (9 of 10) | 43 | 48 |
| D91 (done) | dotMemory, dotTrace and dotCover (10 of 10) | 43 | 49 |
| D92 (done) | ReSharper: options, Visual Studio and product UI (1 of 5) | 38 | 49 |
| D93 (done) | ReSharper: options, Visual Studio and product UI (2 of 5) | 33 | 48 |
| D94 (done) | ReSharper: options, Visual Studio and product UI (3 of 5) | 33 | 36 |
| D95 (done) | ReSharper: options, Visual Studio and product UI (4 of 5) | 36 | 38 |
| D96 (done) | ReSharper: options, Visual Studio and product UI (5 of 5) | 39 | 48 |
| D97 (done) | Other platform icons (1 of 2) | 23 | 40 |
| D98 (done) | Other platform icons (2 of 2) | 23 | 45 |
| D99 (done) | Android Studio: main window, common icons and wizards (1 of 3) | 33 | 59 |
| D100 (done) | Android Studio: main window, common icons and wizards (2 of 3) | 33 | 37 |
| D101 (done) | Android Studio: main window, common icons and wizards (3 of 3) | 34 | 49 |
| D102 (done) | Android Studio: layout, navigation and Compose editors (1 of 5) | 44 | 57 |
| D103 (done) | Android Studio: layout, navigation and Compose editors (2 of 5) | 44 | 47 |
| D104 (done) | Android Studio: layout, navigation and Compose editors (3 of 5) | 45 | 47 |
| D105 (done) | Android Studio: layout, navigation and Compose editors (4 of 5) | 44 | 44 |
| D106 (done) | Android Studio: layout, navigation and Compose editors (5 of 5) | 45 | 49 |
| D107 (done) | Android Studio: devices and emulator (1 of 3) | 31 | 61 |
| D108 (done) | Android Studio: devices and emulator (2 of 3) | 32 | 32 |
| D109 (done) | Android Studio: devices and emulator (3 of 3) | 32 | 32 |
| D110 (done) | Android Studio: profiler, inspectors, logs and tests (1 of 2) | 40 | 40 |
| D111 (done) | Android Studio: profiler, inspectors, logs and tests (2 of 2) | 41 | 42 |
| D112 (done) | Android Studio: Gemini (1 of 2) | 28 | 31 |
| D113 (done) | Android Studio: Gemini (2 of 2) | 28 | 30 |
| D114 (done) | Android Studio: other icons | 18 | 20 |
| D115 (done) | Go, Rust, Kotlin, Groovy and other languages | 4 | 4 |
| D116 (done) | Android Studio: from A10 to A12 | 9 | 12 |
| A10 (done) | Known twins (1 of 1) | 0 | 55 |
| A11 (done) | Same name, to be checked (1 of 2) | 0 | 65 |
| A12 (done) | Same name, to be checked (2 of 2) | 0 | 62 |


| D117 | Plugin JetBrains AI Assistant (1 of 2) | 38 | 42 |
| D118 | Plugin JetBrains AI Assistant (2 of 2) | 38 | 51 |
| D119 | Plugins Python, Plugin DevKit, Rider Android Support, and icons missed before | 22 | 29 |
| A13 | Known twins (1 of 1) | 0 | 62 |
| A14 | Same name, to be checked (1 of 1) | 0 | 28 |
| D120 | Window buttons, check boxes and other controls | 36 | 94 |
| D121 | Logos of IDEs and JetBrains products (1 of 2) | 38 | 53 |
| D122 | Logos of IDEs and JetBrains products (2 of 2) | 38 | 41 |
| D123 | Logos of tools, languages and services (1 of 8) | 41 | 59 |
| D124 | Logos of tools, languages and services (2 of 8) | 42 | 75 |
| D125 | Logos of tools, languages and services (3 of 8) | 41 | 76 |
| D126 | Logos of tools, languages and services (4 of 8) | 42 | 69 |
| D127 | Logos of tools, languages and services (5 of 8) | 41 | 53 |
| D128 | Logos of tools, languages and services (6 of 8) | 42 | 45 |
| D129 | Logos of tools, languages and services (7 of 8) | 41 | 64 |
| D130 | Logos of tools, languages and services (8 of 8) | 42 | 62 |
| D131 | ReSharper: moving rings of the analysis icon | 32 | 32 |
| D132 | Promotion, surveys, first steps and single icons | 39 | 46 |
| D133 | Icons of GitHub Actions (1 of 5) | 38 | 38 |
| D134 | Icons of GitHub Actions (2 of 5) | 39 | 39 |
| D135 | Icons of GitHub Actions (3 of 5) | 38 | 38 |
| D136 | Icons of GitHub Actions (4 of 5) | 39 | 39 |
| D137 | Icons of GitHub Actions (5 of 5) | 39 | 39 |
| D138 | Internal tools of the IDE developers | 14 | 14 |
| D139 | Godot engine node types (1 of 18) | 44 | 47 |
| D140 | Godot engine node types (2 of 18) | 45 | 45 |
| D141 | Godot engine node types (3 of 18) | 44 | 46 |
| D142 | Godot engine node types (4 of 18) | 45 | 48 |
| D143 | Godot engine node types (5 of 18) | 45 | 47 |
| D144 | Godot engine node types (6 of 18) | 44 | 45 |
| D145 | Godot engine node types (7 of 18) | 45 | 45 |
| D146 | Godot engine node types (8 of 18) | 44 | 46 |
| D147 | Godot engine node types (9 of 18) | 45 | 45 |
| D148 | Godot engine node types (10 of 18) | 45 | 46 |
| D149 | Godot engine node types (11 of 18) | 44 | 45 |
| D150 | Godot engine node types (12 of 18) | 45 | 46 |
| D151 | Godot engine node types (13 of 18) | 44 | 44 |
| D152 | Godot engine node types (14 of 18) | 45 | 45 |
| D153 | Godot engine node types (15 of 18) | 45 | 45 |
| D154 | Godot engine node types (16 of 18) | 44 | 44 |
| D155 | Godot engine node types (17 of 18) | 45 | 45 |
| D156 | Godot engine node types (18 of 18) | 45 | 53 |
| A15 | Known twins (1 of 2) | 0 | 47 |
| A16 | Known twins (2 of 2) | 0 | 43 |
| A17 | Same name, to be checked (1 of 5) | 0 | 55 |
| A18 | Same name, to be checked (2 of 5) | 0 | 56 |
| A19 | Same name, to be checked (3 of 5) | 0 | 55 |
| A20 | Same name, to be checked (4 of 5) | 0 | 59 |
| A21 | Same name, to be checked (5 of 5) | 0 | 54 |

## D01: Editor, actions and general controls (1 of 5)

- [x] `/expui/actions/addDirectory.svg`
- [x] `/expui/actions/addLink.svg`; also: `/toolbarDecorator/addLink.svg`
- [x] `/expui/actions/aiIntentionBulb.svg`
- [x] `/actions/arrowExpand.svg`
- [x] `/expui/actions/attach.svg`
- [x] `/actions/CheckMulticaret.svg`
- [x] `/actions/closeDarkGrey.svg`
- [x] `/actions/closeHovered.svg`; also: `/expui/general/closeSmallHovered.svg`
- [x] `/actions/collapseall.svg`; also: `/expui/general/collapseAll.svg`
- [x] `/actions/colors.svg`
- [x] `/actions/dependencyAnalyzer.svg`; also: `/expui/build/dependencyAnalyzer.svg`
- [x] `/actions/diagramDiff.svg`; also: `/expui/actions/diagramDiff.svg`
- [x] `/actions/diffWithClipboard.svg` (16×17); also: `/expui/actions/diffWithClipboard.svg`
- [x] `/actions/dynamicUsages.svg`
- [x] `/actions/enableNewUi.svg`
- [x] `/actions/enableNewUiSelected.svg`
- [x] `/actions/expandall.svg`; also: `/expui/general/expandAll.svg`; sister: actions/navigation/expand-all
- [x] `/actions/findBackward.svg`; also: `/expui/actions/findBackward.svg`
- [x] `/actions/findEntireFile.svg`; also: `/expui/actions/findEntireFile.svg`
- [x] `/actions/findForward.svg`; also: `/expui/actions/findForward.svg`
- [x] `/actions/groupBy.svg`
- [x] `/actions/GroupByClass.svg`; also: `/expui/actions/groupByClass.svg`
- [x] `/actions/GroupByFile.svg`; also: `/expui/actions/groupByFile.svg`
- [x] `/actions/groupByMethod.svg`; also: `/expui/actions/groupByMethod.svg`
- [x] `/actions/GroupByModule.svg`; also: `/expui/actions/groupByModule.svg`
- [x] `/actions/GroupByModuleGroup.svg`; also: `/expui/actions/groupByModuleGroup.svg`
- [x] `/actions/GroupByPackage.svg`; also: `/expui/actions/groupByPackage.svg`
- [x] `/actions/GroupByPrefix.svg`
- [x] `/actions/groupByTestProduction.svg`; also: `/expui/actions/groupByTestProduction.svg`
- [x] `/actions/inlayRenameInCommentsActive.svg` (12×12); also: `/expui/codeInsight/inlayRenameInCommentsActive.svg`
- [x] `/actions/inlayRenameInNoCodeFiles.svg` (12×12); also: `/expui/codeInsight/inlayRenameInNoCodeFiles.svg`
- [x] `/actions/inlayRenameInNoCodeFilesActive.svg` (12×12); also: `/expui/codeInsight/inlayRenameInNoCodeFilesActive.svg`
- [x] `/actions/inlaySecuredShield.svg` (12×12); also: `/expui/codeInsight/inlaySecuredShield.svg`
- [x] `/actions/inlineDropFrameSelected.svg` (12×12)
- [x] `/actions/inSelection.svg`; also: `/expui/actions/inSelection.svg`
- [x] `/actions/install.svg`; also: `/expui/actions/install.svg`
- [x] `/actions/intentionBulb.svg`; also: `/expui/codeInsight/intentionBulb.svg`
- [x] `/actions/intentionBulbGrey.svg`; also: `/expui/codeInsight/intentionBulbGrey.svg`
- [x] `/actions/matchCase.svg`; also: `/expui/inline/matchCase.svg`, `/actions/matchCaseHovered.svg`, `/actions/matchCaseSelected.svg`

## D02: Editor, actions and general controls (2 of 5)

- [x] `/actions/minimap.svg`; also: `/expui/actions/minimap.svg`
- [x] `/actions/moduleDirectory.svg`
- [x] `/actions/move-to-button.svg` (12×12); also: `/expui/actions/moveToButton.svg`
- [x] `/actions/moveToBottomRight.svg`; also: `/expui/actions/moveToBottomRight.svg`
- [x] `/expui/actions/moveToLeft.svg`
- [x] `/expui/actions/moveToLeftSideBySide.svg`
- [x] `/actions/moveToLeftTop.svg`; also: `/expui/actions/moveToLeftTop.svg`
- [x] `/expui/actions/moveToRight.svg`
- [x] `/actions/moveToRightBottom.svg`; also: `/expui/actions/moveToRightBottom.svg`
- [x] `/expui/actions/moveToRightSideBySide.svg`
- [x] `/actions/moveToRightTop.svg`; also: `/expui/actions/moveToRightTop.svg`
- [x] `/actions/moveToTopLeft.svg`
- [x] `/actions/moveToTopRight.svg`
- [x] `/expui/actions/notificationsBottomLeft.svg`
- [x] `/expui/actions/notificationsBottomRight.svg`
- [x] `/expui/actions/notificationsTopLeft.svg`
- [x] `/expui/actions/notificationsTopRight.svg`
- [x] `/actions/play_back.svg`; also: `/icons/expui/playBack.svg`, `/expui/actions/playBack.svg`
- [x] `/expui/actions/playSound.svg`
- [x] `/actions/popFrame.svg`; also: `/expui/actions/popFrame.svg`
- [x] `/actions/preserveCase.svg`; also: `/actions/preserveCaseHover.svg`, `/expui/inline/preserveCase.svg`, `/actions/preserveCaseSelected.svg`
- [x] `/actions/previewDetailsVertically.svg`; also: `/expui/general/previewHorizontally.svg`
- [x] `/actions/profile.svg`; also: `/expui/run/profile.svg`
- [x] `/actions/profileBlue.svg`; also: `/expui/actions/profileBlue.svg`
- [x] `/actions/profileCPU.svg`; also: `/expui/actions/profileCPU.svg`
- [x] `/actions/profileRed.svg`; also: `/expui/actions/profileRed.svg`
- [x] `/actions/profileYellow.svg`; also: `/expui/actions/profileYellow.svg`
- [x] `/actions/projectDirectory.svg`; also: `/expui/actions/projectDirectory.svg`
- [x] `/actions/projectWideAnalysisOff.svg`; also: `/expui/general/projectWideAnalysisOff.svg`
- [x] `/actions/projectWideAnalysisOn.svg`; also: `/expui/general/projectWideAnalysisOn.svg`
- [x] `/actions/quickfixBulb.svg`; also: `/expui/codeInsight/quickfixBulb.svg`
- [x] `/actions/quickfixOffBulb.svg`; also: `/expui/codeInsight/quickfixOffBulb.svg`
- [x] `/actions/realIntentionBulb.svg`; also: `/expui/actions/realIntentionBulb.svg`
- [x] `/actions/rebuild.svg`; also: `/expui/build/rebuild.svg`, `/icons/rebuildResource.svg`
- [x] `/actions/refactoringBulb.svg`; also: `/expui/actions/refactoringBulb.svg`
- [x] `/actions/reformatCode.svg`; also: `/expui/actions/reformatCode.svg`
- [x] `/actions/replace.svg`; also: `/expui/actions/replace.svg`
- [x] `/actions/report.svg` (14×14); also: `/expui/actions/report.svg`; sister: actions/file/report
- [x] `/actions/rerun.svg`; also: `/expui/run/rerun.svg`, `/icons/restartResourceWithoutDebugger.svg`

## D03: Editor, actions and general controls (3 of 5)

- [x] `/actions/rerunAutomatically.svg`; also: `/expui/actions/rerunAutomatically.svg`
- [x] `/actions/restart.svg`; also: `/expui/run/restart.svg`, `/icons/restartResource.svg`
- [x] `/actions/restartFrame.svg`; also: `/expui/run/restartFrame.svg`
- [x] `/actions/runAll.svg`; also: `/expui/actions/runAll.svg`, `/tips/images/app.actions.runAll.svg`
- [x] `/actions/shortcutFilter.svg`; also: `/expui/actions/shortcutFilter.svg`
- [x] `/actions/showCode.svg`; also: `/actions/toggleVisibility.svg`, `/expui/actions/toggleVisibility.svg`
- [x] `/actions/showImportStatements.svg`; also: `/expui/actions/showImportStatements.svg`
- [x] `/actions/startMemoryProfile.svg`; also: `/expui/actions/startMemoryProfile.svg`
- [x] `/actions/stepOutCodeBlock.svg`; also: `/expui/run/stepOutCodeBlock.svg`
- [x] `/actions/stopAndRestart.svg`; also: `/expui/actions/restartStop.svg`
- [x] `/actions/stopRefresh.svg`; also: `/expui/actions/stopRefresh.svg`
- [x] `/actions/suggestedRefactoringBulb.svg`; also: `/expui/actions/suggestedRefactoringBulb.svg`
- [x] `/actions/syncPanels.svg`
- [x] `/expui/actions/unshare.svg`
- [x] `/expui/actions/viewAsImage.svg`
- [x] `/actions/words.svg`; also: `/actions/wordsHovered.svg`, `/actions/wordsSelected.svg`, `/expui/inline/exactWords.svg`; sister: apps/words
- [x] `/codeStyle/AddNewSectionRule.svg`
- [x] `/expui/duplicates/sendToTheLeft.svg`
- [x] `/expui/duplicates/sendToTheLeftGrayed.svg`
- [x] `/expui/duplicates/sendToTheRight.svg`
- [x] `/expui/duplicates/sendToTheRightGrayed.svg`
- [x] `/general/addJdk.svg`
- [x] `/general/arrowDownSmall.svg` (9×5)
- [x] `/general/arrowLeft.svg`; also: `/general/chevron-left.svg`, `/actions/arrowCollapse.svg`, `/expui/general/chevronLeft.svg`
- [x] `/general/arrowRight.svg`
- [x] `/general/arrowSplitCenterH.svg`
- [x] `/general/arrowSplitCenterV.svg`
- [x] `/general/buttonDropTriangle.svg` (8×4)
- [x] `/general/chevron-right.svg`; also: `/expui/general/chevronRight.svg`
- [x] `/expui/general/chevronDownLargeWhite.svg`
- [x] `/general/debugDisabled.svg`; also: `/expui/general/debugDisabled.svg`, `/rider/general/debugDisabled.svg`, `/rider/expui/general/debugDisabled.svg`
- [x] `/general/drag.svg`; also: `/expui/general/drag.svg`, `/rider/general/drag.svg`, `/rider/expui/general/drag.svg`
- [x] `/general/dropdown.svg` **[overlay]**; also: `/expui/general/dropdown.svg`; sister: actions/menu/dropdown
- [x] `/general/dropdownGutter.svg` (13×13); also: `/expui/general/dropdownGutter.svg`
- [x] `/expui/general/editorOnly.svg`; also: `/general/layoutEditorOnly.svg`
- [x] `/expui/general/editorPreview.svg`; also: `/general/layoutEditorPreview.svg`
- [x] `/expui/general/editorPreviewVertical.svg`
- [x] `/general/ellipsis.svg` (9×9)

## D04: Editor, actions and general controls (4 of 5)

- [x] `/general/exclMark.svg`
- [x] `/general/greenCheckmark.svg`; also: `/expui/general/greenCheckmark.svg`
- [x] `/expui/general/groups.svg`
- [x] `/expui/general/hashtag.svg`
- [x] `/expui/general/indentDetected.svg`
- [x] `/general/inlineClose.svg`; also: `/expui/inline/inlineClose.svg`, `/general/inlineCloseHover.svg`
- [x] `/general/inspectionsMixed.svg`; also: `/expui/general/inspections/inspectionsMixed.svg`
- [x] `/general/inspectionsOKEmpty.svg`; also: `/expui/general/inspections/inspectionsOKEmpty.svg`
- [x] `/general/inspectionsPause.svg`; also: `/expui/general/inspections/inspectionsPause.svg`
- [x] `/general/inspectionsTrafficOff.svg`; also: `/expui/general/inspections/inspectionsTrafficOff.svg`
- [x] `/general/inspectionsWarningEmpty.svg`; also: `/expui/general/inspections/inspectionsWarningEmpty.svg`
- [x] `/expui/general/keyboard.svg`; sister: devices/keyboard
- [x] `/general/locate.svg`; also: `/expui/general/locate.svg`
- [x] `/expui/general/lockedUltimate.svg`
- [x] `/expui/general/menu.svg`; sister: actions/menu/menu
- [x] `/general/modified.svg` (13×13); also: `/expui/fileTypes/modified.svg`; sister: emblems/modified
- [x] `/general/modifiedSelected.svg` (13×13)
- [x] `/general/moreTabs.svg`
- [x] `/general/overridenMethod.svg`; also: `/expui/general/overriddenMethod.svg`
- [x] `/general/overridingMethod.svg`; also: `/expui/general/overridingMethod.svg`
- [x] `/expui/general/pinHovered.svg`
- [x] `/expui/general/pinSelected.svg`
- [x] `/expui/general/pinSelectedHovered.svg`
- [x] `/expui/general/previewOnly.svg`; also: `/general/layoutPreviewOnly.svg`
- [x] `/general/projectConfigurable.svg` (9×9); also: `/expui/general/projectConfigurable.svg`
- [x] `/general/projectStructure.svg`; also: `/expui/general/projectStructure.svg`
- [x] `/general/readerMode.svg`; also: `/expui/general/readerMode.svg`
- [x] `/expui/general/refreshAuto.svg`
- [x] `/general/runWithCoverage.svg`; also: `/expui/run/runWithCoverage.svg`
- [x] `/expui/general/scrollDown.svg`; also: `/runConfigurations/scroll_down.svg`
- [x] `/expui/general/scrollUp.svg`; also: `/runConfigurations/scroll_up.svg`
- [x] `/expui/general/selectIn.svg`
- [x] `/general/separatorH.svg`; also: `/expui/general/separatorHorizontal.svg`
- [x] `/general/show_to_implement.svg`; also: `/general/implementingMethod.svg`, `/expui/general/showToImplement.svg`
- [x] `/expui/general/sortBy.svg`
- [x] `/general/tbHidden.svg`
- [x] `/general/tbShown.svg`
- [x] `/general/todoImportant.svg`
- [x] `/general/todoQuestion.svg`

## D05: Editor, actions and general controls (5 of 5)

- [x] `/general/treeHovered.svg`; also: `/expui/general/treeHovered.svg`
- [x] `/general/treeSelected.svg`; also: `/expui/general/treeSelected.svg`
- [x] `/graph/layout.svg`; also: `/general/layout.svg`, `/icons/erDiagram.svg`, `/expui/general/layout.svg`, `/expui/general/related.svg`, `/icons/newui/erDiagram.svg`, `/debugger/restoreLayout.svg`, `/expui/graph/graphLayout.svg`, `/rider/toolwindows/toolwindowProjectDiagram.svg`, `/resharper/Diagramming/DiagramProjectDependency.svg`, `/rider/expui/toolwindows/toolwindowProjectDiagram.svg`, `/resharper/expui/Diagramming/DiagramProjectDependency.svg`, `/rider/expui/toolwindows/toolwindowProjectDiagram@20x20.svg`
- [x] `/graph/nodeSelectionMode.svg`
- [x] `/graph/snapToGrid.svg`
- [x] `/icons/associated.svg`; also: `/actions/moreHorizontal.svg`, `/expui/general/moreHorizontal.svg`, `/expui/general/moreHorizontal@20x20.svg`
- [x] `/icons/set.svg`; also: `/json/object.svg`, `/icons/expui/set.svg`, `/icons/mongoField.svg`, `/expui/json/object.svg`, `/actions/prettyPrint.svg`, `/icons/expui/mongoField.svg`, `/toolwindows/toolWindowJsonPath.svg`, `/expui/toolwindows/toolWindowJsonPath.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/codeCell.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/codeCell.svg`, `/expui/toolwindows/toolWindowJsonPath@20x20.svg`
- [x] `/icons/tools/mcp.svg`
- [x] `/icons/tools/plan.svg`
- [x] `/icons/tools/retrieveData.svg`
- [x] `/icons/tools/skill.svg`
- [x] `/icons/tools/switchMode.svg`
- [x] `/icons/tools/thinking.svg`
- [x] `/ide/pipetteRollover.svg`; also: `/ide/pipette_rollover.svg`, `/expui/image/colorPickerRollover.svg`
- [x] `/expui/inline/newLine.svg`; also: `/actions/searchNewLine.svg`, `/actions/searchNewLineHover.svg`; sister: actions/edit/newline
- [x] `/modules/addExcludedRoot.svg`; also: `/expui/actions/addExcludedRoot.svg`
- [x] `/modules/split.svg`; also: `/expui/actions/split.svg`; sister: actions/vcs/split
- [x] `/nodes/deploy.svg`; also: `/expui/actions/deploy.svg`
- [x] `/expui/nodes/generated.svg`; also: `/actions/generatedFolder.svg`, `/expui/actions/generated.svg`, `/modules/generatedFolder.svg`
- [x] `/nodes/read-access.svg`; also: `/actions/showReadAccess.svg`, `/expui/actions/showReadAccess.svg`
- [x] `/nodes/undeploy.svg`; also: `/expui/actions/undeploy.svg`
- [x] `/nodes/write-access.svg`; also: `/actions/showWriteAccess.svg`, `/expui/actions/showWriteAccess.svg`
- [x] `/expui/run/debug.svg`; also: `/actions/startDebugger.svg`
- [x] `/expui/run/restartDebug.svg`; also: `/actions/restartDebugger.svg`, `/icons/restartResourceWithDebugger.svg`
- [x] `/expui/stub.svg`; also: `/expui/stub@20x20.svg`; same name: `/actions/stub.svg`
- [x] `/table/pagination.svg`; also: `/expui/table/pagination.svg`
- [x] `/toolbar/addSlot.svg`
- [x] `/toolbarDecorator/addBlankLine.svg`
- [x] `/toolbarDecorator/addClass.svg`
- [x] `/toolbarDecorator/addFolder.svg`
- [x] `/toolbarDecorator/addIcon.svg`
- [x] `/toolbarDecorator/addJira.svg`
- [x] `/toolbarDecorator/addPattern.svg`
- [x] `/toolbarDecorator/addRemoteDatasource.svg`
- [x] `/toolbarDecorator/addYouTrack.svg`
- [x] `/toolbarDecorator/exportSmall.svg`
- [x] `/expui/vcs/changes.svg`; also: `/actions/listChanges.svg`

## D06: Tool windows, notifications and status (1 of 3)

- [x] `/expui/build/completionCloud.svg`
- [x] `/expui/build/completionLocalCache.svg`
- [x] `/ide/dislike.svg` (20×20)
- [x] `/ide/dislikeDimmed.svg` (20×20)
- [x] `/ide/dislikeSelected.svg` (20×20)
- [x] `/ide/errorPoint.svg` (6×6)
- [x] `/ide/externalLinkArrowWhite.svg` (14×14); also: `/expui/ide/externalLinkWhite.svg`
- [x] `/ide/feedback.svg`
- [x] `/ide/gift.svg`; also: `/expui/ide/gift.svg`
- [x] `/ide/grayDot.svg`; also: `/icons/localChanges.svg`, `/icons/expui/localChanges.svg`
- [x] `/ide/hectorOff.svg`
- [x] `/ide/hectorOn.svg`
- [x] `/ide/hectorSyntax.svg`
- [x] `/ide/like.svg` (20×20)
- [x] `/ide/likeDimmed.svg` (20×20)
- [x] `/ide/likeSelected.svg` (20×20)
- [x] `/ide/link.svg` (12×12); sister: actions/network/link
- [x] `/ide/localScope.svg`; also: `/expui/ide/localScope.svg`, `/ide/localScopeAction.svg`
- [x] `/ide/macro/recording_1.svg`
- [x] `/ide/macro/recording_2.svg`
- [x] `/ide/macro/recording_3.svg`
- [x] `/ide/macro/recording_4.svg`
- [x] `/ide/notification/dropTriangle.svg`
- [x] `/ide/rating1.svg` (11×11)
- [x] `/ide/rating2.svg` (11×11)
- [x] `/ide/rating3.svg` (11×11)
- [x] `/ide/rating4.svg` (11×11)
- [x] `/ide/runAnything/openRecentProject.svg`
- [x] `/expui/ide/sharedScope.svg`
- [x] `/ide/statusbar_arrows.svg` (7×10)

## D07: Tool windows, notifications and status (2 of 3)

- [x] `/ide/upDown.svg`
- [x] `/images/expui/transfer.svg`; also: `/images/transferToolWindow.svg`, `/expui/toolwindows/dataflow.svg`, `/toolwindows/toolWindowAnalyzeDataflow.svg`, `/images/expui/transfer@20x20.svg`, `/expui/toolwindows/dataflow@20x20.svg`
- [x] `/images/expui/webServer.svg`; also: `/images/webServerToolWindow.svg`, `/expui/toolwindows/webServer.svg`, `/toolwindows/toolWindowServer.svg`, `/images/expui/webServer@20x20.svg`, `/expui/toolwindows/webServer@20x20.svg`
- [x] `/process/progressPauseHover.svg` (14×14); also: `/expui/progress/pauseHovered.svg`, `/process/progressPauseSmallHover.svg`
- [x] `/process/progressResumeHover.svg` (14×14); also: `/expui/progress/resumeHovered.svg`, `/process/progressResumeSmallHover.svg`
- [x] `/process/step_1.svg`
- [x] `/process/step_2.svg`
- [x] `/process/step_3.svg`
- [x] `/process/step_4.svg`
- [x] `/process/step_5.svg`
- [x] `/process/step_6.svg`
- [x] `/process/step_7.svg`
- [x] `/process/step_8.svg`
- [x] `/process/step_mask.svg`
- [x] `/process/step_passive.svg`
- [x] `/process/stopHovered.svg` (14×14); also: `/process/stopSmallHovered.svg`, `/expui/progress/stopHovered.svg`
- [x] `/scope/production.svg`; also: `/nodes/configFolder.svg`, `/expui/build/taskGroup.svg`
- [x] `/scope/scratches.svg`; also: `/expui/fileTypes/scratches.svg`
- [x] `/status/failedInProgress.svg`; also: `/expui/status/failedInProgress.svg`
- [x] `/expui/toolwindows/ant.svg`; also: `/toolwindows/toolWindowAnt.svg`, `/expui/toolwindows/ant@20x20.svg`
- [x] `/expui/toolwindows/changes.svg`; also: `/expui/toolwindows/changes@20x20.svg`
- [x] `/expui/toolwindows/debug.svg`; also: `/toolwindows/toolWindowDebugger.svg`, `/expui/toolwindows/debug@20x20.svg`
- [x] `/expui/toolwindows/dependencies.svg`; also: `/expui/toolwindows/dependencies@20x20.svg`
- [x] `/toolwindows/errorEvents.svg` (13×13); same name: `/ide/notification/errorEvents.svg`
- [x] `/expui/toolwindows/hierarchy.svg`; also: `/toolwindows/toolWindowHierarchy.svg`, `/expui/toolwindows/hierarchy@20x20.svg`
- [x] `/toolwindows/infoEvents.svg` (13×13); same name: `/ide/notification/infoEvents.svg`
- [x] `/expui/toolwindows/meetNewUi.svg`; also: `/expui/toolwindows/meetNewUi@20x20.svg`
- [x] `/expui/toolwindows/messages.svg`; also: `/expui/toolwindows/messages@20x20.svg`
- [x] `/toolwindows/noEvents.svg` (13×13); same name: `/ide/notification/noEvents.svg`
- [x] `/expui/toolwindows/palette.svg`; also: `/toolwindows/toolWindowPalette.svg`, `/expui/toolwindows/palette@20x20.svg`
- [x] `/toolwindows/problemsEmpty.svg` (13×13)

## D08: Tool windows, notifications and status (3 of 3)

- [x] `/expui/toolwindows/profilerAndroid.svg`; also: `/toolwindows/toolWindowProfilerAndroid.svg`, `/expui/toolwindows/profilerAndroid@20x20.svg`
- [x] `/expui/toolwindows/repositories.svg`; also: `/expui/toolwindows/repositories@20x20.svg`
- [x] `/expui/toolwindows/task.svg`; also: `/expui/toolwindows/task@20x20.svg`
- [x] `/toolwindows/toolWindowAskAI.svg` (13×13); also: `/expui/toolwindows/toolWindowAskAI.svg`, `/rider/toolwindows/toolWindowAskAI.svg`, `/rider/expui/toolwindows/toolWindowAskAI.svg`, `/expui/toolwindows/toolWindowAskAI@20x20.svg`, `/rider/expui/toolwindows/toolWindowAskAI@20x20.svg`
- [x] `/toolwindows/toolWindowCommander.svg` (13×13)
- [x] `/toolwindows/toolWindowComponents.svg` (13×13); also: `/expui/toolwindows/toolWindowComponents.svg`, `/expui/toolwindows/toolWindowComponents@20x20.svg`
- [x] `/toolwindows/toolWindowDataView.svg` (13×13); also: `/expui/toolwindows/toolWindowDataView.svg`, `/expui/toolwindows/toolWindowDataView@20x20.svg`
- [x] `/toolwindows/toolWindowDevMode.svg` (13×13); also: `/expui/toolwindows/toolWindowDevMode.svg`, `/expui/toolwindows/toolWindowDevMode@20x20.svg`
- [x] `/expui/toolwindows/toolWindowDuplicates.svg`; also: `/expui/toolwindows/toolWindowDuplicates@20x20.svg`
- [x] `/toolwindows/toolWindowFavorites.svg` (13×13)
- [x] `/toolwindows/toolWindowInspection.svg` (13×13); also: `/expui/toolwindows/toolWindowInspection.svg`, `/expui/toolwindows/toolWindowInspection@20x20.svg`
- [x] `/toolwindows/toolWindowMessages.svg` (13×13)
- [x] `/toolwindows/toolWindowModuleDependencies.svg` (13×13)
- [x] `/toolwindows/toolWindowOverflow.svg` (13×13); also: `/expui/toolwindows/toolWindowOverflow.svg`, `/expui/toolwindows/toolWindowOverflow@20x20.svg`
- [x] `/toolwindows/toolWindowRunWithCoverage.svg` (13×13); also: `/expui/toolwindows/toolWindowRunWithCoverage.svg`, `/expui/toolwindows/toolWindowRunWithCoverage@20x20.svg`
- [x] `/toolwindows/toolWindowUIDesigner.svg` (13×13)
- [x] `/toolwindows/toolWindowVariableView.svg` (13×13); also: `/expui/toolwindows/toolWindowVariableView.svg`, `/expui/toolwindows/toolWindowVariableView@20x20.svg`
- [x] `/toolwindows/warningEvents.svg` (13×13); same name: `/ide/notification/warningEvents.svg`
- [x] `/ultimate/lockWhite.svg`
- [x] `/ultimate/pycharmLock.svg`
- [x] `/vcs/Unshelve.svg`; also: `/expui/vcs/unshelve.svg`, `/vcs/unshelveSilent.svg`, `/ide/outgoingChangesOn.svg`
- [x] `/welcome/createNewProjectTab.svg` (24×24); also: `/expui/welcome/createNewProjectTab.svg`
- [x] `/welcome/createNewProjectTabSelected.svg` (24×24)
- [x] `/welcome/fromVCSTab.svg` (24×24); also: `/expui/welcome/fromVCSTab.svg`
- [x] `/welcome/fromVCSTabSelected.svg` (24×24)
- [x] `/welcome/learnTab/jetBrainsAcademy.svg`
- [x] `/welcome/openSelected.svg` (24×24)
- [x] `/welcome/recentProjects/remoteProject.svg`
- [x] `/welcome/recentProjects/remove-hover.svg` (10×10)
- [x] `/welcome/recentProjects/removeDisabled-hover.svg` (10×10)
- [x] `/welcome/recentProjects/removeDisabled.svg` (10×10)

## D09: Gutter, hierarchy and code symbols (1 of 5)

- [x] `/gutter/colors.svg` (12×12); also: `/expui/gutter/colors.svg`
- [x] `/gutter/extAnnotation.svg` (12×12); also: `/expui/gutter/extAnnotation.svg`
- [x] `/expui/gutter/fold.svg` (9×9)
- [x] `/expui/gutter/foldBottom.svg` (9×9)
- [x] `/gutter/implementedMethod.svg` (12×12); also: `/expui/gutter/implementedMethod.svg`
- [x] `/gutter/implementingFunctionalInterface.svg` (12×12); also: `/expui/gutter/implementingFunctionalInterface.svg`
- [x] `/gutter/implementingMethod.svg` (12×12); also: `/expui/gutter/implementingMethod.svg`
- [x] `/gutter/java9Service.svg` (12×12)
- [x] `/gutter/overridenMethod.svg` (12×12); also: `/expui/gutter/overridenMethod.svg`
- [x] `/gutter/overridingMethod.svg` (12×12); also: `/expui/gutter/overridingMethod.svg`
- [x] `/gutter/readAccess.svg` (12×12); also: `/expui/gutter/readAccess.svg`
- [x] `/gutter/recursiveMethod.svg` (12×12); also: `/expui/gutter/recursiveMethod.svg`
- [x] `/expui/gutter/rerun.svg` (14×14); also: `/runConfigurations/testState/run_run.svg`
- [x] `/expui/gutter/runError.svg` (14×14); also: `/runConfigurations/testState/red2.svg`
- [x] `/expui/gutter/runFailed.svg` (14×14); also: `/runConfigurations/testState/yellow2.svg`
- [x] `/expui/gutter/runInQueue.svg` (14×14)
- [x] `/expui/gutter/runSuccess.svg` (14×14); also: `/runConfigurations/testState/green2.svg`
- [x] `/gutter/siblingInheritedMethod.svg` (12×12); also: `/expui/gutter/siblingInheritedMethod.svg`
- [x] `/gutter/suggestedRefactoringBulb.svg` (12×12); also: `/expui/gutter/suggestedRefactoring.svg`
- [x] `/gutter/suggestedRefactoringBulbDisabled.svg` (13×12); also: `/expui/gutter/suggestedRefactoringDisabled.svg`
- [x] `/expui/gutter/unfold.svg` (9×9)
- [x] `/gutter/unique.svg` (8×8)
- [x] `/gutter/writeAccess.svg` (12×12); also: `/expui/gutter/writeAccess.svg`
- [x] `/hierarchy/methodDefined.svg` (8×8)
- [x] `/hierarchy/methodNotDefined.svg` (8×8)
- [x] `/hierarchy/shouldDefineMethod.svg` (8×8)
- [x] `/hierarchy/subtypes.svg`; also: `/expui/hierarchy/subtypes.svg`
- [x] `/hierarchy/supertypes.svg`; also: `/expui/hierarchy/supertypes.svg`
- [x] `/icons/aggregate.svg`; also: `/expui/nodes/attribute.svg`, `/icons/expui/aggregate.svg`, `/nodes/objectTypeAttribute.svg`
- [x] `/icons/col.svg`; also: `/icons/column.svg`, `/nodes/dataColumn.svg`, `/icons/expui/column.svg`, `/icons/newui/column.svg`, `/expui/nodes/dataColumn.svg`
- [x] `/icons/collation.svg`; also: `/icons/expui/collation.svg`, `/objectBrowser/sortByType.svg`, `/expui/objectBrowser/sortByType.svg`
- [x] `/icons/list.svg`; also: `/json/array.svg`, `/expui/json/array.svg`, `/icons/expui/list.svg`; same name: `/modifiers/list.svg`; sister: actions/file/list
- [x] `/icons/resourceRoot.svg`; also: `/nodes/templateRoot.svg`, `/icons/virtualFolder.svg`, `/expui/nodes/templateRoot.svg`, `/icons/expui/virtualFolder.svg`
- [x] `/icons/synonym.svg`; also: `/nodes/related.svg`, `/expui/nodes/related.svg`, `/icons/expui/synonym.svg`
- [x] `/javaee/home.svg`; also: `/expui/javaee/home.svg`, `/icons/javaee/home.svg`, `/icons/javaee/newui/home.svg`; sister: places/home
- [x] `/javaee/persistenceEntity.svg`; also: `/expui/javaee/persistenceEntity.svg`
- [x] `/javaee/webModuleGroup.svg`; also: `/expui/javaee/webModuleGroup.svg`
- [x] `/javaee/WebServiceClient.svg`; also: `/expui/javaee/webServiceClient.svg`
- [x] `/modifiers/arrow.svg`; sister: actions/selection/arrow
- [x] `/modifiers/arrowright.svg` **[overlay]**
- [x] `/modifiers/asterisk.svg`

## D10: Gutter, hierarchy and code symbols (2 of 5)

- [x] `/modifiers/bean.svg`
- [x] `/modifiers/bench.svg`
- [x] `/modifiers/blocked.svg`
- [x] `/modifiers/braces.svg`
- [x] `/modifiers/build.svg` **[overlay]**; sister: actions/code/build
- [x] `/modifiers/chat.svg` **[overlay]**
- [x] `/modifiers/check.svg`
- [x] `/modifiers/client.svg`
- [x] `/modifiers/clock.svg` **[overlay]**; sister: objects/clock
- [x] `/modifiers/cloud.svg`; sister: network/cloud
- [x] `/modifiers/code.svg`
- [x] `/modifiers/config.svg` **[overlay]**
- [x] `/modifiers/console.svg` **[overlay]**; sister: apps/console
- [x] `/modifiers/contexts.svg`; also: `/fileTypes/contextsModifier.svg`, `/expui/fileTypes/contextsModifier.svg`
- [x] `/modifiers/cross.svg`
- [x] `/modifiers/cup.svg`
- [x] `/modifiers/data.svg`
- [x] `/modifiers/db.svg`
- [x] `/modifiers/debug.svg`; also: `/icons/greenBugOverlap.svg`, `/icons/expui/greenBugOverlap.svg`
- [x] `/modifiers/dot.svg`
- [x] `/modifiers/down.svg` **[overlay]**
- [x] `/modifiers/edit.svg` **[overlay]**
- [x] `/modifiers/embeddable.svg`
- [x] `/modifiers/factory.svg`
- [x] `/modifiers/failed.svg` **[overlay]**
- [x] `/modifiers/flow.svg`
- [x] `/modifiers/gear.svg` **[overlay]**
- [x] `/modifiers/generated.svg`
- [x] `/modifiers/git.svg` **[overlay]**; sister: actions/code/git
- [x] `/modifiers/goTo.svg`
- [x] `/modifiers/group.svg`
- [x] `/modifiers/inside.svg`
- [x] `/modifiers/items.svg`
- [x] `/modifiers/key.svg` **[overlay]**; sister: objects/key
- [x] `/modifiers/library.svg` **[overlay]**; sister: mime/library
- [x] `/modifiers/memory.svg`; sister: devices/memory
- [x] `/modifiers/module.svg` **[overlay]**; sister: actions/code/module
- [x] `/modifiers/package.svg` **[overlay]**; sister: actions/code/package

## D11: Gutter, hierarchy and code symbols (3 of 5)

- [x] `/modifiers/plug.svg`
- [x] `/modifiers/plus.svg`
- [x] `/modifiers/ref.svg`
- [x] `/modifiers/refresh.svg` **[overlay]**; sister: actions/refresh/refresh
- [x] `/modifiers/replay.svg`
- [x] `/modifiers/resources.svg`
- [x] `/modifiers/run.svg` **[overlay]**; sister: actions/code/run
- [x] `/modifiers/save.svg` **[overlay]**; sister: actions/save/save
- [x] `/modifiers/schema.svg` **[overlay]**; sister: mime/schema
- [x] `/modifiers/search.svg` **[overlay]**; sister: actions/edit/search
- [x] `/modifiers/share.svg` **[overlay]**
- [x] `/modifiers/snapshot.svg`
- [x] `/modifiers/star.svg` **[overlay]**
- [x] `/modifiers/stop.svg` **[overlay]**; sister: actions/player/stop
- [x] `/modifiers/suspend.svg` **[overlay]**
- [x] `/modifiers/table.svg` **[overlay]**; sister: actions/table/table
- [x] `/modifiers/watch.svg` **[overlay]**; sister: actions/code/watch
- [x] `/modifiers/web.svg` **[overlay]**
- [x] `/modifiers/zip.svg`
- [x] `/modules/annotation.svg`; also: `/expui/nodes/annotationFolder.svg`; sister: actions/code/annotation
- [x] `/modules/editFolder.svg`; also: `/expui/nodes/editFolder.svg`
- [x] `/modules/excludeRoot.svg`; also: `/expui/nodes/excludeRoot.svg`
- [x] `/modules/generatedTestRoot.svg`; also: `/expui/nodes/generatedTestRoot.svg`
- [x] `/modules/sourceRootFileLayer.svg`; also: `/expui/nodes/sourceRootFileLayer.svg`
- [x] `/modules/testRoot.svg`; also: `/expui/nodes/testRoot.svg`
- [x] `/modules/unloadedModule.svg`; also: `/expui/nodes/unloadedModule.svg`
- [x] `/modules/unmarkWebroot.svg`; also: `/expui/nodes/unmarkWebRoot.svg`
- [x] `/nodes/abstractException.svg`; also: `/expui/nodes/abstractException.svg`
- [x] `/nodes/abstractMethod.svg`; also: `/expui/nodes/methodAbstract.svg`
- [x] `/nodes/alias.svg`; also: `/expui/nodes/alias.svg`
- [x] `/nodes/annotationtype.svg`; also: `/expui/nodes/annotation.svg`; sister: actions/code/annotation
- [x] `/nodes/anonymousClass.svg`; also: `/expui/nodes/classAnonymous.svg`
- [x] `/nodes/artifact.svg`; also: `/expui/nodes/artifact.svg`
- [x] `/nodes/aspect.svg`
- [x] `/nodes/bookmarkGroup.svg`; also: `/expui/bookmarks/bookmarksList.svg`
- [x] `/nodes/c_plocal.svg`; also: `/nodes/packageLocal.svg`, `/expui/nodes/accessLocal.svg`
- [x] `/nodes/compiledClassesFolder.svg`; also: `/expui/nodes/compiledClassesFolder.svg`
- [x] `/nodes/controller.svg`; also: `/expui/nodes/controller.svg`
- [x] `/nodes/customRegion.svg`

## D12: Gutter, hierarchy and code symbols (4 of 5)

- [x] `/nodes/dataSchema.svg`; also: `/expui/nodes/dataSchema.svg`; same name: `/gutter/dataSchema.svg`, `/expui/gutter/dataSchema.svg`
- [x] `/nodes/doneMark.svg`
- [x] `/nodes/entryPoints.svg`; also: `/expui/nodes/entryPoints.svg`
- [x] `/nodes/errorIntroduction.svg`; also: `/expui/nodes/errorIntroduction.svg`
- [x] `/nodes/errorMark.svg` **[overlay]**
- [x] `/nodes/exceptionClass.svg`; also: `/expui/nodes/exception.svg`; sister: actions/uml/exception
- [x] `/nodes/excludedFromCompile.svg`
- [x] `/expui/nodes/excludedGenerated.svg`; also: `/modules/excludedGeneratedRoot.svg`
- [x] `/nodes/extractedFolder.svg`; also: `/expui/nodes/extractedFolder.svg`
- [x] `/nodes/fieldPK.svg`
- [x] `/nodes/filePrivate.svg`
- [x] `/expui/nodes/generatedSource.svg`; also: `/modules/generatedSourceRoot.svg`
- [x] `/nodes/gvariable.svg`; also: `/expui/nodes/gvariable.svg`
- [x] `/nodes/ideaModule.svg`; also: `/expui/fileTypes/ideaModule.svg`
- [x] `/nodes/ideaProject.svg`; also: `/expui/nodes/ideaProject.svg`, `/nodes/enterpriseProject.svg`
- [x] `/nodes/include.svg`; also: `/expui/nodes/include.svg`
- [x] `/nodes/inspectionResults.svg`
- [x] `/nodes/j2eeParameter.svg`; also: `/nodes/classInitializer.svg`, `/expui/nodes/classInitializer.svg`
- [x] `/nodes/jarDirectory.svg`; also: `/expui/nodes/jarDirectory.svg`
- [x] `/nodes/javaDocFolder.svg`; also: `/expui/nodes/javaDocFolder.svg`
- [x] `/nodes/javaModule.svg`; also: `/expui/nodes/moduleJava.svg`, `/icons/SingleRunningContainer.svg`, `/icons/expui/singleRunningContainer.svg`, `/icons/newui/singleRunningContainer.svg`
- [x] `/nodes/jsf/renderer.svg`
- [x] `/nodes/junitTestMark.svg`; also: `/expui/nodes/junitTestMark.svg`, `/runConfigurations/testMark.svg`, `/expui/runConfigurations/junitTestMark.svg`
- [x] `/nodes/lambda.svg`; also: `/expui/nodes/lambda.svg`
- [x] `/nodes/locked.svg` **[overlay]**; also: `/modifiers/locked.svg`, `/expui/nodes/locked.svg`
- [x] `/nodes/logFolder.svg`; also: `/expui/nodes/logFolder.svg`
- [x] `/expui/nodes/mcpServer.svg`
- [x] `/expui/nodes/mcpServerWidget.svg`
- [x] `/nodes/methodReference.svg`; also: `/expui/nodes/methodReference.svg`
- [x] `/nodes/mnemonic.svg`; also: `/expui/bookmarks/mnemonic.svg`; same name: `/gutter/mnemonic.svg`, `/expui/gutter/mnemonic.svg`
- [x] `/nodes/modelClass.svg`; also: `/expui/nodes/modelClass.svg`
- [x] `/nodes/models.svg`; also: `/expui/nodes/models.svg`
- [x] `/nodes/Module.svg`; also: `/expui/nodes/module.svg`; same name: `/expui/nodes/module8x8.svg`; sister: actions/code/module
- [x] `/nodes/moduleGroup.svg`; also: `/expui/nodes/moduleGroup.svg`
- [x] `/nodes/multipleTypeDefinitions.svg`; also: `/expui/nodes/multipleTypeDefinitions.svg`
- [x] `/nodes/nativeLibrariesFolder.svg`; also: `/expui/nodes/nativeLibrariesFolder.svg`
- [x] `/nodes/pluginJB.svg`; also: `/expui/nodes/pluginJB.svg`
- [x] `/nodes/pluginnotinstalled.svg`
- [x] `/nodes/pluginobsolete.svg`
- [x] `/nodes/pluginRestart.svg`

## D13: Gutter, hierarchy and code symbols (5 of 5)

- [x] `/nodes/ppInvalid.svg`; also: `/nodes/unknownJdk.svg`, `/expui/nodes/ppInvalid.svg`, `/rider/schemaComparison/elementUnsupported.svg`, `/rider/expui/schemaComparison/elementUnsupported.svg`
- [x] `/nodes/private.svg`; also: `/nodes/c_private.svg`, `/expui/nodes/accessPrivate.svg`
- [x] `/nodes/processMark.svg`; also: `/expui/nodes/processMark.svg`
- [x] `/nodes/property.svg`; also: `/nodes/propertyRead.svg`, `/nodes/propertyWrite.svg`, `/expui/nodes/property.svg`, `/nodes/propertyReadWrite.svg`, `/nodes/propertyReadStatic.svg`, `/nodes/propertyWriteStatic.svg`, `/nodes/propertyReadWriteStatic.svg`
- [x] `/nodes/protected.svg`; also: `/nodes/c_protected.svg`, `/expui/nodes/accessProtected.svg`
- [x] `/nodes/public.svg`; also: `/nodes/c_public.svg`, `/expui/nodes/accessPublic.svg`
- [x] `/nodes/record.svg`; also: `/expui/nodes/record.svg`; same name: `/modifiers/record.svg`
- [x] `/nodes/resourceBundle.svg`; also: `/expui/nodes/resourceBundle.svg`
- [x] `/nodes/runnableMark.svg`; also: `/expui/nodes/runnableMark.svg`
- [x] `/nodes/rw-access.svg`
- [x] `/nodes/servlet.svg`; also: `/expui/nodes/servlet.svg`
- [x] `/nodes/shared.svg`; also: `/expui/nodes/shared.svg`; sister: actions/network/shared
- [x] `/nodes/sortBySeverity.svg`; also: `/expui/nodes/sortBySeverity.svg`
- [x] `/expui/nodes/starEmpty.svg`; also: `/nodes/notFavoriteOnHover.svg`
- [x] `/nodes/static.svg`; also: `/expui/nodes/static.svg`; sister: actions/code/static
- [x] `/nodes/tabAlert.svg`; also: `/expui/nodes/tabAlert.svg`
- [x] `/nodes/tabPin.svg`
- [x] `/nodes/target.svg`
- [x] `/nodes/template.svg`; also: `/expui/nodes/template.svg`
- [x] `/nodes/test.svg`; also: `/expui/nodes/test.svg`; same name: `/modifiers/test.svg`
- [x] `/nodes/testGroup.svg`; also: `/expui/nodes/testGroup.svg`
- [x] `/nodes/testIgnored.svg`; also: `/expui/nodes/testIgnored.svg`
- [x] `/nodes/testSourceFolder.svg`; also: `/expui/nodes/testSourceFolder.svg`
- [x] `/nodes/type.svg`; also: `/expui/nodes/type.svg`
- [x] `/expui/nodes/unloadedProject.svg`
- [x] `/nodes/upFolder.svg`; also: `/expui/nodes/upFolder.svg`
- [x] `/nodes/upLevel.svg`; also: `/expui/nodes/upLevel.svg`
- [x] `/nodes/warningIntroduction.svg`; also: `/expui/nodes/warningIntroduction.svg`
- [x] `/nodes/warningMark.svg` **[overlay]**
- [x] `/nodes/weblistener.svg`
- [x] `/nodes/word.svg`; also: `/expui/nodes/word.svg`; sister: apps/word
- [x] `/objectBrowser/abbreviatePackageNames.svg`; also: `/expui/objectBrowser/abbreviatePackageNames.svg`
- [x] `/objectBrowser/compactEmptyPackages.svg`; also: `/expui/objectBrowser/compactEmptyPackages.svg`
- [x] `/objectBrowser/flattenModules.svg`; also: `/expui/objectBrowser/flattenModules.svg`
- [x] `/objectBrowser/flattenPackages.svg`; also: `/expui/objectBrowser/flattenPackages.svg`
- [x] `/objectBrowser/sortedByUsage.svg`; also: `/expui/objectBrowser/sortByUsage.svg`
- [x] `/objectBrowser/visibilitySort.svg`; also: `/expui/objectBrowser/sortByVisibility.svg`
- [x] `/webreferences/messageQueue.svg`; also: `/expui/webReferences/messageQueue.svg`
- [x] `/webreferences/webSocket.svg`; also: `/expui/webReferences/webSocket.svg`
- [x] `/xml/css_class.svg`; also: `/expui/xml/cssClass.svg`
- [x] `/xml/html5.svg`
- [x] `/xml/html_id.svg`; also: `/expui/xml/id.svg`

## D14: Run, debug, test and profile (1 of 3)

- [x] `/expui/breakpoints/breakpointFieldUnsuspendentDisabled.svg` (14×14)
- [x] `/expui/breakpoints/breakpointMethodUnsuspendentDisabled.svg` (14×14)
- [x] `/expui/breakpoints/breakpointUnsuspendentDisabled.svg` (14×14)
- [x] `/expui/breakpoints/conditionalInstrumentation.svg` (14×14)
- [x] `/expui/breakpoints/loggingInstrumentation.svg` (14×14)
- [x] `/debugger/addToWatch.svg`; also: `/expui/debugger/addToWatch.svg`
- [x] `/debugger/attachToProcess.svg`; also: `/expui/run/attachToProcess.svg`
- [x] `/debugger/classLevelWatch.svg`; also: `/expui/debugger/classLevelWatch.svg`
- [x] `/debugger/db_array.svg`; also: `/expui/debugger/dbArray.svg`
- [x] `/debugger/db_dep_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldDependent.svg`
- [x] `/debugger/db_dep_line_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointDependent.svg`
- [x] `/debugger/db_dep_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodDependent.svg`
- [x] `/debugger/db_disabled_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointDisabled.svg`
- [x] `/debugger/db_disabled_breakpoint_process.svg`
- [x] `/debugger/db_disabled_exception_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointExceptionDisabled.svg`
- [x] `/debugger/db_disabled_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldDisabled.svg`
- [x] `/debugger/db_disabled_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodDisabled.svg`
- [x] `/debugger/db_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointField.svg`
- [x] `/debugger/db_invalid_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointInvalid.svg`
- [x] `/debugger/db_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethod.svg`
- [x] `/debugger/db_muted_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMuted.svg`
- [x] `/debugger/db_muted_dep_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldMutedDependent.svg`
- [x] `/debugger/db_muted_dep_line_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMutedDependent.svg`
- [x] `/debugger/db_muted_dep_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodMutedDependent.svg`
- [x] `/debugger/db_muted_disabled_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMutedDisabled.svg`
- [x] `/debugger/db_muted_disabled_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldMutedDisabled.svg`
- [x] `/debugger/db_muted_disabled_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodMutedDisabled.svg`
- [x] `/debugger/db_muted_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldMuted.svg`
- [x] `/debugger/db_muted_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodMuted.svg`
- [x] `/debugger/db_no_suspend_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointUnsuspendent.svg`
- [x] `/debugger/db_no_suspend_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldUnsuspendent.svg`
- [x] `/debugger/db_no_suspend_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodUnsuspendent.svg`
- [x] `/debugger/db_obsolete.svg` (12×12); also: `/expui/breakpoints/breakpointObsolete.svg`
- [x] `/debugger/db_set_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpoint.svg`
- [x] `/debugger/db_verified_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointValid.svg`
- [x] `/debugger/db_verified_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldValid.svg`
- [x] `/debugger/db_verified_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodValid.svg`

## D15: Run, debug, test and profile (2 of 3)

- [x] `/debugger/db_verified_no_suspend_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointUnsuspendentValid.svg`
- [x] `/debugger/db_verified_no_suspend_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldUnsuspendentValid.svg`
- [x] `/debugger/db_verified_no_suspend_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodUnsuspendentValid.svg`
- [x] `/debugger/evaluationResult.svg`; also: `/expui/debugger/evaluationResult.svg`
- [x] `/debugger/forceRunToCursor.svg`; also: `/expui/run/forceRunToCursor.svg`
- [x] `/debugger/forceStepInto.svg`; also: `/expui/run/forceStepInto.svg`
- [x] `/debugger/forceStepOver.svg`; also: `/expui/run/forceStepOver.svg`
- [x] `/debugger/frame.svg`; also: `/expui/debugger/frame.svg`
- [x] `/debugger/freeze.svg`; also: `/expui/debugger/freeze.svg`
- [x] `/debugger/freezeAll.svg`; also: `/expui/debugger/freezeAll.svg`
- [x] `/expui/debugger/inspectionSeverity.svg`
- [x] `/debugger/LambdaBreakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointLambda.svg`
- [x] `/debugger/MultipleBreakpoints.svg` (12×12); also: `/expui/breakpoints/multipleBreakpoints.svg`
- [x] `/debugger/multipleBreakpointsDisabled.svg` (14×14); same name: `/expui/breakpoints/multipleBreakpointsDisabled.svg`
- [x] `/debugger/multipleBreakpointsMuted.svg` (14×14); same name: `/expui/breakpoints/multipleBreakpointsMuted.svg`
- [x] `/debugger/muteBreakpoints.svg`; also: `/expui/run/muteBreakpoints.svg`
- [x] `/debugger/nextStatement.svg` (12×12); also: `/expui/debugger/nextStatement.svg`
- [x] `/debugger/promptInput.svg`; also: `/expui/debugger/promptInput.svg`
- [x] `/debugger/promptInputHistory.svg`; also: `/expui/debugger/promptInputHistory.svg`
- [x] `/debugger/selfreference.svg`; also: `/expui/debugger/selfReference.svg`
- [x] `/debugger/showCurrentFrame.svg`; also: `/expui/run/showCurrentFrame.svg`
- [x] `/debugger/smartStepInto.svg`; also: `/expui/run/smartStepInto.svg`
- [x] `/debugger/specialVar.svg`; also: `/expui/debugger/specialVar.svg`
- [x] `/debugger/stepIntoMyCode.svg`; also: `/expui/debugger/stepIntoMyCode.svg`
- [x] `/debugger/thaw.svg`; also: `/expui/debugger/thaw.svg`
- [x] `/debugger/thawAll.svg`; also: `/expui/debugger/thawAll.svg`
- [x] `/debugger/threadAtBreakpoint.svg`; also: `/expui/debugger/threadAtBreakpoint.svg`
- [x] `/debugger/threadCurrent.svg`; also: `/expui/debugger/threadCurrent.svg`
- [x] `/expui/debugger/threadDaemon.svg`
- [x] `/debugger/threadFrozen.svg`; also: `/expui/debugger/threadFrozen.svg`
- [x] `/debugger/threadGroupCurrent.svg`; also: `/expui/debugger/threadGroupCurrent.svg`
- [x] `/debugger/threadRunning.svg`; also: `/expui/debugger/threadRunning.svg`
- [x] `/debugger/threadStates/daemon_sign.svg`
- [x] `/debugger/threadStates/socket.svg`
- [x] `/expui/debugger/threadVirtual.svg`
- [x] `/debugger/variablesTab.svg`; also: `/expui/debugger/variablesTab.svg`

## D16: Run, debug, test and profile (3 of 3)

- [x] `/debugger/viewBreakpoints.svg`; also: `/expui/run/viewBreakpoints.svg`
- [x] `/debugger/watchLastReturnValue.svg`; also: `/expui/debugger/watchLastReturnValue.svg`
- [x] `/fileTypes/javaScript.svg`; also: `/expui/fileTypes/javaScript.svg`, `/icons/JavaScript_debug_configuration.svg`, `/icons/expui/javaScriptDebugConfiguration.svg`, `/org/jetbrains/kotlin/idea/icons/wizard/js.svg`, `/org/jetbrains/kotlin/idea/icons/expui/wizard/js.svg`
- [x] `/icons/actions/debuggerSync.svg`; also: `/expui/debugger/debuggerSync.svg`
- [x] `/icons/expui/breakpointExceptionUnsuspendent.svg` (14×14)
- [x] `/icons/expui/breakpointExceptionUnsuspendentDisabled.svg` (14×14)
- [x] `/icons/expui/detach.svg`; also: `/rider/debugger/detach.svg`, `/rider/expui/debugger/detach.svg`
- [x] `/icons/expui/javaScriptRemote.svg`; also: `/icons/JavaScript_remote_debug_configuration.svg`
- [x] `/icons/pinToTop/unpinnedItem.svg`; also: `/expui/debugger/pinToTop/unpinnedItem.svg`
- [x] `/icons/returnValue.svg`; also: `/icons/expui/returnValue.svg`
- [x] `/icons/expui/sourceMapDisable.svg`
- [x] `/icons/statusNotRun.svg`; also: `/expui/run/testNotRunYet.svg`, `/runConfigurations/testNotRan.svg`
- [x] `/icons/stream_debugger.svg`; also: `/icons/expui/traceStream.svg`
- [x] `/icons/valueMuted.svg`; also: `/icons/expui/valueMuted.svg`
- [x] `/profiler/collapseNode.svg` (9×9); also: `/expui/profiler/collapseNode.svg`
- [x] `/profiler/expandNode.svg` (9×9); also: `/expui/profiler/expandNode.svg`
- [x] `/profiler/rec.svg` (12×12); also: `/expui/profiler/rec.svg`
- [x] `/expui/run/restartFailedTests.svg`; also: `/runConfigurations/rerunFailedTests.svg`
- [x] `/expui/run/testCustom.svg`; also: `/runConfigurations/testCustom.svg`
- [x] `/expui/run/testFailed.svg`; also: `/runConfigurations/testFailed.svg`, `/runConfigurations/toolbarFailed.svg`
- [x] `/expui/run/testIgnored.svg`; also: `/runConfigurations/testIgnored.svg`
- [x] `/expui/run/testPassedIgnored.svg`; also: `/runConfigurations/testPassedIgnored.svg`, `/runConfigurations/toolbarPassedIgnored.svg`
- [x] `/expui/run/testPaused.svg`; also: `/runConfigurations/testPaused.svg`
- [x] `/expui/run/testSkipped.svg`; also: `/runConfigurations/testSkipped.svg`, `/runConfigurations/toolbarSkipped.svg`
- [x] `/expui/run/testTerminated.svg`; also: `/runConfigurations/testTerminated.svg`, `/runConfigurations/toolbarTerminated.svg`
- [x] `/expui/run/testUnknown.svg`; also: `/runConfigurations/testUnknown.svg`
- [x] `/expui/run/widget/restart.svg`
- [x] `/runConfigurations/compound.svg`; also: `/expui/runConfigurations/compound.svg`
- [x] `/runConfigurations/hidePassed.svg`
- [x] `/runConfigurations/ignoredTest.svg`; also: `/expui/runConfigurations/ignoredTest.svg`
- [x] `/runConfigurations/multiLaunch.svg`; also: `/rider/runConfigurations/multiRun.svg`, `/expui/runConfigurations/multiLaunch.svg`, `/rider/expui/runConfigurations/multiRun.svg`
- [x] `/runConfigurations/remote.svg`; also: `/expui/runConfigurations/applicationRemote.svg`
- [x] `/runConfigurations/remoteDebug.svg`; also: `/expui/runConfigurations/remoteDebug.svg`
- [x] `/runConfigurations/web_app.svg`; also: `/expui/runConfigurations/webApp.svg`
- [x] `/runConfigurations/wsl.svg`

## D17: Version control, diff and review (1 of 3)

- [x] `/diff/applyNotConflicts.svg`; also: `/expui/diff/applyNotConflicts.svg`
- [x] `/diff/applyNotConflictsLeft.svg`; also: `/expui/diff/applyNotConflictsLeft.svg`
- [x] `/diff/applyNotConflictsRight.svg`; also: `/expui/diff/applyNotConflictsRight.svg`
- [x] `/diff/arrow.svg` (12×12); sister: actions/selection/arrow
- [x] `/diff/arrowLeftDown.svg` (12×12)
- [x] `/diff/arrowLeftRight.svg`; also: `/expui/diff/arrowLeftRight.svg`
- [x] `/diff/compare3LeftMiddle.svg`; also: `/expui/diff/compare3LeftMiddle.svg`
- [x] `/diff/compare3LeftRight.svg`; also: `/expui/diff/compare3LeftRight.svg`
- [x] `/diff/compare3MiddleRight.svg`; also: `/expui/diff/compare3MiddleRight.svg`
- [x] `/diff/compare4LeftBottom.svg`; also: `/expui/diff/compare4LeftBottom.svg`
- [x] `/diff/compare4LeftMiddle.svg`; also: `/expui/diff/compare4LeftMiddle.svg`
- [x] `/diff/compare4LeftRight.svg`; also: `/expui/diff/compare4LeftRight.svg`
- [x] `/diff/compare4MiddleBottom.svg`; also: `/expui/diff/compare4MiddleBottom.svg`
- [x] `/diff/compare4MiddleRight.svg`; also: `/expui/diff/compare4MiddleRight.svg`
- [x] `/diff/compare4RightBottom.svg`; also: `/expui/diff/compare4RightBottom.svg`
- [x] `/diff/gutterCheckBox.svg` (12×12)
- [x] `/diff/gutterCheckBoxIndeterminate.svg` (12×12)
- [x] `/diff/gutterCheckBoxSelected.svg` (12×12)
- [x] `/diff/magicResolve.svg` (12×12)
- [x] `/diff/magicResolveToolbar.svg`; also: `/expui/diff/magicResolveToolbar.svg`
- [x] `/expui/diff/unified.svg`
- [x] `/icons/addEmoji.svg`; also: `/icons/expui/addEmoji.svg`
- [x] `/icons/addEmojiHovered.svg`
- [x] `/icons/AmendInline.svg`
- [x] `/icons/comment.svg`; also: `/icons/expui/comment.svg`, `/icons/review/commentUnresolved.svg`; sister: actions/comment/comment
- [x] `/icons/CommitInline.svg`
- [x] `/icons/Common.svg`

## D18: Version control, diff and review (2 of 3)

- [x] `/icons/conflictc.svg`
- [x] `/icons/conflictcp.svg`
- [x] `/icons/conflictct.svg`
- [x] `/icons/conflictctp.svg`
- [x] `/icons/conflictp.svg`
- [x] `/icons/conflictt.svg`
- [x] `/icons/conflicttp.svg`
- [x] `/icons/deleteHovered.svg`
- [x] `/icons/incoming.svg`
- [x] `/icons/incomingLayer.svg`
- [x] `/icons/incomingOutgoing.svg`
- [x] `/icons/incomingOutgoingLayer.svg`
- [x] `/icons/Integrated.svg`
- [x] `/icons/MarkAsMerged.svg`
- [x] `/icons/MarkAsNotMerged.svg`
- [x] `/icons/new/incomingUpdate.svg`
- [x] `/icons/new/outgoingPush.svg`
- [x] `/icons/new/resolveContinue.svg`
- [x] `/icons/new/skipCommit.svg`
- [x] `/icons/Notintegrated.svg`
- [x] `/icons/outgoing.svg`
- [x] `/icons/outgoingLayer.svg`
- [x] `/icons/previewDetailsLeft.svg`
- [x] `/icons/process/dots_1.svg`
- [x] `/icons/process/dots_2.svg`
- [x] `/icons/process/dots_3.svg`
- [x] `/icons/process/dots_4.svg`
- [x] `/icons/process/dots_5.svg`
- [x] `/icons/pullRequestClosed.svg`; also: `/icons/expui/pullRequestClosed.svg`
- [x] `/icons/pullRequestOpen.svg`; also: `/icons/expui/pullRequestOpen.svg`

## D19: Version control, diff and review (3 of 3)

- [x] `/icons/review/commentHovered.svg`
- [x] `/icons/review/commentReadMany.svg`
- [x] `/icons/review/commentUnread.svg`; also: `/icons/expui/review/commentUnread.svg`
- [x] `/icons/review/commentUnreadMany.svg`
- [x] `/icons/review/fileUnread.svg`; also: `/icons/expui/review/fileUnread.svg`
- [x] `/icons/review/nonMergeable.svg`
- [x] `/icons/send.svg`
- [x] `/icons/sendHovered.svg`
- [x] `/icons/signed.svg`
- [x] `/icons/UndoIntegrateToBranch.svg`
- [x] `/icons/verified.svg`
- [x] `/icons/worktree.svg`; also: `/icons/expui/worktree.svg`
- [x] `/org/jetbrains/plugins/github/issueClosed.svg`
- [x] `/org/jetbrains/plugins/github/issueOpened.svg`
- [x] `/org/jetbrains/plugins/github/localBranch.svg`
- [x] `/org/jetbrains/plugins/github/pullRequestMerged.svg`; also: `/org/jetbrains/plugins/github/expui/pullRequestMerged.svg`
- [x] `/org/jetbrains/plugins/github/review.svg`
- [x] `/org/jetbrains/plugins/github/reviewAccepted.svg`
- [x] `/org/jetbrains/plugins/github/reviewRejected.svg`
- [x] `/org/jetbrains/plugins/github/timeline.svg`
- [x] `/expui/vcs/abort.svg`
- [x] `/vcs/arrow_left.svg`; also: `/expui/vcs/arrowLeft.svg`
- [x] `/vcs/equal.svg`
- [x] `/vcs/fromVCSDialog.svg` (24×24)
- [x] `/vcs/ignore_file.svg`; also: `/expui/fileTypes/ignored.svg`
- [x] `/vcs/not_equal.svg`
- [x] `/vcs/patch_applied.svg`; also: `/expui/vcs/patchApplied.svg`
- [x] `/vcs/ShowUnversionedFiles.svg`; also: `/expui/vcs/showUnversionedFiles.svg`

## D20: File types and languages (1 of 2)

- [x] `/fileTypes/addAny.svg`; also: `/expui/fileTypes/addAny.svg`
- [x] `/fileTypes/as.svg`; also: `/expui/fileTypes/actionScript.svg`
- [x] `/fileTypes/aspectj.svg`; also: `/expui/fileTypes/aspectJ.svg`
- [x] `/fileTypes/contexts.svg`; also: `/expui/fileTypes/contexts.svg`
- [x] `/expui/fileTypes/cpp.svg`; also: `/icons/fileTypes/cpp.svg`, `/icons/expui/fileTypes/cpp.svg`
- [x] `/fileTypes/css.svg`; also: `/expui/fileTypes/css.svg`; sister: mime/css
- [x] `/expui/fileTypes/csv.svg`
- [x] `/fileTypes/custom.svg`
- [x] `/fileTypes/diagram.svg`; also: `/expui/fileTypes/diagram.svg`
- [x] `/expui/fileTypes/font.svg`
- [x] `/expui/fileTypes/gitignore.svg`
- [x] `/expui/fileTypes/groovy.svg`; also: `/icons/groovy/groovyFile.svg`, `/icons/groovy/groovy_16x16.svg`, `/icons/groovy/newui/groovy.svg`, `/icons/groovy/groovy_outsideSources.svg`
- [x] `/fileTypes/hprof.svg`; also: `/expui/fileTypes/hprof.svg`
- [x] `/fileTypes/htaccess.svg`
- [x] `/fileTypes/http.svg`; also: `/expui/fileTypes/http.svg`
- [x] `/fileTypes/i18n.svg`; also: `/expui/fileTypes/i18n.svg`
- [x] `/fileTypes/idl.svg`; also: `/expui/fileTypes/idl.svg`
- [x] `/fileTypes/java.svg`; also: `/expui/fileTypes/java.svg`, `/fileTypes/javaOutsideSource.svg`
- [x] `/fileTypes/jfr.svg`; also: `/expui/fileTypes/jfr.svg`
- [x] `/fileTypes/jsonSchema.svg`; also: `/expui/fileTypes/jsonSchema.svg`
- [x] `/fileTypes/jsp.svg`; also: `/expui/fileTypes/jsp.svg`
- [x] `/fileTypes/jspx.svg`; also: `/icons/fileTypes/jsx.svg`, `/expui/fileTypes/jspx.svg`, `/icons/expui/fileTypes/jsx.svg`
- [x] `/fileTypes/manifest.svg`; also: `/expui/fileTypes/manifest.svg`
- [x] `/fileTypes/microsoftWindows.svg`; also: `/rider/runConfigurations/uwp.svg`, `/expui/fileTypes/microsoftWindows.svg`, `/rider/expui/runConfigurations/uwp.svg`
- [x] `/expui/fileTypes/perl.svg`
- [x] `/fileTypes/regexp.svg`; also: `/expui/fileTypes/regexp.svg`
- [x] `/expui/fileTypes/rst.svg`

## D21: File types and languages (2 of 2)

- [x] `/expui/fileTypes/typeScript.svg`; also: `/icons/fileTypes/TypeScriptFile.svg`, `/icons/expui/fileTypes/typeScript.svg`
- [x] `/fileTypes/wsdlFile.svg`; also: `/expui/fileTypes/wsdl.svg`
- [x] `/fileTypes/xsdFile.svg`; also: `/expui/fileTypes/xsd.svg`
- [x] `/fileTypes/yaml.svg`; also: `/expui/fileTypes/yaml.svg`, `/images/intellij/python/community/impl/conda/common/expui/yaml.svg`
- [x] `/icons/fileTypes/asm.svg`; also: `/icons/expui/fileTypes/asm.svg`
- [x] `/icons/fileTypes/cassandraFileType.svg`; also: `/icons/expui/fileTypes/cassandraFileType.svg`
- [x] `/icons/fileTypes/cuh.svg`; also: `/icons/expui/fileTypes/cuh.svg`
- [x] `/icons/fileTypes/hiveFileType.svg`; also: `/icons/expui/fileTypes/hiveFileType.svg`
- [x] `/icons/fileTypes/jsHint.svg`; also: `/icons/expui/fileTypes/jsHint.svg`
- [x] `/icons/fileTypes/jsTestFile.svg`; also: `/icons/expui/fileTypes/jsTest.svg`
- [x] `/icons/expui/fileTypes/jsxTest.svg`; also: `/icons/fileTypes/jsx_test_file.svg`
- [x] `/icons/fileTypes/m.svg`; also: `/icons/expui/fileTypes/m.svg`
- [x] `/icons/fileTypes/redisFileType.svg`; also: `/icons/expui/fileTypes/redisFileType.svg`
- [x] `/icons/expui/fileTypes/tsTest.svg`; also: `/icons/fileTypes/TypeScriptTest.svg`
- [x] `/icons/fileTypes/TSX.svg`; also: `/icons/expui/fileTypes/tsx.svg`
- [x] `/icons/fileTypes/TsxTest.svg`; also: `/icons/expui/fileTypes/tsxTest.svg`
- [x] `/icons/go.svg`; also: `/language/go.svg`, `/icons/expui/go.svg`
- [x] `/icons/MarkdownPlugin.svg`; also: `/icons/expui/markdown.svg`, `/expui/fileTypes/markdown.svg`
- [x] `/icons/rustMod.svg`; also: `/language/rust.svg`, `/icons/rustFile.svg`, `/icons/rustMain.svg`, `/icons/expui/rustFile.svg`
- [x] `/icons/toml-file.svg`; also: `/icons/newui/toml.svg`, `/expui/fileTypes/toml.svg`
- [x] `/language/kotlin.svg`; also: `/org/jetbrains/kotlin/idea/icons/kotlin.svg`, `/org/jetbrains/kotlin/idea/icons/kotlin_file.svg`, `/org/jetbrains/kotlin/idea/icons/expui/kotlin.svg`, `/org/jetbrains/kotlin/idea/icons/kotlin_launch_configuration.svg`
- [x] `/language/php.svg`; also: `/expui/language/php.svg`
- [x] `/language/python.svg`; also: `/icons/com/jetbrains/python/parser/pythonFile.svg`, `/icons/com/jetbrains/python/parser/expui/python.svg`
- [x] `/language/ruby.svg`
- [x] `/language/scala.svg`; also: `/expui/language/scala.svg`

## D22: Code With Me

- [x] `/codeWithMe/cwmAccessDotOff.svg` (12×16)
- [x] `/codeWithMe/cwmAccessDotOn.svg` (12×16)
- [x] `/codeWithMe/cwmAccessOff.svg`
- [x] `/codeWithMe/cwmAccessOn.svg`
- [x] `/codeWithMe/cwmCamAvatarOff.svg` (11×11); also: `/expui/codeWithMe/cwmCamAvatarOff.svg`
- [x] `/codeWithMe/cwmCamAvatarOn.svg` (11×11); also: `/expui/codeWithMe/cwmCamAvatarOn.svg`
- [x] `/codeWithMe/cwmCamOff.svg`; also: `/expui/codeWithMe/cwmCamOff.svg`
- [x] `/codeWithMe/cwmCamOn.svg`; also: `/expui/codeWithMe/cwmCamOn.svg`
- [x] `/codeWithMe/cwmDisableCall.svg`; also: `/expui/codeWithMe/cwmDisableCall.svg`
- [x] `/codeWithMe/cwmFollow.svg`
- [x] `/codeWithMe/cwmFollowMe.svg`
- [x] `/codeWithMe/cwmForceFollowMe.svg`
- [x] `/codeWithMe/cwmFullSync.svg`
- [x] `/codeWithMe/cwmIconModificator.svg` (17×17); also: `/expui/codeWithMe/cwmIconModificator.svg`, `/expui/codeWithMe/cwmIconModificator@20x20.svg`
- [x] `/codeWithMe/cwmIconModificatorMenu.svg`; also: `/expui/codeWithMe/cwmIconModificatorMenu.svg`
- [x] `/codeWithMe/cwmInvite.svg`; also: `/expui/codeWithMe/cwmInvite.svg`
- [x] `/codeWithMe/cwmJoin.svg`
- [x] `/codeWithMe/cwmJump.svg`
- [x] `/codeWithMe/cwmKick.svg`
- [x] `/codeWithMe/cwmLeaveCall.svg`
- [x] `/codeWithMe/cwmMicAvatarOff.svg` (11×11); also: `/expui/codeWithMe/cwmMicAvatarOff.svg`
- [x] `/codeWithMe/cwmMicAvatarOn.svg` (11×11); also: `/expui/codeWithMe/cwmMicAvatarOn.svg`
- [x] `/codeWithMe/cwmMicOff.svg`; also: `/expui/codeWithMe/cwmMicOff.svg`
- [x] `/codeWithMe/cwmPermissionEdit.svg`; also: `/expui/codeWithMe/cwmPermissionEdit.svg`
- [x] `/codeWithMe/cwmPermissionFull.svg`; also: `/expui/codeWithMe/cwmPermissionFull.svg`
- [x] `/codeWithMe/cwmPermissionsDenied.svg`; also: `/expui/codeWithMe/cwmPermissionsDenied.svg`
- [x] `/codeWithMe/cwmPermissionsGranted.svg`; also: `/expui/codeWithMe/cwmPermissionsGranted.svg`
- [x] `/codeWithMe/cwmPermissionView.svg`; also: `/expui/codeWithMe/cwmPermissionView.svg`
- [x] `/codeWithMe/cwmScreenInBrowserOff.svg`; also: `/expui/codeWithMe/cwmScreenInBrowserOff.svg`
- [x] `/codeWithMe/cwmScreenInBrowserOn.svg`; also: `/expui/codeWithMe/cwmScreenInBrowserOn.svg`
- [x] `/codeWithMe/cwmScreenOff.svg`; also: `/expui/codeWithMe/cwmScreenOff.svg`
- [x] `/codeWithMe/cwmShared.svg`; also: `/expui/codeWithMe/cwmShare.svg`
- [x] `/expui/codeWithMe/cwmSharingAvatarOn.svg` (11×11)
- [x] `/codeWithMe/cwmVerified.svg` (14×14); also: `/expui/codeWithMe/cwmVerified.svg`
- [x] `/icons/collectionKey.svg`; also: `/icons/dataStructureKey.svg`, `/codeWithMe/cwmPermissions.svg`, `/icons/expui/collectionKey.svg`, `/icons/expui/dataStructureKey.svg`, `/expui/codeWithMe/cwmPermissions.svg`

## D23: Databases (1 of 4)

- [x] `/icons/access_method.svg`; also: `/icons/expui/accessMethod.svg`
- [x] `/icons/adapter_script.svg`; also: `/icons/expui/adapterScript.svg`
- [x] `/icons/add-hover.svg` (10×10)
- [x] `/icons/expui/assembly.svg`
- [x] `/icons/audioToAudioBlue.svg`
- [x] `/icons/body.svg`; also: `/icons/expui/body.svg`
- [x] `/icons/cellDownload.svg`
- [x] `/icons/checkConstraint.svg`; also: `/icons/expui/checkConstraint.svg`; sister: actions/table/check-constraint
- [x] `/icons/class_instance.svg`; also: `/icons/expui/classInstance.svg`
- [x] `/icons/expui/clearOutputs.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/clearOutputs.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/clearOutputs.svg`
- [x] `/icons/colBlueKey.svg`; also: `/icons/expui/columnBlueKey.svg`
- [x] `/icons/colBlueKeyDot.svg`; also: `/icons/expui/columnBlueKeyDot.svg`
- [x] `/icons/colBlueKeyDotIndex.svg`; also: `/icons/expui/columnBlueKeyDotIndex.svg`
- [x] `/icons/colBlueKeyIndex.svg`; also: `/icons/expui/columnBlueKeyIndex.svg`
- [x] `/icons/colDot.svg`; also: `/icons/expui/columnDot.svg`
- [x] `/icons/colDotIndex.svg`; also: `/icons/expui/columnDotIndex.svg`
- [x] `/icons/colGoldBlueKey.svg`; also: `/icons/expui/columnGoldBlueKey.svg`
- [x] `/icons/colGoldBlueKeyDot.svg`; also: `/icons/expui/columnGoldBlueKeyDot.svg`
- [x] `/icons/colGoldBlueKeyDotIndex.svg`; also: `/icons/expui/columnGoldBlueKeyDotIndex.svg`
- [x] `/icons/colGoldBlueKeyIndex.svg`; also: `/icons/expui/columnGoldBlueKeyIndex.svg`
- [x] `/icons/colGoldKey.svg`; also: `/icons/expui/columnGoldKey.svg`
- [x] `/icons/colGoldKeyDot.svg`; also: `/icons/expui/columnGoldKeyDot.svg`
- [x] `/icons/colGoldKeyDotIndex.svg`; also: `/icons/expui/columnGoldKeyDotIndex.svg`
- [x] `/icons/colGoldKeyIndex.svg`; also: `/icons/expui/columnGoldKeyIndex.svg`
- [x] `/icons/colGreyKey.svg`; also: `/icons/expui/columnGreyKey.svg`
- [x] `/icons/colIndex.svg`; also: `/icons/expui/columnIndex.svg`
- [x] `/icons/collection.svg`; also: `/icons/expui/collection.svg`
- [x] `/icons/collectionType.svg`; also: `/icons/expui/collectionType.svg`
- [x] `/icons/columnFilter.svg`; also: `/icons/expui/columnFilter.svg`
- [x] `/icons/connector.svg`; also: `/icons/expui/connector.svg`
- [x] `/icons/consoleShowPlan.svg`; also: `/icons/expui/consoleShowPlan.svg`
- [x] `/icons/databaseExternal.svg`; also: `/icons/expui/databaseExternal.svg`
- [x] `/icons/databaseLink.svg`; also: `/icons/foreign_server.svg`, `/icons/expui/databaseLink.svg`, `/icons/expui/foreignServer.svg`
- [x] `/icons/databaseObjGroup.svg`; also: `/icons/expui/databaseObjectsGroup.svg`
- [x] `/icons/dataFile.svg`; also: `/icons/expui/dataFile.svg`
- [x] `/icons/dataShare.svg`; also: `/icons/expui/dataShare.svg`
- [x] `/icons/dataStructure.svg`; also: `/icons/expui/dataStructure.svg`
- [x] `/icons/dbmsBlue.svg`
- [x] `/icons/expui/dbmsOutput.svg`
- [x] `/icons/ddlDataSourceOverlay.svg`; also: `/icons/expui/ddlDataSourceOverlay.svg`
- [x] `/icons/ddlDbms.svg`; also: `/icons/expui/ddlDbms.svg`

## D24: Databases (2 of 4)

- [x] `/icons/defaultConstraint.svg`; also: `/icons/expui/defaultConstraint.svg`
- [x] `/icons/driverBlue1.svg`
- [x] `/icons/driverBlue2.svg`
- [x] `/icons/driverBlue3.svg`
- [x] `/icons/driverBlue4.svg`
- [x] `/icons/driverGreen1.svg`
- [x] `/icons/driverGreen2.svg`
- [x] `/icons/driverGreen3.svg`
- [x] `/icons/driverGreen4.svg`
- [x] `/icons/driverPink1.svg`
- [x] `/icons/driverPink2.svg`
- [x] `/icons/driverPink3.svg`
- [x] `/icons/driverPink4.svg`
- [x] `/icons/driverRed1.svg`
- [x] `/icons/driverRed2.svg`
- [x] `/icons/driverRed3.svg`
- [x] `/icons/driverRed4.svg`
- [x] `/icons/editData.svg`; also: `/icons/expui/editData.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/importDataCell.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/importDataCell.svg`
- [x] `/icons/editorOutput.svg`; also: `/icons/expui/editorOutput.svg`
- [x] `/icons/extension.svg`; also: `/icons/expui/extension.svg`
- [x] `/icons/expui/externalSchema.svg`; also: `/icons/external_schema_object.svg`
- [x] `/icons/fileFormat.svg`; also: `/icons/expui/fileFormat.svg`
- [x] `/icons/expui/folderTemplate.svg`
- [x] `/icons/foreign_datawrapper.svg`; also: `/icons/expui/foreignDatawrapper.svg`
- [x] `/icons/foreign_table.svg`; also: `/icons/expui/foreignTable.svg`
- [x] `/icons/expui/foreignPartionTable.svg`
- [x] `/icons/functionExternal.svg`; also: `/icons/expui/functionExternal.svg`
- [x] `/icons/functionRun.svg`; also: `/icons/expui/functionRun.svg`
- [x] `/icons/funnel-gray.svg`; also: `/icons/funnel-hover.svg`, `/icons/funnel-selected.svg`, `/icons/expui/funnelRegular.svg`
- [x] `/icons/fx.svg`
- [x] `/icons/goldKeyAlt.svg`; also: `/icons/expui/greyKey.svg`
- [x] `/icons/expui/goToTable.svg`
- [x] `/icons/hashCluster.svg`; also: `/icons/expui/hashCluster.svg`
- [x] `/icons/hashTable.svg`; also: `/icons/expui/hashTable.svg`
- [x] `/icons/hashTableKey.svg`; also: `/icons/expui/hashTableKey.svg`
- [x] `/icons/index.svg`; also: `/icons/expui/index.svg`
- [x] `/icons/indexCluster.svg`; also: `/icons/expui/indexCluster.svg`
- [x] `/icons/indexFun.svg`; also: `/icons/expui/indexFun.svg`
- [x] `/icons/indexUnique.svg`; also: `/icons/expui/indexUnique.svg`
- [x] `/icons/indexUniqueFun.svg`; also: `/icons/expui/indexFunUnique.svg`
- [x] `/icons/jsonDocument.svg`; also: `/icons/expui/jsonDocument.svg`
- [x] `/icons/jsonDocumentKey.svg`; also: `/icons/expui/jsonDocumentKey.svg`
- [x] `/icons/level1.svg` (12×16)

## D25: Databases (3 of 4)

- [x] `/icons/level1_declared.svg`; also: `/icons/expui/levelOneDeclared.svg`
- [x] `/icons/level1_details.svg`; also: `/icons/expui/levelOneDetails.svg`
- [x] `/icons/level1_inherited.svg`; also: `/icons/expui/levelOneInherited.svg`
- [x] `/icons/level2.svg` (12×16)
- [x] `/icons/level2_declared.svg`; also: `/icons/expui/levelTwoDeclared.svg`
- [x] `/icons/level2_details.svg`; also: `/icons/expui/levelTwoDetails.svg`
- [x] `/icons/level2_inherited.svg`; also: `/icons/expui/levelTwoInherited.svg`
- [x] `/icons/level3.svg` (12×16)
- [x] `/icons/level3_declared.svg`; also: `/icons/expui/levelThreeDeclared.svg`
- [x] `/icons/level3_details.svg`; also: `/icons/expui/levelThreeDetails.svg`
- [x] `/icons/level3_inherited.svg`; also: `/icons/expui/levelThreeInherited.svg`
- [x] `/icons/levelAuto.svg`; also: `/icons/expui/levelAuto.svg`
- [x] `/icons/levelAutoInherited.svg`; also: `/icons/expui/levelAutoInherited.svg`
- [x] `/icons/levelZeroDetails.svg`
- [x] `/icons/listKey.svg`; also: `/icons/expui/listKey.svg`
- [x] `/icons/locked.svg` **[overlay]**; also: `/icons/expui/locked.svg`
- [x] `/icons/lockUltimate.svg`; also: `/icons/expui/lockUltimate.svg`
- [x] `/icons/expui/logOverlap.svg`
- [x] `/icons/macro.svg`; also: `/icons/expui/macro.svg`
- [x] `/icons/manageDataSources.svg`; also: `/icons/expui/manageDataSources.svg`
- [x] `/icons/materializedLog.svg`; also: `/icons/expui/materializedLog.svg`
- [x] `/icons/materializedView.svg`; also: `/icons/expui/materializedView.svg`
- [x] `/icons/mongoFieldGoldKey.svg`; also: `/icons/expui/mongoFieldGoldKey.svg`
- [x] `/icons/expui/objectTypeAttribute.svg`
- [x] `/icons/operator.svg`; also: `/icons/expui/operator.svg`
- [x] `/icons/operatorClass.svg`; also: `/icons/expui/operatorClass.svg`
- [x] `/icons/operatorFamily.svg`; also: `/icons/expui/operatorFamily.svg`
- [x] `/icons/expui/partionTable.svg`
- [x] `/icons/partition.svg`; also: `/icons/expui/partition.svg`
- [x] `/icons/expui/postgresCast.svg`
- [x] `/icons/previewChanges.svg`; also: `/icons/expui/previewChanges.svg`
- [x] `/icons/procedure.svg`; also: `/icons/expui/procedure.svg`, `/icons/codeAssistantPropertyOptional.svg`, `/icons/expui/codeAssistantPropertyOptional.svg`
- [x] `/icons/procedureRun.svg`; also: `/icons/expui/procedureRun.svg`
- [x] `/icons/procGroup.svg`; also: `/icons/expui/procedureGroup.svg`
- [x] `/icons/projection.svg`; also: `/icons/expui/projection.svg`
- [x] `/icons/refreshMaterializedView.svg`; also: `/icons/expui/refreshMaterializedView.svg`
- [x] `/icons/remoteChanges.svg`; also: `/icons/expui/cloudService.svg`, `/icons/expui/remoteChanges.svg`
- [x] `/icons/role.svg`; also: `/icons/expui/role.svg`, `/icons/newui/role.svg`
- [x] `/icons/expui/roleWarehouseSwitcher.svg`
- [x] `/icons/routine.svg`; also: `/icons/expui/routine.svg`
- [x] `/icons/runDatabaseScript.svg`; also: `/icons/expui/runDatabaseScript.svg`
- [x] `/icons/runHistoryBlue.svg`

## D26: Databases (4 of 4)

- [x] `/icons/scheduledEvent.svg`; also: `/icons/expui/scheduledEvent.svg`
- [x] `/icons/scripting_script.svg`; also: `/icons/expui/scriptingScript.svg`
- [x] `/icons/sequence.svg`; also: `/icons/expui/sequence.svg`
- [x] `/icons/serverObjGroup.svg`; also: `/icons/expui/serverObjectsGroup.svg`
- [x] `/icons/setKey.svg`; also: `/icons/expui/setKey.svg`
- [x] `/icons/shieldBlue.svg`
- [x] `/icons/singleRecordView.svg`; also: `/icons/expui/singleRecordView.svg`
- [x] `/icons/sortedSet.svg`; also: `/icons/expui/sortedSet.svg`
- [x] `/icons/sortedSetKey.svg`; also: `/icons/expui/sortedSetKey.svg`
- [x] `/icons/sortHistory.svg`; also: `/icons/expui/sortHistory.svg`
- [x] `/icons/sqlDmlStatement.svg`; also: `/icons/expui/SQLDMLStatement.svg`
- [x] `/icons/expui/sqlFolder.svg`
- [x] `/icons/sqlGroupByType.svg`; also: `/icons/expui/SQLGroupByType.svg`
- [x] `/icons/sqlOtherStatement.svg`; also: `/icons/expui/SQLOtherStatement.svg`
- [x] `/icons/expui/sqlScript.svg`
- [x] `/icons/sqlSelectStatement.svg`; also: `/icons/expui/SQLSelectStatement.svg`
- [x] `/icons/statisticsPanel.svg`; also: `/icons/expui/statisticsPanel.svg`
- [x] `/icons/stream.svg`; also: `/icons/expui/stream.svg`
- [x] `/icons/streamKey.svg`; also: `/icons/expui/streamKey.svg`
- [x] `/icons/string.svg`; also: `/icons/expui/string.svg`, `/icons/editor_actions/leftAlign.svg`, `/icons/expui/editorActions/leftAlign.svg`
- [x] `/icons/stringKey.svg`; also: `/icons/expui/stringKey.svg`
- [x] `/icons/submitDB.svg`; also: `/icons/expui/submitDB.svg`
- [x] `/icons/suspendScaled.svg`
- [x] `/icons/tableHeatmap.svg`; also: `/icons/expui/tableHeatmap.svg`
- [x] `/icons/tableMapping.svg`; also: `/icons/expui/tableMapping.svg`
- [x] `/icons/tablespace.svg`; also: `/icons/expui/tablespace.svg`
- [x] `/icons/textAutoGenerate.svg`; also: `/icons/expui/textAutoGenerate.svg`
- [x] `/icons/toolWindowConsole.svg` (13×13); also: `/icons/expui/toolWindowConsole.svg`, `/icons/expui/toolWindowConsole@20x20.svg`
- [x] `/icons/expui/toolWindowDatabaseOutput.svg`; also: `/icons/expui/toolWindowDatabaseOutput@20x20.svg`
- [x] `/icons/toolWindowFiles.svg` (13×13)
- [x] `/icons/toolWindowSQLGenerator.svg` (13×13); also: `/icons/expui/toolWindowSQLGenerator.svg`, `/icons/expui/toolWindowSQLGenerator@20x20.svg`
- [x] `/icons/trigger.svg`; also: `/icons/expui/trigger.svg`
- [x] `/icons/udf_script.svg`; also: `/icons/expui/UDFScript.svg`
- [x] `/icons/unspecifiedCluster.svg`; also: `/icons/expui/unspecifiedCluster.svg`
- [x] `/icons/user_mapping.svg`; also: `/icons/expui/userMapping.svg`
- [x] `/icons/userDriver.svg`; also: `/icons/expui/userDriver.svg`
- [x] `/icons/viewParameters.svg`; also: `/icons/expui/viewParameters.svg`
- [x] `/icons/virtualColumn.svg`; also: `/icons/expui/virtualColumn.svg`
- [x] `/icons/virtualForeignKey.svg`; also: `/icons/expui/virtualForeignKey.svg`
- [x] `/icons/virtualView.svg`; also: `/icons/expui/virtualView.svg`
- [x] `/icons/warehouse.svg`

## D27: Terminal, web, markup and built-in tools (1 of 5)

- [x] `/com/intellij/ws/rest/client/icons/http_requests_filetype.svg`; also: `/com/intellij/ws/rest/client/icons/expui/httpRequestsFiletype.svg`
- [x] `/com/intellij/ws/rest/client/icons/http_requests_run_configuration.svg`; also: `/com/intellij/ws/rest/client/icons/expui/httpRequestsRunConfiguration.svg`
- [x] `/com/intellij/ws/rest/client/icons/request.svg`
- [x] `/icons.css/custom_property.svg`; also: `/icons/css/custom_property.svg`
- [x] `/icons.css/pseudo-class.svg`; also: `/icons/css/pseudo-class.svg`
- [x] `/icons.css/pseudo-element.svg`; also: `/icons/css/pseudo-element.svg`
- [x] `/icons/addNote.svg`; also: `/icons/expui/addNote.svg`
- [x] `/icons/association_small.svg`
- [x] `/icons/baseline-high.svg` (20×16)
- [x] `/icons/baseline-low.svg` (20×16)
- [x] `/icons/baseline-none.svg` (20×16)
- [x] `/icons/bug.svg`
- [x] `/icons/categories/Activities.svg` (20×22); also: `/org/jetbrains/plugins/emojipicker/icons/categories/Activities.svg`; sister: actions/system/activities
- [x] `/icons/categories/AnimalsAndNature.svg` (22×20); also: `/org/jetbrains/plugins/emojipicker/icons/categories/AnimalsAndNature.svg`
- [x] `/icons/categories/Flags.svg` (18×19); also: `/org/jetbrains/plugins/emojipicker/icons/categories/Flags.svg`
- [x] `/icons/categories/FoodAndDrink.svg` (20×20); also: `/org/jetbrains/plugins/emojipicker/icons/categories/FoodAndDrink.svg`
- [x] `/icons/categories/Objects.svg` (20×18); also: `/org/jetbrains/plugins/emojipicker/icons/categories/Objects.svg`
- [x] `/icons/categories/RecentlyUsed.svg` (20×20); also: `/org/jetbrains/plugins/emojipicker/icons/categories/RecentlyUsed.svg`
- [x] `/icons/categories/SmileysAndPeople.svg` (20×20); also: `/org/jetbrains/plugins/emojipicker/icons/categories/SmileysAndPeople.svg`
- [x] `/icons/categories/Symbols.svg` (20×18); also: `/org/jetbrains/plugins/emojipicker/icons/categories/Symbols.svg`
- [x] `/icons/categories/TravelAndPlaces.svg` (20×20); also: `/org/jetbrains/plugins/emojipicker/icons/categories/TravelAndPlaces.svg`
- [x] `/icons/chart/chart.svg`; also: `/icons/statisticsEventLog.svg`, `/icons/statisticsEventLog@20x20.svg`
- [x] `/icons/chart/chartArea.svg`
- [x] `/icons/chart/chartAreaRange.svg`
- [x] `/icons/chart/chartBar.svg`
- [x] `/icons/chart/chartBubble.svg`
- [x] `/icons/chart/chartHistogram.svg`
- [x] `/icons/chart/chartLine.svg`
- [x] `/icons/chart/chartPie.svg`
- [x] `/icons/chart/chartScatter.svg`
- [x] `/icons/chart/chartStock.svg`
- [x] `/icons/columns/numeric.svg`
- [x] `/icons/command.svg`
- [x] `/icons/connectActive.svg`

## D28: Terminal, web, markup and built-in tools (2 of 5)

- [x] `/icons/connectPassive.svg`
- [x] `/icons/critical.svg`; also: `/icons/severityError.svg`; sister: emblems/critical
- [x] `/icons/custom_media.svg`
- [x] `/icons/custom_selectors.svg`
- [x] `/icons/dependencies.svg`; also: `/icons/expui/dependencies.svg`
- [x] `/icons/dimensionDesktop.svg`
- [x] `/icons/dimensionFill.svg`
- [x] `/icons/dimensionPhone.svg`
- [x] `/icons/dimensionRotate.svg`
- [x] `/icons/dimensionTablet.svg`
- [x] `/icons/disconnectedSerial.svg`
- [x] `/icons/edgemode.svg`; also: `/icons/expui/edgeMod.svg`
- [x] `/icons/editor_actions/addColumnLeft.svg`; also: `/icons/expui/editorActions/addColumnLeft.svg`
- [x] `/icons/editor_actions/addColumnRight.svg`; also: `/icons/expui/editorActions/addColumnRight.svg`
- [x] `/icons/editor_actions/addRowAbove.svg`; also: `/icons/expui/editorActions/addRowAbove.svg`
- [x] `/icons/editor_actions/addRowBelow.svg`; also: `/icons/expui/editorActions/addRowBelow.svg`
- [x] `/icons/editor_actions/Bold.svg`; also: `/icons/expui/editorActions/bold.svg`; sister: actions/text/bold
- [x] `/icons/editor_actions/bulletList.svg`; also: `/icons/expui/editorActions/bulletList.svg`
- [x] `/icons/editor_actions/centerAlign.svg`; also: `/icons/expui/editorActions/centerAlign.svg`
- [x] `/icons/editor_actions/checkmarkList.svg`; also: `/icons/expui/editorActions/checkmarkList.svg`
- [x] `/icons/editor_actions/Code_span.svg`; also: `/icons/expui/editorActions/codeSpan.svg`
- [x] `/icons/editor_actions/Header_level_down.svg`; also: `/icons/expui/editorActions/headerLevelDown.svg`
- [x] `/icons/editor_actions/Header_level_up.svg`; also: `/icons/expui/editorActions/headerLevelUp.svg`
- [x] `/icons/editor_actions/Italic.svg`; also: `/icons/expui/editorActions/italic.svg`; sister: actions/text/italic
- [x] `/icons/editor_actions/Link.svg`; also: `/icons/expui/editorActions/link.svg`; sister: actions/network/link
- [x] `/icons/editor_actions/numberedList.svg`; also: `/icons/expui/editorActions/numberedList.svg`
- [x] `/icons/editor_actions/rightAlign.svg`; also: `/icons/expui/editorActions/rightAlign.svg`
- [x] `/icons/editor_actions/Strike_through.svg`; also: `/icons/expui/editorActions/strikeThrough.svg`
- [x] `/icons/elements/openBlock.svg`; also: `/icons/expui/elements/openBlock.svg`
- [x] `/icons/elements/openInverse.svg`; also: `/icons/expui/elements/openInverse.svg`
- [x] `/icons/elements/openMustache.svg`; also: `/icons/expui/elements/openMustache.svg`
- [x] `/icons/elements/openPartial.svg`; also: `/icons/expui/elements/openPartial.svg`
- [x] `/icons/elements/openUnescaped.svg`; also: `/icons/expui/elements/openUnescaped.svg`
- [x] `/icons/endpoint.svg`
- [x] `/icons/endpointGutter.svg` (12×12)
- [x] `/icons/entity.svg`; sister: actions/uml/entity
- [x] `/icons/exception.svg`; sister: actions/uml/exception
- [x] `/icons/freemarker-icon.svg`; also: `/icons/expui/freemarker.svg`
- [x] `/icons/goToDeclaration.svg` (12×12)

## D29: Terminal, web, markup and built-in tools (3 of 5)

- [x] `/icons/goToImplementation.svg` (12×12)
- [x] `/icons/Grazie.svg`; same name: `/icons/stroke/Grazie.svg`
- [x] `/icons/GrazieCloudProcessing.svg`; same name: `/icons/stroke/GrazieCloudProcessing.svg`
- [x] `/icons/handlebars_icon.svg`; also: `/icons/expui/handlebars.svg`
- [x] `/icons/hexSerial.svg`
- [x] `/icons/high.svg`; also: `/icons/severityWarning.svg`
- [x] `/icons/ideBrowser.svg`
- [x] `/icons/imageGutter.svg` (12×12)
- [x] `/icons/ini_list_of_directives.svg`
- [x] `/icons/innerclass.svg`; also: `/icons/expui/innerClass.svg`
- [x] `/icons/inspectionKts/errorOutdated.svg`
- [x] `/icons/inspectionKts/ok.svg`; also: `/tips/images/app.expui.general.inspections.inspectionsOK.svg`
- [x] `/icons/inspectionKts/okOutdated.svg`
- [x] `/icons/invalid.svg` (14×14)
- [x] `/icons/jade.svg`
- [x] `/icons/less.svg`; also: `/icons/expui/less.svg`
- [x] `/icons/linkedProject.svg`
- [x] `/icons/linux_16.svg`; also: `/org/jetbrains/kotlin/idea/icons/wizard/linux.svg`, `/org/jetbrains/kotlin/idea/icons/expui/wizard/linux.svg`
- [x] `/icons/loggedUser.svg`
- [x] `/icons/low.svg`
- [x] `/icons/markdown/extensions/github/alerts/alert-caution.svg`
- [x] `/icons/markdown/extensions/github/alerts/alert-important.svg`
- [x] `/icons/markdown/extensions/github/alerts/alert-note.svg`
- [x] `/icons/markdown/extensions/github/alerts/alert-tip.svg`
- [x] `/icons/markdown/extensions/github/alerts/alert-warning.svg`
- [x] `/icons/MermaidFileType.svg`
- [x] `/icons/mixin.svg`; also: `/org/jetbrains/plugins/sass/mixin.svg`
- [x] `/icons/moderate.svg`; also: `/icons/severityNote.svg`
- [x] `/icons/newui/protoFile.svg`
- [x] `/icons/newui/protoMessage.svg`
- [x] `/icons/node.svg`; also: `/icons/newui/node.svg`; sister: actions/object/node
- [x] `/icons/notLinkedProject.svg`
- [x] `/icons/notLoggedUser.svg`
- [x] `/icons/openapiDiff.svg`
- [x] `/icons/option.svg`
- [x] `/icons/other.svg`
- [x] `/icons/otherFile.svg`
- [x] `/icons/overrideProperty.svg` (14×14)

## D30: Terminal, web, markup and built-in tools (4 of 5)

- [x] `/icons/partiallyOverridden.svg` (12×12)
- [x] `/icons/partiallyOverriding.svg` (12×12)
- [x] `/icons/postcss.svg`
- [x] `/icons/property.svg`; same name: `/icons.css/property.svg`, `/icons/css/property.svg`
- [x] `/icons/proposalDown.svg`; also: `/icons/expui/proposalDown.svg`
- [x] `/icons/proposalUp.svg`; also: `/icons/expui/proposalUp.svg`
- [x] `/icons/pug.svg`
- [x] `/icons/relevantProposal.svg`; also: `/icons/expui/relevantProposal.svg`
- [x] `/icons/remoteDevelopment.svg`; same name: `/icons/remoteDevelopment_20.svg`
- [x] `/icons/sarif.svg`; also: `/icons/newui/sarif.svg`
- [x] `/icons/savedContext.svg`
- [x] `/icons/searchInBlock.svg`
- [x] `/icons/severity-empty/highall_tree_outline.svg` (16×17); also: `/icons/expui/severity-empty/highAllTreeOutline.svg`
- [x] `/icons/severity-empty/lowall_tree_outline.svg` (16×17); also: `/icons/expui/severity-empty/lowAllTreeOutline.svg`
- [x] `/icons/severity-empty/medall_tree_outline.svg` (16×17); also: `/icons/expui/severity-empty/mediumAllTreeOutline.svg`
- [x] `/icons/expui/severity-empty/safeAllTreeOutline.svg`
- [x] `/icons/expui/severity-empty/uncheckedAllTreeOutline.svg`
- [x] `/icons/severity/highall.svg` (23×23); also: `/icons/expui/severity/highAll.svg`
- [x] `/icons/severity/highall_tree.svg`; also: `/icons/expui/severity/highAllTree.svg`
- [x] `/icons/severity/lowall.svg` (23×23); also: `/icons/expui/severity/lowAll.svg`
- [x] `/icons/severity/lowall_tree.svg`; also: `/icons/expui/severity/lowAllTree.svg`
- [x] `/icons/severity/medall.svg` (23×23); also: `/icons/expui/severity/mediumAll.svg`
- [x] `/icons/severity/medall_tree.svg`; also: `/icons/expui/severity/mediumAllTree.svg`
- [x] `/icons/expui/severity/safeAll.svg` (24×24)
- [x] `/icons/expui/severity/safeAllTree.svg`
- [x] `/icons/expui/severity/uncheckedAll.svg` (24×24)
- [x] `/icons/expui/severity/uncheckedAllTree.svg`
- [x] `/icons/sharp.svg` (14×14)
- [x] `/icons/startTimer.svg`; also: `/icons/expui/startTimer.svg`
- [x] `/icons/expui/status/issuesFound.svg`
- [x] `/icons/expui/status/noIssuesFound.svg`
- [x] `/icons/stopTimer.svg`; also: `/icons/expui/stopTimer.svg`
- [x] `/icons/stroke/GrazieCloudError.svg`
- [x] `/icons/styleError.svg`
- [x] `/icons/StyleSuggestion.svg`; also: `/icons/styleSuggestion.svg`
- [x] `/icons/styleWarning.svg`

## D31: Terminal, web, markup and built-in tools (5 of 5)

- [x] `/icons/tailwindClass.svg`
- [x] `/icons/tailwindDirective.svg`
- [x] `/icons/template.svg`
- [x] `/icons/toolwindow.svg`; also: `/icons/toolwindow@20x20.svg`; same name: `/icons.css/toolwindow.svg`, `/icons/css/toolwindow.svg`
- [x] `/icons/velocity.svg`; also: `/icons/newui/velocity.svg`
- [x] `/icons/xmlProperties.svg`
- [x] `/icons/xpath.svg`; also: `/icons/expui/xpath.svg`
- [x] `/icons/xslt-filetype-overlay.svg`
- [x] `/icons/xslt.svg`
- [x] `/images/adm-abstract.svg` (24×24)
- [x] `/images/adm-bug.svg` (24×24)
- [x] `/images/adm-danger.svg` (24×24)
- [x] `/images/adm-example.svg`
- [x] `/images/adm-fail.svg` (24×24)
- [x] `/images/adm-faq.svg` (24×24)
- [x] `/images/adm-info.svg` (24×24)
- [x] `/images/adm-note.svg` (24×24)
- [x] `/images/adm-quote.svg` (24×24)
- [x] `/images/adm-success.svg` (24×24)
- [x] `/images/adm-tip.svg` (24×24)
- [x] `/images/adm-warning.svg` (24×24)
- [x] `/images/changePermissions.svg`
- [x] `/images/fileTransfer.svg`; also: `/images/expui/fileTransfer.svg`
- [x] `/images/ftp.svg`; also: `/images/expui/ftp.svg`
- [x] `/images/ftps.svg`; also: `/images/expui/ftps.svg`
- [x] `/images/local.svg`; also: `/images/expui/local.svg`
- [x] `/images/mounted.svg`; also: `/images/expui/mounted.svg`; sister: actions/devices/mounted
- [x] `/images/sftp.svg`; also: `/images/expui/sftp.svg`
- [x] `/images/webdav.svg`; also: `/images/expui/webdav.svg`
- [x] `/img/pluginIcon.svg`
- [x] `/org/intellij/images/icons/normalizeImage.svg`
- [x] `/org/intellij/images/icons/rotate.svg`
- [x] `/org/intellij/images/icons/ThumbnailToolWindow.svg` (13×13)
- [x] `/org/jetbrains/plugins/sass/sass.svg`; also: `/org/jetbrains/plugins/sass/expui/sass.svg`

## D32: AI Assistant and Air (1 of 5)

- [x] `/icons/acp.svg`
- [x] `/icons/addProject.svg`
- [x] `/icons/addToGit.svg`
- [x] `/icons/addToQueueButtonAccent.svg`
- [x] `/icons/addToQueueButtonDisabled.svg`
- [x] `/icons/addToQueueMenuItem.svg`
- [x] `/icons/agent.svg`
- [x] `/icons/agentSetup/agentSetup.svg`
- [x] `/icons/aiAssistantBlocked.svg`
- [x] `/icons/expui/applyCode.svg`
- [x] `/icons/assistantResponse.svg`
- [x] `/icons/attachSchema.svg`
- [x] `/icons/branch.svg`; sister: actions/code/branch
- [x] `/icons/bypassPermissionsWarning.svg`
- [x] `/icons/chatToolWindowClosed.svg` (20×20)
- [x] `/icons/chatToolWindowOpened.svg` (20×20)
- [x] `/icons/chevronAccent.svg`
- [x] `/icons/chevronDisabled.svg`
- [x] `/icons/cloud.svg`; sister: network/cloud
- [x] `/icons/codeNoteComment.svg`
- [x] `/icons/contextCompaction.svg`
- [x] `/icons/dataWrangler.svg`
- [x] `/icons/desktop_mac.svg`
- [x] `/icons/desktop_windows.svg`
- [x] `/icons/expui/dismiss.svg`; same name: `/resharper/AIChat/Dismiss12.svg`
- [x] `/icons/doneState.svg` (20×20)
- [x] `/icons/ecoMode.svg`
- [x] `/icons/embeds/audio.svg`
- [x] `/icons/embeds/csv.svg`
- [x] `/icons/embeds/video.svg`
- [x] `/icons/featureDocs.svg`; also: `/icons/login/featureDocs.svg`, `/icons/expui/login/featureDocs.svg`
- [x] `/icons/fixQueryProblems.svg`
- [x] `/icons/folders/folderDimmed.svg`
- [x] `/icons/folders/folderOpenedDimmed.svg`

## D33: AI Assistant and Air (2 of 5)

- [x] `/icons/full-line.svg`; also: `/icons/status-bar/full-line.svg`, `/icons/status-bar/next-edit.svg`
- [x] `/icons/generateCommitMessage.svg`
- [x] `/icons/goal.svg`
- [x] `/icons/grazie.svg`
- [x] `/icons/imageMarkupArrow.svg`
- [x] `/icons/imageMarkupBlur.svg`
- [x] `/icons/imageMarkupBox.svg`
- [x] `/icons/imageMarkupCrop.svg`
- [x] `/icons/imageMarkupText.svg`
- [x] `/icons/imageMarkupTextSizeLarge.svg`
- [x] `/icons/imageMarkupTextSizeMedium.svg`
- [x] `/icons/imageMarkupTextSizeSmall.svg`
- [x] `/icons/imageMarkupTextStyleOutline.svg`
- [x] `/icons/imageMarkupTextStylePlain.svg`
- [x] `/icons/imageMarkupTextStyleSemiTransparent.svg`
- [x] `/icons/imageMarkupTextStyleSolid.svg`
- [x] `/icons/layout/layoutEditorTabs.svg`
- [x] `/icons/layout/layoutSeparateToolWindow.svg`
- [x] `/icons/layout/layoutSingleToolWindow.svg`
- [x] `/icons/login/featureAnswer.svg`; also: `/icons/expui/login/featureAnswer.svg`
- [x] `/icons/login/featureCodeBlock.svg`; also: `/icons/expui/login/featureCodeBlock.svg`
- [x] `/icons/login/featureComment.svg`; also: `/icons/expui/login/featureComment.svg`
- [x] `/icons/login/featureCommit.svg`; also: `/icons/expui/login/featureCommit.svg`
- [x] `/icons/login/featureContext.svg`; also: `/icons/expui/login/featureContext.svg`
- [x] `/icons/lookup/red-code.svg`
- [x] `/icons/lookup/regular.svg`
- [x] `/icons/markUnread.svg`
- [x] `/icons/mobile/androidDevice.svg`
- [x] `/icons/mobile/iPhoneDevice.svg`
- [x] `/icons/mobile/remoteControlConnected.svg` (20×16)
- [x] `/icons/mobile/remoteControlLost.svg`
- [x] `/icons/mobile/remoteControlOff.svg`
- [x] `/icons/openInNewSession.svg`
- [x] `/icons/openInWeb.svg`

## D34: AI Assistant and Air (3 of 5)

- [x] `/icons/plan.svg`
- [x] `/icons/previous/aiAssistantDisabled.svg`; also: `/icons/expui/previous/aiAssistantDisabled.svg`
- [x] `/icons/previous/LogoToolbar.svg`; also: `/icons/rebranding/LogoToolbar.svg`, `/icons/expui/previous/LogoToolbar.svg`, `/icons/expui/rebranding/LogoToolbar.svg`
- [x] `/icons/queue/dragHandle.svg`
- [x] `/icons/queue/newChat.svg`
- [x] `/icons/queue/sendNow.svg`
- [x] `/icons/rebranding/Logo16.svg`; also: `/icons/expui/rebranding/Logo16.svg`, `/icons/rebranding/LogoToolWindow.svg`, `/icons/expui/rebranding/LogoToolWindow.svg`, `/icons/expui/rebranding/LogoToolWindow@20x20.svg`
- [x] `/icons/rebranding/Logo16Colored.svg`; also: `/icons/expui/rebranding/Logo16Colored.svg`
- [x] `/icons/rebranding/Logo16Disabled.svg`; also: `/icons/expui/rebranding/Logo16Disabled.svg`
- [x] `/icons/screenCapture.svg`
- [x] `/icons/sendButton.svg`
- [x] `/icons/sendButtonAccent.svg`
- [x] `/icons/sendButtonDisabled.svg`
- [x] `/icons/sendNowMenuItem.svg`
- [x] `/icons/skills.svg`
- [x] `/icons/statisticsEventLogExternal.svg`
- [x] `/icons/threadStatusArchived.svg`
- [x] `/icons/threadStatusDone.svg`
- [x] `/icons/threadStatusInputRequired.svg`
- [x] `/icons/threadStatusTypingStatic.svg`
- [x] `/icons/threadStatusWaiting.svg`
- [x] `/icons/todoItem.svg`
- [x] `/icons/typingDots.svg`
- [x] `/icons/expui/unattachedNotes.svg`
- [x] `/icons/unpinChatTab.svg`
- [x] `/icons/usageGauge.svg`
- [x] `/icons/voiceConfirm.svg`
- [x] `/icons/voiceDiscard.svg`
- [x] `/icons/workflow.svg`
- [x] `/images/nes/Dislike.svg`
- [x] `/images/nes/DislikeSelected.svg`
- [x] `/images/nes/Like.svg`
- [x] `/images/nes/LikeSelected.svg`
- [x] `/resharper/AIChat/AddHeaderDropdown16.svg`
- [x] `/resharper/AIChat/AddOther16.svg`
- [x] `/resharper/AIChat/AIColorHoverIcons12.svg` (12×12)
- [x] `/resharper/AIChat/AIColorPressedIcons12.svg` (12×12); same name: `/resharper/AIChat/AIColorPressedIcons16.svg`
- [x] `/resharper/AIChat/AIColorRestIcons12.svg` (12×12)

## D35: AI Assistant and Air (4 of 5)

- [x] `/resharper/AIChat/AIMessagesDisliked16.svg`
- [x] `/resharper/AIChat/AIMessagesLiked16.svg`
- [x] `/resharper/AIChat/AIWelcome72.svg`
- [x] `/resharper/AIChat/AskAIChevronLeftDisabled.svg` (24×24)
- [x] `/resharper/AIChat/AskAIChevronLeftEnabled.svg` (24×24)
- [x] `/resharper/AIChat/AskAIChevronRightDisabled.svg` (24×24)
- [x] `/resharper/AIChat/AskAIChevronRightEnabled.svg` (24×24)
- [x] `/resharper/AIChat/AskAIClose.svg` (24×24)
- [x] `/resharper/AIChat/AskAILoader.svg`
- [x] `/resharper/AIChat/AskAIRegenerateDisabled.svg` (24×24)
- [x] `/resharper/AIChat/AskAIRegenerateEnabled.svg` (24×24)
- [x] `/resharper/AIChat/AttachUserMessages16.svg`
- [x] `/resharper/AIChat/BottomInput24.svg`
- [x] `/resharper/AIChat/BraveMode.svg`; also: `/resharper/expui/AIChat/BraveMode.svg`
- [x] `/resharper/AIChat/CancelFull16.svg`
- [x] `/resharper/AIChat/CancelHeaderSearch20.svg`
- [x] `/resharper/AIChat/CheckmarkHoverIcons12.svg` (12×12)
- [x] `/resharper/AIChat/CheckmarkOther16.svg`
- [x] `/resharper/AIChat/CheckmarkPressedIcons12.svg` (12×12)
- [x] `/resharper/AIChat/CheckmarkRestIcons12.svg` (12×12)
- [x] `/resharper/AIChat/ChevronDownHeaderSearch20.svg`
- [x] `/resharper/AIChat/ChevroneDownPrompts12.svg` (12×12)
- [x] `/resharper/AIChat/ChevroneUpPrompts12.svg` (12×12)
- [x] `/resharper/AIChat/ChevronUpHeaderSearch20.svg`
- [x] `/resharper/AIChat/CodeInput24.svg`
- [x] `/resharper/AIChat/CopyAIMessages16.svg`; also: `/resharper/AIChat/CopyDropdownMenu16.svg`, `/resharper/AIChat/CopyUserMessages16.svg`, `/resharper/AIChat/CopyHeaderDropdown16.svg`
- [x] `/resharper/AIChat/CopySnippet12.svg`
- [x] `/resharper/AIChat/DeleteAIMessages16.svg`; also: `/resharper/AIChat/DeleteDropdownMenu16.svg`, `/resharper/AIChat/DeleteUserMessages16.svg`
- [x] `/resharper/AIChat/DislikeAIMessages16.svg`
- [x] `/resharper/AIChat/DismissDisabledIcons12.svg` (12×12)
- [x] `/resharper/AIChat/DismissHoverIcons12.svg` (12×12)
- [x] `/resharper/AIChat/DismissPressedIcons12.svg` (12×12)
- [x] `/resharper/AIChat/DismissRestIcons12.svg` (12×12)
- [x] `/resharper/AIChat/EditAIInputMessages20.svg`
- [x] `/resharper/AIChat/EditFull16.svg`; also: `/resharper/AIChat/EditAIMessages16.svg`, `/resharper/AIChat/EditDropdownMenu16.svg`
- [x] `/resharper/AIChat/ExportPrompts20.svg` (20×20)
- [x] `/resharper/AIChat/ExternalOther16.svg`; also: `/resharper/Common/ExternalOther16.svg`
- [x] `/resharper/AIChat/FeedbackDropdownMenu16.svg`
- [x] `/resharper/AIChat/FileUserMessages16.svg`
- [x] `/resharper/AIChat/FontSizeOther16.svg`
- [x] `/resharper/AIChat/FullSnippet12.svg`

## D36: AI Assistant and Air (5 of 5)

- [x] `/resharper/AIChat/GitIcons16.svg`
- [x] `/resharper/AIChat/HelpOther16.svg`
- [x] `/resharper/AIChat/IconPrompts16.svg`
- [x] `/resharper/AIChat/IconPrompts24.svg` (24×24)
- [x] `/resharper/AIChat/InsertSnippet12.svg`
- [x] `/resharper/AIChat/LikeAIMessages16.svg`
- [x] `/resharper/AIChat/ListHeader20.svg`
- [x] `/resharper/AIChat/ListOther16.svg`
- [x] `/resharper/AIChat/LoaderProcessing16.svg`; also: `/resharper/Common/LoaderProcessing16.svg`, `/resharper/DesignSystem/LoaderProcessing16.svg`
- [x] `/resharper/AIChat/LockHeaderDropdown16.svg`
- [x] `/resharper/AIChat/MicInput24.svg`
- [x] `/resharper/AIChat/MoreHeader20.svg`
- [x] `/resharper/AIChat/MoreMenu16.svg`
- [x] `/resharper/AIChat/NewChatMenu20.svg`
- [x] `/resharper/AIChat/Regenerate.svg`; also: `/resharper/expui/AIChat/Regenerate.svg`
- [x] `/resharper/AIChat/RegenerateDisabledIcons12.svg` (12×12)
- [x] `/resharper/AIChat/RegenerateHoverIcons12.svg` (12×12)
- [x] `/resharper/AIChat/RegeneratePressedIcons12.svg` (12×12)
- [x] `/resharper/AIChat/RegenerateRestIcons12.svg` (12×12)
- [x] `/resharper/AIChat/RenameAIAccentCode.svg` (12×12)
- [x] `/resharper/AIChat/RenameAIRestCode.svg` (12×12); also: `/resharper/AIChat/RenameAIRestModal.svg`, `/resharper/AIChat/RenameAIAccentModal.svg`
- [x] `/resharper/AIChat/RepromptInput20.svg`
- [x] `/resharper/AIChat/RepromptUserInputMessages20.svg`
- [x] `/resharper/AIChat/RepromptUserMessages16.svg`
- [x] `/resharper/AIChat/ResetActivePrompts20.svg` (20×20)
- [x] `/resharper/AIChat/ResetDisabledPrompts20.svg` (20×20)
- [x] `/resharper/AIChat/ResetMenuDisabledPrompts16.svg`
- [x] `/resharper/AIChat/ResetMenuPrompts16.svg`
- [x] `/resharper/AIChat/ResetRestPrompts20.svg` (20×20)
- [x] `/resharper/AIChat/SaveInput24.svg`
- [x] `/resharper/AIChat/SaveRestPrompts20.svg` (20×20)
- [x] `/resharper/AIChat/SearchHeaderDropdown16.svg`
- [x] `/resharper/AIChat/Send.svg`; also: `/resharper/expui/AIChat/Send.svg`
- [x] `/resharper/AIChat/SendInput24.svg`
- [x] `/resharper/AIChat/SettingsMenu20.svg`
- [x] `/resharper/AIChat/UndoPrompts16.svg`
- [x] `/resharper/AIChat/UpSnippet12.svg`
- [x] `/resharper/AIChat/WarningIcons16.svg`
- [x] `/resharper/Common/Bulb.svg`; also: `/resharper/AIChat/SmartMode.svg`, `/resharper/expui/Common/Bulb.svg`, `/resharper/expui/AIChat/SmartMode.svg`

## D37: Rider (1 of 6)

- [x] `/icons/columnTypes/boolType.svg`; also: `/rider/debugger/table_view_boolType.svg`
- [x] `/icons/columnTypes/numericType.svg`; also: `/rider/debugger/table_view_numericType.svg`
- [x] `/icons/columnTypes/objectType.svg`; also: `/rider/debugger/table_view_objectType.svg`
- [x] `/icons/columnTypes/stringType.svg`; also: `/rider/debugger/table_view_stringType.svg`
- [x] `/icons/columnTypes/temporalType.svg`; also: `/rider/debugger/table_view_dateTimeType.svg`
- [x] `/icons/ContextAction(RiderLight).svg`; also: `/rider/actions/realIntentionBulb.svg`, `/icons/themes/light/ContextAction.svg`, `/rider/expui/actions/realIntentionBulb.svg`
- [x] `/icons/Fsharp.svg`; also: `/expui/icons/Fsharp.svg`, `/resharper/ProjectModel/Fsharp.svg`, `/resharper/expui/ProjectModel/Fsharp.svg`
- [x] `/icons/FsharpScript.svg`; also: `/expui/icons/FsharpScript.svg`, `/resharper/ProjectModel/FsharpScript.svg`, `/resharper/expui/ProjectModel/FsharpScript.svg`
- [x] `/icons/FsharpSignature.svg` (16×16.08); also: `/expui/icons/FsharpSignature.svg`, `/resharper/ProjectModel/FsharpSignature.svg`, `/resharper/expui/ProjectModel/FsharpSignature.svg`
- [x] `/icons/GDScript.svg`
- [x] `/icons/RefactorThis(RiderDay).svg`; also: `/rider/actions/refactoringBulb.svg`, `/resharper/Refactorings/RefactorThis.svg`, `/rider/expui/actions/refactoringBulb.svg`, `/resharper/expui/Refactorings/RefactorThis.svg`, `/resharper/PsiFeaturesUnsorted/FuncZoneRefactoring.svg`, `/resharper/expui/PsiFeaturesUnsorted/FuncZoneRefactoring.svg`
- [x] `/icons/runConfiguration.svg`
- [x] `/icons/toolWindowRenderdoc.svg` (13×13); also: `/icons/expui/toolWindowRenderdoc.svg`, `/icons/expui/toolWindowRenderdoc@20x20.svg`
- [x] `/icons/welcome/welcomeTerminal.svg`
- [x] `/resharper/DatabaseProjects/TemplateDatabaseFile.svg`; also: `/resharper/expui/DatabaseProjects/TemplateDatabaseFile.svg`
- [x] `/resharper/DatabaseProjects/TemplatePublishDatabaseFile.svg`; also: `/resharper/expui/DatabaseProjects/TemplatePublishDatabaseFile.svg`
- [x] `/resharper/DpaCore/Process.svg`; also: `/resharper/expui/DpaCore/Process.svg`, `/rider/inspections/issueGroupProject.svg`, `/rider/expui/inspections/issueGroupProject.svg`
- [x] `/resharper/ProjectModel/SharedProject.svg`; also: `/rider/templates/TemplateSharedProject.svg`, `/resharper/expui/ProjectModel/SharedProject.svg`, `/rider/expui/templates/TemplateSharedProject.svg`
- [x] `/resharper/Ungrouped/T4.svg`
- [x] `/resharper/Ungrouped/T4Entity.svg`
- [x] `/resharper/UnityFileType/Asmdef.svg`; also: `/expui/resharper/UnityFileType/Asmdef.svg`
- [x] `/resharper/UnityFileType/AsmdefPackage.svg`; also: `/expui/resharper/UnityFileType/AsmdefPackage.svg`
- [x] `/resharper/UnityFileType/Asmref.svg`; also: `/expui/resharper/UnityFileType/Asmref.svg`
- [x] `/resharper/UnityFileType/FileAnimationClip.svg`; also: `/expui/resharper/UnityFileType/FileAnimationClip.svg`
- [x] `/resharper/UnityFileType/FileAnimatorController.svg`; also: `/expui/resharper/UnityFileType/FileAnimatorController.svg`
- [x] `/resharper/UnityFileType/FileUnityAsset.svg`; also: `/expui/resharper/UnityFileType/FileUnityAsset.svg`
- [x] `/resharper/UnityFileType/FileUnityMeta.svg`; also: `/expui/resharper/UnityFileType/FileUnityMeta.svg`
- [x] `/resharper/UnityFileType/FileUnityPrefab.svg`; also: `/expui/resharper/UnityFileType/FileUnityPrefab.svg`
- [x] `/resharper/UnityFileType/FolderPackageReferenced.svg`; also: `/expui/resharper/UnityFileType/FolderPackageReferenced.svg`
- [x] `/resharper/UnityFileType/InputActions.svg`; also: `/expui/resharper/UnityFileType/InputActions.svg`
- [x] `/resharper/UnityFileType/UsageAsmdef.svg`; also: `/expui/resharper/UnityFileType/UsageAsmdef.svg`
- [x] `/resharper/UnityFileType/UsageInputActions.svg`; also: `/expui/resharper/UnityFileType/UsageInputActions.svg`
- [x] `/resharper/UnityObjectType/UnityComponent.svg`; also: `/expui/resharper/UnityObjectType/UnityComponent.svg`
- [x] `/resharper/UnityObjectType/UnityGameObject.svg`; also: `/expui/resharper/UnityObjectType/UnityGameObject.svg`
- [x] `/resharper/UnityObjectType/UnityPackages.svg`; also: `/unityIcons/Explorer/UnityPackageDependency.svg`, `/expui/resharper/UnityObjectType/UnityPackages.svg`, `/expui/unityIcons/Explorer/UnityPackageDependency.svg`

## D38: Rider (2 of 6)

- [x] `/resharper/UnityObjectType/UsageAnimationClip.svg`; also: `/expui/resharper/UnityObjectType/UsageAnimationClip.svg`
- [x] `/resharper/UnityObjectType/UsageAnimatorState.svg`; also: `/expui/resharper/UnityObjectType/UsageAnimatorState.svg`
- [x] `/resharper/UnityObjectType/UsageAnimatorStateMachine.svg`; also: `/expui/resharper/UnityObjectType/UsageAnimatorStateMachine.svg`
- [x] `/resharper/YamlFileType/FileYaml.svg`; also: `/expui/resharper/YamlFileType/FileYaml.svg`
- [x] `/rider/actions/cancelCompile.svg`; also: `/rider/expui/actions/cancelCompile.svg`, `/rider/expui/actions/cancelCompile@20x20.svg`
- [x] `/rider/actions/compileLive.svg`; also: `/rider/expui/actions/compileLive.svg`, `/rider/expui/actions/compileLive@20x20.svg`
- [x] `/rider/actions/compileSelected.svg`; also: `/rider/expui/actions/compileSelected.svg`
- [x] `/rider/actions/compileStartup.svg`; also: `/rider/expui/actions/compileStartup.svg`
- [x] `/rider/actions/groupByKind.svg`; also: `/rider/expui/actions/groupByKind.svg`, `/resharper/ServicesNavigation/Kind.svg`, `/resharper/expui/ServicesNavigation/Kind.svg`
- [x] `/rider/actions/menu-openSolution.svg`
- [x] `/rider/actions/showLog.svg`; also: `/rider/expui/actions/showLog.svg`
- [x] `/rider/actions/solutionAnalysis.svg`; same name: `/resharper/SolutionAnalysis/SolutionAnalysis.svg`, `/rider/toolwindows/toolWindowSolutionWideAnalysis.svg`, `/resharper/expui/SolutionAnalysis/SolutionAnalysis.svg`, `/rider/expui/toolwindows/toolWindowSolutionWideAnalysis.svg`, `/rider/expui/toolwindows/toolWindowSolutionWideAnalysis@20x20.svg`
- [x] `/rider/actions/solutionAnalysisOff.svg`; also: `/rider/expui/actions/solutionAnalysisOff.svg`
- [x] `/rider/actions/solutionAnalysisOn.svg`; also: `/rider/expui/actions/solutionAnalysisOn.svg`
- [x] `/rider/android/avd_manager.svg`
- [x] `/rider/android/sdk_manager.svg`
- [x] `/rider/codelens/insightGenericLens.svg`
- [x] `/rider/codelens/insightHotkey0.svg`
- [x] `/rider/codelens/insightHotkey1.svg`
- [x] `/rider/codelens/insightHotkey2.svg`
- [x] `/rider/codelens/insightHotkey3.svg`
- [x] `/rider/codelens/insightHotkey4.svg`
- [x] `/rider/codelens/insightHotkey5.svg`
- [x] `/rider/codelens/insightHotkey6.svg`
- [x] `/rider/codelens/insightHotkey7.svg`
- [x] `/rider/codelens/insightHotkey8.svg`
- [x] `/rider/codelens/insightHotkey9.svg`
- [x] `/rider/codelens/insightMore.svg`
- [x] `/rider/codeStyle/configurableLayer.svg` (11×11); also: `/rider/expui/codeStyle/configurableLayer.svg`
- [x] `/rider/codeStyle/configurableProject.svg` (11×11); also: `/rider/expui/codeStyle/configurableProject.svg`
- [x] `/rider/commandLineArgs/addArgument.svg`; also: `/rider/expui/commandLineArgs/addArgument.svg`
- [x] `/rider/commandLineArgs/addValue.svg`; also: `/rider/expui/commandLineArgs/addValue.svg`
- [x] `/rider/databaseProjectToolWindow.svg` (13×13); also: `/rider/expui/databaseProjectToolWindow.svg`, `/rider/expui/databaseProjectToolWindow@20x20.svg`
- [x] `/rider/debugger/db_add_breakpoint.svg` (12×12)
- [x] `/rider/debugger/db_cant_add_breakpoint.svg` (12×12)
- [x] `/rider/debugger/debugger.svg`
- [x] `/rider/debugger/evaluateWithBreakpoints.svg`; also: `/rider/expui/debugger/evaluateWithBreakpoints.svg`
- [x] `/rider/debugger/external.svg`
- [x] `/rider/debugger/followupStatement.svg`
- [x] `/rider/debugger/frameAsync.svg` (19×12); also: `/rider/expui/debugger/frameAsync.svg`

## D39: Rider (3 of 6)

- [x] `/rider/debugger/frameAsyncEnumerable.svg` (19×12); also: `/rider/expui/debugger/frameAsyncEnumerable.svg`
- [x] `/rider/debugger/frameBreakpoint.svg` (19×12); also: `/rider/expui/debugger/frameBreakpoint.svg`
- [x] `/rider/debugger/frameEnumerable.svg` (19×12); also: `/rider/expui/debugger/frameEnumerable.svg`
- [x] `/rider/debugger/frameException.svg` (19×12); also: `/rider/expui/debugger/frameException.svg`
- [x] `/rider/debugger/frameExternal.svg` (19×12); also: `/rider/expui/debugger/frameExternal.svg`
- [x] `/rider/debugger/frameLambda.svg` (19×12); also: `/rider/expui/debugger/frameLambda.svg`
- [x] `/rider/debugger/frameNative.svg` (19×12); also: `/rider/expui/debugger/frameNative.svg`
- [x] `/rider/debugger/frameRegular.svg` (19×12); also: `/rider/expui/debugger/frameRegular.svg`
- [x] `/rider/debugger/hotReload.svg`; also: `/rider/expui/debugger/hotReload.svg`
- [x] `/rider/debugger/Immediate.svg`
- [x] `/rider/debugger/muteOtherBreakpoints.svg`; also: `/rider/expui/debugger/muteOtherBreakpoints.svg`
- [x] `/rider/debugger/nextAndFollowupStatement.svg`
- [x] `/rider/debugger/nextStatement.svg`; also: `/rider/expui/debugger/nextStatement.svg`
- [x] `/rider/debugger/parallelStacks.svg`; also: `/rider/expui/debugger/parallelStacks.svg`
- [x] `/rider/debugger/predictedException.svg`
- [x] `/rider/debugger/predictedExceptionInline.svg` (12×12)
- [x] `/rider/debugger/predictedFlow.svg`
- [x] `/rider/debugger/predictiveDebugger.svg`; also: `/resharper/Debugger/PredictiveDebugger.svg`, `/rider/expui/debugger/predictiveDebugger.svg`, `/resharper/expui/Debugger/PredictiveDebugger.svg`
- [x] `/rider/debugger/RevealOff_Flag1.svg`
- [x] `/rider/debugger/RevealOff_Flag2.svg`
- [x] `/rider/debugger/RevealOff_Key.svg`
- [x] `/rider/debugger/RevealOff_Star.svg`
- [x] `/rider/debugger/RevealOn_Flag1.svg`
- [x] `/rider/debugger/RevealOn_Flag2.svg`
- [x] `/rider/debugger/RevealOn_Key.svg`
- [x] `/rider/debugger/RevealOn_Star.svg`
- [x] `/rider/debugger/SyntheticsGroup.svg`
- [x] `/rider/debugger/SyntheticVariable.svg`
- [x] `/rider/debugger/taskActive.svg`; also: `/rider/expui/debugger/taskActive.svg`
- [x] `/rider/debugger/taskAwaiting.svg`; also: `/rider/expui/debugger/taskAwaiting.svg`
- [x] `/rider/debugger/taskBlocked.svg`; also: `/rider/expui/debugger/taskBlocked.svg`
- [x] `/rider/debugger/taskDeadlocked.svg`; also: `/rider/expui/debugger/taskDeadlocked.svg`
- [x] `/rider/debugger/tasks.svg`; also: `/rider/expui/debugger/tasks.svg`
- [x] `/rider/debugger/typeGroup.svg`
- [x] `/rider/debugger/typeVariable.svg`
- [x] `/rider/designer/winforms-component.svg`
- [x] `/rider/designer/winforms-usercontrol.svg`
- [x] `/rider/Diagramming/aggregation.svg`; also: `/rider/expui/Diagramming/aggregation.svg`; sister: actions/uml/aggregation
- [x] `/rider/Diagramming/inheritance.svg`; also: `/rider/expui/Diagramming/inheritance.svg`
- [x] `/rider/Diagramming/injection.svg`; also: `/rider/expui/Diagramming/injection.svg`
- [x] `/rider/Diagramming/MetricDisplay.svg`; also: `/resharper/Diagramming/MetricDisplay.svg`, `/rider/expui/Diagramming/MetricDisplay.svg`, `/resharper/expui/Diagramming/MetricDisplay.svg`
- [x] `/rider/Diagramming/returnType.svg`; also: `/rider/expui/Diagramming/returnType.svg`

## D40: Rider (4 of 6)

- [x] `/rider/Diagramming/TransitiveEdges.svg`; also: `/resharper/Diagramming/TransitiveEdges.svg`, `/rider/expui/Diagramming/TransitiveEdges.svg`, `/resharper/expui/Diagramming/TransitiveEdges.svg`
- [x] `/rider/Diagramming/usages.svg`; also: `/rider/expui/Diagramming/usages.svg`, `/resharper/PsiFeaturesUnsorted/FindDependentCode.svg`, `/resharper/expui/PsiFeaturesUnsorted/FindDependentCode.svg`
- [x] `/rider/fileTemplates/apiController.svg`; also: `/rider/fileTemplates/scaffoldedItem.svg`
- [x] `/rider/fileTemplates/apiControllerRW.svg`
- [x] `/rider/fileTemplates/apiControllerView.svg`
- [x] `/rider/fileTemplates/identity.svg`
- [x] `/rider/fileTemplates/mvcArea.svg`
- [x] `/rider/fileTemplates/mvcController.svg`
- [x] `/rider/fileTemplates/mvcControllerRW.svg`
- [x] `/rider/fileTemplates/mvcControllerView.svg`
- [x] `/rider/fileTemplates/mvcView.svg`
- [x] `/rider/fileTemplates/razorView.svg`
- [x] `/rider/fileTypes/axml.svg`; also: `/rider/expui/fileTypes/axml.svg`
- [x] `/rider/fileTypes/cpp.svg`; also: `/icons/cppLanguages/cpp.svg`, `/rider/expui/fileTypes/cpp.svg`, `/icons/cppLanguages/expui/cpp.svg`; same name: `/rider/runConfigurations/cpp.svg`, `/rider/expui/runConfigurations/cpp.svg`
- [x] `/rider/fileTypes/folderGit.svg`; also: `/unityIcons/Explorer/FolderGit.svg`, `/rider/expui/fileTypes/folderGit.svg`, `/expui/unityIcons/Explorer/FolderGit.svg`; sister: places/folder-git
- [x] `/rider/fileTypes/solutionFiltered.svg`; also: `/rider/expui/fileTypes/solutionFiltered.svg`
- [x] `/rider/gdScript/completion.svg`; also: `/rider/expui/gdScript/completion.svg`; sister: actions/code/completion
- [x] `/rider/gdScript/refactor.svg`; also: `/rider/expui/gdScript/refactor.svg`
- [x] `/rider/general/CollateIndicator.svg`
- [x] `/rider/general/dependencies.svg`; also: `/rider/expui/general/dependencies.svg`
- [x] `/rider/general/inspectionsUnknown.svg`
- [x] `/rider/general/noDevice.svg`; also: `/rider/expui/general/noDevice.svg`, `/rider/expui/general/noDevice@20x20.svg`
- [x] `/rider/graph/fitSelected.svg`; also: `/icons/parallelStacks/fitSelected.svg`
- [x] `/rider/inspections/issueGroupCategory.svg`; also: `/rider/expui/inspections/issueGroupCategory.svg`
- [x] `/rider/inspections/issueGroupFile.svg`; also: `/rider/expui/inspections/issueGroupFile.svg`
- [x] `/rider/inspections/issueGroupSolutionFolder.svg`; also: `/rider/expui/inspections/issueGroupSolutionFolder.svg`
- [x] `/rider/inspections/issueGroupType.svg`; also: `/rider/expui/inspections/issueGroupType.svg`
- [x] `/rider/inspections/TargetFramework.svg`; also: `/rider/expui/inspections/TargetFramework.svg`
- [x] `/rider/ios/RemoteAgent.svg`; also: `/rider/expui/ios/RemoteAgent.svg`
- [x] `/rider/ios/RemoteAgentOff.svg`; also: `/rider/expui/ios/RemoteAgentOff.svg`
- [x] `/rider/nodes/FolderFilter.svg`; also: `/rider/expui/nodes/FolderFilter.svg`
- [x] `/rider/nuget/downgrade.svg`; sister: emblems/downgrade
- [x] `/rider/nuget/upgrade.svg`; also: `/rider/expui/nuget/upgrade.svg`, `/rider/nuget/upgradeAvailable.svg`, `/rider/expui/nuget/upgradeAvailable.svg`; sister: emblems/upgrade
- [x] `/rider/pencils/Pencils.svg`; also: `/rider/expui/pencils/Pencils.svg`
- [x] `/rider/pencils/Pencils0Pressed.svg`; also: `/rider/expui/pencils/Pencils0Pressed.svg`
- [x] `/rider/pencils/Pencils0Regular.svg`; also: `/rider/expui/pencils/Pencils0Regular.svg`
- [x] `/rider/pencils/Pencils1Pressed.svg`; also: `/rider/expui/pencils/Pencils1Pressed.svg`
- [x] `/rider/pencils/Pencils1Regular.svg`; also: `/rider/expui/pencils/Pencils1Regular.svg`

## D41: Rider (5 of 6)

- [x] `/rider/pencils/Pencils2Pressed.svg`; also: `/rider/expui/pencils/Pencils2Pressed.svg`
- [x] `/rider/pencils/Pencils2Regular.svg`; also: `/rider/expui/pencils/Pencils2Regular.svg`
- [x] `/rider/pencils/Pencils3Pressed.svg`; also: `/rider/expui/pencils/Pencils3Pressed.svg`
- [x] `/rider/pencils/Pencils3Regular.svg`; also: `/rider/expui/pencils/Pencils3Regular.svg`
- [x] `/rider/publish/DotNetPublish.svg`; also: `/rider/expui/publish/DotNetPublish.svg`
- [x] `/rider/publish/publishAzure.svg`; also: `/rider/expui/publish/publishAzure.svg`
- [x] `/rider/publish/publishCustomServer.svg`; also: `/rider/expui/publish/publishCustomServer.svg`
- [x] `/rider/publish/publishIIS.svg`; also: `/rider/expui/publish/publishIIS.svg`
- [x] `/rider/publish/pubxml.svg`; also: `/rider/expui/publish/pubxml.svg`
- [x] `/rider/roslyn/Roslyn.svg`; also: `/rider/expui/roslyn/Roslyn.svg`
- [x] `/rider/roslyn/RoslynOverlay.svg`; also: `/rider/expui/roslyn/RoslynOverlay.svg`
- [x] `/rider/roslyn/RoslynStatus.svg`; also: `/rider/expui/roslyn/RoslynStatus.svg`
- [x] `/rider/roslyn/RoslynStatusIssues.svg`; also: `/rider/expui/roslyn/RoslynStatusIssues.svg`
- [x] `/rider/roslyn/RoslynStatusOff.svg`; also: `/rider/expui/roslyn/RoslynStatusOff.svg`
- [x] `/rider/roslyn/RoslynStatusUpdate.svg`; also: `/rider/expui/roslyn/RoslynStatusUpdate.svg`
- [x] `/rider/roslyn/RoslynStatusUpdateIssues.svg`; also: `/rider/expui/roslyn/RoslynStatusUpdateIssues.svg`
- [x] `/rider/runConfigurations/coreDumpDotNet.svg`; also: `/rider/expui/runConfigurations/coreDumpDotNet.svg`
- [x] `/rider/runConfigurations/coreDumpNative.svg`; also: `/rider/expui/runConfigurations/coreDumpNative.svg`
- [x] `/rider/runConfigurations/dotNetExecutable.svg`; also: `/rider/expui/runConfigurations/dotNetExecutable.svg`
- [x] `/rider/runConfigurations/IISApplication.svg`; also: `/rider/expui/runConfigurations/IISApplication.svg`
- [x] `/rider/runConfigurations/monoRemote.svg`; also: `/rider/expui/runConfigurations/monoRemote.svg`
- [x] `/rider/runConfigurations/staticMethod.svg`; also: `/rider/expui/runConfigurations/staticMethod.svg`
- [x] `/rider/runConfigurations/Uproject.svg`; also: `/rider/expui/runConfigurations/Uproject.svg`
- [x] `/rider/runConfigurations/xamarinAndroid.svg`; also: `/rider/expui/runConfigurations/xamarinAndroid.svg`
- [x] `/rider/schemaComparison/compare.svg`; also: `/rider/expui/schemaComparison/compare.svg`
- [x] `/rider/schemaComparison/elementCreate.svg`; also: `/rider/expui/schemaComparison/elementCreate.svg`
- [x] `/rider/schemaComparison/elementDelete.svg`; also: `/rider/expui/schemaComparison/elementDelete.svg`
- [x] `/rider/schemaComparison/elementGeneric.svg`; also: `/rider/expui/schemaComparison/elementGeneric.svg`
- [x] `/rider/schemaComparison/elementSame.svg`; also: `/rider/expui/schemaComparison/elementSame.svg`
- [x] `/rider/schemaComparison/elementUpdate.svg`; also: `/rider/expui/schemaComparison/elementUpdate.svg`
- [x] `/rider/schemaComparison/fileSchemaComp.svg`; also: `/rider/schemaComparison/fileDataTierApp.svg`, `/rider/expui/schemaComparison/fileSchemaComp.svg`, `/rider/expui/schemaComparison/fileDataTierApp.svg`
- [x] `/rider/schemaComparison/showEqual.svg`; also: `/rider/expui/schemaComparison/showEqual.svg`
- [x] `/rider/schemaComparison/showUnsupported.svg`; also: `/rider/expui/schemaComparison/showUnsupported.svg`
- [x] `/rider/stacktrace/Stacktrace.svg`
- [x] `/rider/templates/formsApp.svg`; also: `/rider/expui/templates/formsApp.svg`
- [x] `/rider/templates/TemplateAndroidApp.svg`; also: `/rider/expui/templates/TemplateAndroidApp.svg`
- [x] `/rider/templates/TemplateClassLibrary.svg`; also: `/rider/expui/templates/TemplateClassLibrary.svg`

## D42: Rider (6 of 6)

- [x] `/rider/templates/TemplateConsoleApp.svg`; also: `/rider/expui/templates/TemplateConsoleApp.svg`
- [x] `/rider/templates/TemplateCustom.svg`; also: `/rider/expui/templates/TemplateCustom.svg`
- [x] `/rider/templates/TemplateDesktop.svg`; also: `/rider/expui/templates/TemplateDesktop.svg`
- [x] `/rider/templates/TemplateEndpoint.svg`; also: `/rider/expui/templates/TemplateEndpoint.svg`
- [x] `/rider/templates/TemplateMobile.svg`; also: `/rider/expui/templates/TemplateMobile.svg`
- [x] `/rider/templates/TemplateNativeCPP.svg`; also: `/rider/expui/templates/TemplateNativeCPP.svg`
- [x] `/rider/templates/TemplateProject.svg`; also: `/rider/expui/templates/TemplateProject.svg`
- [x] `/rider/templates/TemplateRazor.svg`; also: `/rider/expui/templates/TemplateRazor.svg`
- [x] `/rider/templates/TemplateRoslynAnalyzer.svg`; also: `/rider/expui/templates/TemplateRoslynAnalyzer.svg`
- [x] `/rider/templates/TemplateRoslynGenerator.svg`; also: `/rider/expui/templates/TemplateRoslynGenerator.svg`
- [x] `/rider/templates/TemplateSolution.svg`; also: `/rider/expui/templates/TemplateSolution.svg`
- [x] `/rider/templates/TemplateUnitTests.svg`; also: `/rider/expui/templates/TemplateUnitTests.svg`
- [x] `/rider/templates/TemplateWebApp.svg`; also: `/resharper/PsiMicroservices/Endpoint.svg`, `/rider/expui/templates/TemplateWebApp.svg`, `/resharper/expui/PsiMicroservices/Endpoint.svg`
- [x] `/rider/templates/TemplateWithAI.svg`; also: `/rider/expui/templates/TemplateWithAI.svg`
- [x] `/rider/templates/TemplateWorkerService.svg`; also: `/rider/expui/templates/TemplateWorkerService.svg`
- [x] `/rider/templates/uwpApp.svg`; also: `/rider/expui/templates/uwpApp.svg`, `/rider/templates/TemplateWPFApp.svg`, `/rider/expui/templates/TemplateWPFApp.svg`
- [x] `/rider/templates/wpfApp.svg`; also: `/rider/expui/templates/wpfApp.svg`
- [x] `/rider/toolbar/duplicate.svg`
- [x] `/rider/toolbar/grouping.svg`
- [x] `/rider/toolbar/nestedFile.svg`
- [x] `/rider/toolbar/splitBottom.svg`
- [x] `/rider/toolbar/splitRight.svg`
- [x] `/rider/toolwindows/toolWindowAssemblyExplorer.svg` (13×13); also: `/rider/expui/toolwindows/toolWindowAssemblyExplorer.svg`, `/rider/expui/toolwindows/toolWindowAssemblyExplorer@20x20.svg`
- [x] `/rider/toolwindows/toolWindowDPA.svg` (13×13); also: `/rider/expui/toolwindows/toolWindowDPA.svg`, `/rider/expui/toolwindows/toolWindowDPA@20x20.svg`
- [x] `/rider/toolwindows/toolwindowEFCore.svg` (13×13); also: `/rider/expui/toolwindows/toolwindowEFCore.svg`, `/rider/expui/toolwindows/toolwindowEFCore@20x20.svg`
- [x] `/rider/toolwindows/toolWindowSolutionExplorer.svg` (13×13)
- [x] `/rider/toolwindows/toolWindowStacktrace.svg` (13×13); also: `/rider/expui/toolwindows/toolWindowStacktrace.svg`, `/rider/expui/toolwindows/toolWindowStacktrace@20x20.svg`
- [x] `/rider/toolwindows/toolwindowUnrealBuildTool.svg` (13×13); also: `/rider/expui/toolwindows/toolwindowUnrealBuildTool.svg`, `/rider/expui/toolwindows/toolwindowUnrealBuildTool@20x20.svg`
- [x] `/rider/toolwindows/toolWindowWPFPreview.svg` (13×13)
- [x] `/rider/unitTesting/abbreviatePackageNames.svg`; also: `/rider/expui/unitTesting/abbreviatePackageNames.svg`
- [x] `/rider/unitTesting/reRun.svg`; also: `/resharper/UnitTesting/Rerun.svg`, `/rider/expui/unitTesting/reRun.svg`, `/resharper/expui/UnitTesting/Rerun.svg`
- [x] `/rider/unitTesting/RunFailedTests.svg`; also: `/rider/expui/unitTesting/RunFailedTests.svg`
- [x] `/rider/welcome/csharpSingleFileApp.svg` (24×24); also: `/rider/expui/welcome/csharpSingleFileApp.svg`; same name: `/rider/fileTypes/csharpSingleFileApp.svg`, `/rider/expui/fileTypes/csharpSingleFileApp.svg`
- [x] `/rider/welcome/debug.svg` (24×24); also: `/rider/expui/welcome/debug.svg`
- [x] `/rider/welcome/profile.svg` (24×24); also: `/rider/expui/welcome/profile.svg`

## D43: ReSharper: symbols, projects and files (1 of 8)

- [x] `/resharper/AssemblyExplorer/AddNugetPackage.svg`; also: `/resharper/expui/AssemblyExplorer/AddNugetPackage.svg`
- [x] `/resharper/AssemblyExplorer/AddProcess.svg`; also: `/resharper/expui/AssemblyExplorer/AddProcess.svg`
- [x] `/resharper/AssemblyExplorer/AssembliesDiff.svg`; also: `/resharper/expui/AssemblyExplorer/AssembliesDiff.svg`
- [x] `/resharper/AssemblyExplorer/AssemblyAdd.svg`; also: `/resharper/expui/AssemblyExplorer/AssemblyAdd.svg`
- [x] `/resharper/AssemblyExplorer/AssemblyBroken.svg`
- [x] `/resharper/AssemblyExplorer/AssemblyDiff.svg`; also: `/resharper/expui/AssemblyExplorer/AssemblyDiff.svg`
- [x] `/resharper/AssemblyExplorer/AssemblyExplorerToolWindow.svg`; also: `/resharper/expui/AssemblyExplorer/AssemblyExplorerToolWindow.svg`
- [x] `/resharper/AssemblyExplorer/AssemblyReferenceBroken.svg`
- [x] `/resharper/AssemblyExplorer/DiffAdded.svg`; also: `/resharper/expui/AssemblyExplorer/DiffAdded.svg`
- [x] `/resharper/AssemblyExplorer/DiffChanged.svg`; also: `/resharper/expui/AssemblyExplorer/DiffChanged.svg`
- [x] `/resharper/AssemblyExplorer/DiffRemoved.svg`; also: `/resharper/expui/AssemblyExplorer/DiffRemoved.svg`
- [x] `/resharper/AssemblyExplorer/DiffSame.svg`; also: `/resharper/expui/AssemblyExplorer/DiffSame.svg`
- [x] `/resharper/AssemblyExplorer/DocumentBitmap.svg`
- [x] `/resharper/AssemblyExplorer/DocumentContainer.svg`
- [x] `/resharper/AssemblyExplorer/FolderDiff.svg`; also: `/resharper/expui/AssemblyExplorer/FolderDiff.svg`
- [x] `/resharper/AssemblyExplorer/FolderReferencesClosed.svg`; also: `/resharper/AssemblyExplorer/FolderReferencesOpened.svg`
- [x] `/resharper/AssemblyExplorer/FolderUnloaded.svg`
- [x] `/resharper/AssemblyExplorer/LibraryAdd.svg`
- [x] `/resharper/AssemblyExplorer/NugetFolderDiff.svg`; also: `/resharper/expui/AssemblyExplorer/NugetFolderDiff.svg`
- [x] `/resharper/AssemblyExplorer/NugetFolderUnloaded.svg`; also: `/resharper/expui/AssemblyExplorer/NugetFolderUnloaded.svg`
- [x] `/resharper/AssemblyExplorer/Produce.svg`
- [x] `/resharper/AssemblyExplorer/ProjectGeneration.svg`; also: `/resharper/expui/AssemblyExplorer/ProjectGeneration.svg`
- [x] `/resharper/AssemblyExplorer/WorkspaceClear.svg`; also: `/resharper/expui/AssemblyExplorer/WorkspaceClear.svg`
- [x] `/resharper/AssemblyExplorer/WorkspaceLoad.svg`; also: `/resharper/expui/AssemblyExplorer/WorkspaceLoad.svg`
- [x] `/resharper/AssemblyExplorer/WorkspaceSave.svg`; also: `/resharper/expui/AssemblyExplorer/WorkspaceSave.svg`
- [x] `/resharper/AssemblyExplorer/ZipFolderClosed.svg`; also: `/resharper/AssemblyExplorer/ZipFolderOpened.svg`
- [x] `/resharper/AssemblyExplorer/ZipFolderDiff.svg`; also: `/resharper/expui/AssemblyExplorer/ZipFolderDiff.svg`
- [x] `/resharper/AssemblyExplorer/ZipFolderUnloaded.svg`
- [x] `/resharper/CallHierarchy/Write.svg`; also: `/resharper/PsiSymbols/ModifiersWrite.svg`, `/resharper/expui/CallHierarchy/Write.svg`, `/resharper/expui/PsiSymbols/ModifiersWrite.svg`
- [x] `/resharper/Cpp/ClangTidy.svg`
- [x] `/resharper/Cpp/CppFile.svg`
- [x] `/resharper/Cpp/CppHeaderFile.svg`
- [x] `/resharper/Cpp/CppModule.svg`; also: `/resharper/FSharp/FSharpModule.svg`, `/resharper/expui/Cpp/CppModule.svg`, `/resharper/expui/FSharp/FSharpModule.svg`
- [x] `/resharper/Cpp/Performance.svg`
- [x] `/resharper/CppClassLayout/ClassLayout.svg`; also: `/resharper/expui/CppClassLayout/ClassLayout.svg`
- [x] `/resharper/Databases/Code.svg`; also: `/resharper/expui/Databases/Code.svg`
- [x] `/resharper/Databases/DDL.svg`; also: `/resharper/expui/Databases/DDL.svg`
- [x] `/resharper/Databases/Expression.svg`; also: `/resharper/expui/Databases/Expression.svg`
- [x] `/resharper/Databases/Query.svg`; also: `/resharper/expui/Databases/Query.svg`
- [x] `/resharper/Databases/SqlColumn.svg`; also: `/resharper/expui/Databases/SqlColumn.svg`

## D44: ReSharper: symbols, projects and files (2 of 8)

- [x] `/resharper/Databases/SqlFile.svg`; also: `/resharper/expui/Databases/SqlFile.svg`
- [x] `/resharper/Databases/SqlForeignKey.svg`; also: `/resharper/expui/Databases/SqlForeignKey.svg`
- [x] `/resharper/Databases/SqlFunction.svg`; also: `/resharper/expui/Databases/SqlFunction.svg`
- [x] `/resharper/Databases/SqlKey.svg`; also: `/resharper/expui/Databases/SqlKey.svg`
- [x] `/resharper/Databases/SqlKeyword.svg`; also: `/resharper/expui/Databases/SqlKeyword.svg`
- [x] `/resharper/Databases/SqlSchema.svg`; also: `/resharper/expui/Databases/SqlSchema.svg`
- [x] `/resharper/Databases/SqlTable.svg`; also: `/resharper/expui/Databases/SqlTable.svg`
- [x] `/resharper/Databases/SqlView.svg`; also: `/resharper/expui/Databases/SqlView.svg`
- [x] `/resharper/DotCover/FilterEditorEdit.svg`; also: `/resharper/LiveTemplates/EditTemplate.svg`
- [x] `/resharper/DotTraceCore/Filters.svg`; also: `/resharper/LiveTemplates/FilterLiveTemplate.svg`, `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilter.svg`
- [x] `/resharper/ExternalSources/Attrib.svg`; also: `/resharper/expui/ExternalSources/Attrib.svg`
- [x] `/resharper/ExternalSources/AttribSecurity.svg`
- [x] `/resharper/ExternalSources/ClassInfo.svg`
- [x] `/resharper/ExternalSources/ClassNested.svg`
- [x] `/resharper/ExternalSources/ClassReference.svg`
- [x] `/resharper/ExternalSources/DecompiledSources.svg`
- [x] `/resharper/ExternalSources/EventMap.svg`
- [x] `/resharper/ExternalSources/ExternalSources.svg`; also: `/resharper/expui/ExternalSources/ExternalSources.svg`, `/resharper/FeaturesFinding/SourceBrowserOptionsPage.svg`, `/resharper/expui/FeaturesFinding/SourceBrowserOptionsPage.svg`
- [x] `/resharper/ExternalSources/FieldInfo.svg`
- [x] `/resharper/ExternalSources/FieldValue.svg`
- [x] `/resharper/ExternalSources/FlagChecked.svg`
- [x] `/resharper/ExternalSources/FlagUnchecked.svg`
- [x] `/resharper/ExternalSources/GenerationLog.svg`; also: `/resharper/UnitTestingFeature/SessionLog.svg`, `/resharper/expui/ExternalSources/GenerationLog.svg`, `/resharper/expui/UnitTestingFeature/SessionLog.svg`
- [x] `/resharper/ExternalSources/Generic.svg`
- [x] `/resharper/ExternalSources/GenericConstraint.svg`
- [x] `/resharper/ExternalSources/GenericMethod.svg`
- [x] `/resharper/ExternalSources/Guid.svg`
- [x] `/resharper/ExternalSources/Header.svg`
- [x] `/resharper/ExternalSources/HeaderField.svg`
- [x] `/resharper/ExternalSources/HeadersRoot.svg`
- [x] `/resharper/ExternalSources/Integer.svg`
- [x] `/resharper/ExternalSources/Marshalling.svg`
- [x] `/resharper/ExternalSources/Mask.svg`
- [x] `/resharper/ExternalSources/MetadataView.svg`
- [x] `/resharper/ExternalSources/MethodImpl.svg`
- [x] `/resharper/ExternalSources/MethodInfo.svg`
- [x] `/resharper/ExternalSources/MethodNative.svg`
- [x] `/resharper/ExternalSources/MethodReference.svg`
- [x] `/resharper/ExternalSources/MethodSpecial.svg`
- [x] `/resharper/ExternalSources/NativeModuleReference.svg`
- [x] `/resharper/ExternalSources/OptionSelected.svg`
- [x] `/resharper/ExternalSources/OptionUnselected.svg`
- [x] `/resharper/ExternalSources/PropertyMap.svg`
- [x] `/resharper/ExternalSources/Resource.svg`

## D45: ReSharper: symbols, projects and files (3 of 8)

- [x] `/resharper/ExternalSources/SourcesFromSymbolFiles.svg`; also: `/resharper/expui/ExternalSources/SourcesFromSymbolFiles.svg`
- [x] `/resharper/ExternalSources/StreamRoot.svg`
- [x] `/resharper/ExternalSources/String.svg`
- [x] `/resharper/ExternalSources/Usages.svg`
- [x] `/resharper/FeaturesWebOptions/JsOptionPage.svg`; also: `/resharper/FeaturesWebOptions/Js2OptionPage.svg`, `/resharper/LiveTemplatesJavaScripts/ScopeJS.svg`, `/resharper/expui/FeaturesWebOptions/JsOptionPage.svg`, `/resharper/expui/FeaturesWebOptions/Js2OptionPage.svg`, `/resharper/expui/LiveTemplatesJavaScripts/ScopeJS.svg`
- [x] `/resharper/FeaturesWebOptions/TsOptionPage.svg`; also: `/resharper/expui/FeaturesWebOptions/TsOptionPage.svg`, `/resharper/LiveTemplatesJavaScripts/ScopeTypeScript.svg`, `/resharper/expui/LiveTemplatesJavaScripts/ScopeTypeScript.svg`
- [x] `/resharper/FileLayout/Body.svg`; also: `/resharper/DotCover/FilterEditorMethod.svg`
- [x] `/resharper/FileLayout/Composition.svg`; sister: actions/uml/composition
- [x] `/resharper/FileLayout/DependencyProperty.svg`
- [x] `/resharper/FileLayout/DependencyPropertySnippet.svg`
- [x] `/resharper/FileLayout/Entry.svg`
- [x] `/resharper/FileLayout/EntryTag.svg`; also: `/resharper/PsiJavaScript/JsLabel.svg`
- [x] `/resharper/FileLayout/Group.svg`; also: `/resharper/expui/FileLayout/Group.svg`
- [x] `/resharper/FileLayout/HasAttribute.svg`
- [x] `/resharper/FileLayout/LogicalAnd.svg`
- [x] `/resharper/FileLayout/LogicalNot.svg`
- [x] `/resharper/FileLayout/LogicalOR.svg`
- [x] `/resharper/FileLayout/ModAbstract.svg`
- [x] `/resharper/FileLayout/ModExternal.svg`
- [x] `/resharper/FileLayout/ModOverride.svg`
- [x] `/resharper/FileLayout/ModRead.svg`
- [x] `/resharper/FileLayout/ModSealed.svg`
- [x] `/resharper/FileLayout/ModStatic.svg`
- [x] `/resharper/FileLayout/ModVirtual.svg`
- [x] `/resharper/FileLayout/Nested.svg`
- [x] `/resharper/FileLayout/Other.svg`; same name: `/resharper/PsiSymbols/Other.svg`, `/resharper/expui/PsiSymbols/Other.svg`
- [x] `/resharper/FileLayout/Region.svg`
- [x] `/resharper/FileLayout/Type.svg`
- [x] `/resharper/FileLayout/TypeTemplate.svg`
- [x] `/resharper/FSharp/ExtensionOverlay.svg`
- [x] `/resharper/FSharp/UsagePartialApplication.svg`
- [x] `/resharper/Ide/AutogeneratedProperty.svg`; also: `/resharper/FileLayout/AutogeneratedProperty.svg`
- [x] `/resharper/LiveTemplates/AddFileStorage.svg`
- [x] `/resharper/LiveTemplates/AddFileTemplate.svg`
- [x] `/resharper/LiveTemplates/AddSurroundTemplate.svg`
- [x] `/resharper/LiveTemplates/CopyLiveTemplete.svg`
- [x] `/resharper/LiveTemplates/LiveTemplatesToolWindow.svg`
- [x] `/resharper/LiveTemplates/ScopeCpp.svg`; also: `/resharper/expui/LiveTemplates/ScopeCpp.svg`
- [x] `/resharper/LiveTemplates/ScopeVB.svg`; also: `/resharper/expui/LiveTemplates/ScopeVB.svg`
- [x] `/resharper/LiveTemplates/ShowPredefinedTemplates.svg`
- [x] `/resharper/LiveTemplatesCss/ScopeCss.svg`
- [x] `/resharper/LiveTemplatesResx/ScopeResx.svg`
- [x] `/resharper/Options/EditLayer1.svg`; also: `/resharper/LiveTemplates/ManageLayers.svg`

## D46: ReSharper: symbols, projects and files (4 of 8)

- [x] `/resharper/Options/ExportLayer2.svg`; also: `/resharper/LiveTemplates/ExportLiveTemplate.svg`
- [x] `/resharper/ProjectModel/Assemblies.svg`; also: `/resharper/expui/ProjectModel/Assemblies.svg`
- [x] `/resharper/ProjectModel/Assembly.svg`; also: `/resharper/expui/ProjectModel/Assembly.svg`
- [x] `/resharper/ProjectModel/AssemblyReference.svg`; also: `/resharper/expui/ProjectModel/AssemblyReference.svg`
- [x] `/resharper/ProjectModel/CsharpCoreProject.svg`; also: `/resharper/expui/ProjectModel/CsharpCoreProject.svg`
- [x] `/resharper/ProjectModel/CsharpLegacyProject.svg`; also: `/resharper/expui/ProjectModel/CsharpLegacyProject.svg`
- [x] `/resharper/ProjectModel/CsharpProj.svg`; also: `/resharper/expui/ProjectModel/CsharpProj.svg`
- [x] `/resharper/ProjectModel/CsharpProject.svg`; also: `/resharper/expui/ProjectModel/CsharpProject.svg`
- [x] `/resharper/ProjectModel/DatabaseProjectFolder.svg`; also: `/resharper/expui/ProjectModel/DatabaseProjectFolder.svg`
- [x] `/resharper/ProjectModel/DatabaseReference.svg`; also: `/resharper/expui/ProjectModel/DatabaseReference.svg`
- [x] `/resharper/ProjectModel/DependentProject.svg`; also: `/resharper/expui/ProjectModel/DependentProject.svg`
- [x] `/resharper/ProjectModel/DependentProjectInactive.svg`; also: `/resharper/expui/ProjectModel/DependentProjectInactive.svg`
- [x] `/resharper/ProjectModel/DotNetCoreProject.svg`; also: `/resharper/expui/ProjectModel/DotNetCoreProject.svg`
- [x] `/resharper/ProjectModel/DotNetLegacy.svg`; also: `/resharper/expui/ProjectModel/DotNetLegacy.svg`
- [x] `/resharper/ProjectModel/DotNetLegacyProject.svg`; also: `/resharper/expui/ProjectModel/DotNetLegacyProject.svg`
- [x] `/resharper/ProjectModel/FolderIos.svg`; also: `/resharper/expui/ProjectModel/FolderIos.svg`
- [x] `/resharper/ProjectModel/FolderMacCatalyst.svg`; also: `/resharper/expui/ProjectModel/FolderMacCatalyst.svg`
- [x] `/resharper/ProjectModel/FolderTizen.svg`; also: `/resharper/expui/ProjectModel/FolderTizen.svg`
- [x] `/resharper/ProjectModel/FrameworkFolder.svg`; also: `/resharper/expui/ProjectModel/FrameworkFolder.svg`
- [x] `/resharper/ProjectModel/FrameworkRef.svg`; also: `/resharper/expui/ProjectModel/FrameworkRef.svg`
- [x] `/resharper/ProjectModel/FrameworkRefIssue.svg`; also: `/resharper/expui/ProjectModel/FrameworkRefIssue.svg`
- [x] `/resharper/ProjectModel/FrameworkRefLock.svg`; also: `/resharper/expui/ProjectModel/FrameworkRefLock.svg`
- [x] `/resharper/ProjectModel/FsharpCoreProject.svg`; also: `/resharper/expui/ProjectModel/FsharpCoreProject.svg`
- [x] `/resharper/ProjectModel/FsharpLegacyProject.svg`; also: `/resharper/expui/ProjectModel/FsharpLegacyProject.svg`
- [x] `/resharper/ProjectModel/FsharpProject.svg`; also: `/resharper/expui/ProjectModel/FsharpProject.svg`
- [x] `/resharper/ProjectModel/MauiProject.svg`; also: `/resharper/expui/ProjectModel/MauiProject.svg`
- [x] `/resharper/ProjectModel/MissingFolder.svg`; also: `/resharper/expui/ProjectModel/MissingFolder.svg`
- [x] `/resharper/ProjectModel/ProjectInProgress.svg`; also: `/resharper/expui/ProjectModel/ProjectInProgress.svg`
- [x] `/resharper/ProjectModel/ProjectProperties.svg`; also: `/resharper/expui/ProjectModel/ProjectProperties.svg`
- [x] `/resharper/ProjectModel/ProjectPropertiesFile.svg`; also: `/resharper/expui/ProjectModel/ProjectPropertiesFile.svg`
- [x] `/resharper/ProjectModel/Projects.svg`; also: `/resharper/expui/ProjectModel/Projects.svg`
- [x] `/resharper/ProjectModel/ProjectTarget.svg`; also: `/resharper/expui/ProjectModel/ProjectTarget.svg`
- [x] `/resharper/ProjectModel/ProjectTargetFile.svg`; also: `/resharper/expui/ProjectModel/ProjectTargetFile.svg`
- [x] `/resharper/ProjectModel/SDKs.svg`; also: `/resharper/expui/ProjectModel/SDKs.svg`
- [x] `/resharper/ProjectModel/ShortcutOverlay.svg`; also: `/resharper/expui/ProjectModel/ShortcutOverlay.svg`
- [x] `/resharper/ProjectModel/SourceGenerator.svg`; also: `/resharper/expui/ProjectModel/SourceGenerator.svg`
- [x] `/resharper/ProjectModel/SQLVariable.svg`; also: `/resharper/expui/ProjectModel/SQLVariable.svg`
- [x] `/resharper/ProjectModel/SQLVariablesFolder.svg`; also: `/resharper/expui/ProjectModel/SQLVariablesFolder.svg`
- [x] `/resharper/ProjectModel/TargetFramework.svg`; also: `/resharper/expui/ProjectModel/TargetFramework.svg`
- [x] `/resharper/ProjectModel/UnloadedProject.svg`; also: `/resharper/expui/ProjectModel/UnloadedProject.svg`
- [x] `/resharper/ProjectModel/VbasicCoreProject.svg`; also: `/resharper/expui/ProjectModel/VbasicCoreProject.svg`
- [x] `/resharper/ProjectModel/VbasicLegacyProject.svg`; also: `/resharper/expui/ProjectModel/VbasicLegacyProject.svg`
- [x] `/resharper/ProjectModel/VbasicProj.svg`; also: `/resharper/expui/ProjectModel/VbasicProj.svg`
- [x] `/resharper/ProjectModel/VbasicProject.svg`; also: `/resharper/expui/ProjectModel/VbasicProject.svg`

## D47: ReSharper: symbols, projects and files (5 of 8)

- [x] `/resharper/ProjectModel/WIXProject.svg`; also: `/resharper/expui/ProjectModel/WIXProject.svg`
- [x] `/resharper/PsiAsp/AspContent.svg`; also: `/resharper/expui/PsiAsp/AspContent.svg`
- [x] `/resharper/PsiAsp/AspContentPlaceholder.svg`; also: `/resharper/expui/PsiAsp/AspContentPlaceholder.svg`
- [x] `/resharper/PsiAsp/AspMasterPage.svg`; also: `/resharper/expui/PsiAsp/AspMasterPage.svg`
- [x] `/resharper/PsiAsp/AspTag.svg`; also: `/resharper/expui/PsiAsp/AspTag.svg`
- [x] `/resharper/PsiAsp/AspUserControl.svg`; also: `/resharper/expui/PsiAsp/AspUserControl.svg`
- [x] `/resharper/PsiAsxx/Asxx.svg`; also: `/resharper/PsiAsp/AspNet.svg`, `/resharper/expui/PsiAsxx/Asxx.svg`, `/resharper/expui/PsiAsp/AspNet.svg`
- [x] `/resharper/PsiBuildScripts/Attribute.svg`
- [x] `/resharper/PsiBuildScripts/AttributeRequired.svg`
- [x] `/resharper/PsiBuildScripts/Element.svg`
- [x] `/resharper/PsiBuildScripts/Fileset.svg`
- [x] `/resharper/PsiBuildScripts/ItemGroup.svg`
- [x] `/resharper/PsiBuildScripts/Metadata.svg`
- [x] `/resharper/PsiBuildScripts/PropertyGroup.svg`
- [x] `/resharper/PsiBuildScripts/Target.svg`
- [x] `/resharper/PsiBuildScripts/UsingTask.svg`
- [x] `/resharper/PsiCSharp/AllParameters.svg`; also: `/resharper/expui/PsiCSharp/AllParameters.svg`
- [x] `/resharper/PsiCSharp/CSharpDestructor.svg`; also: `/resharper/expui/PsiCSharp/CSharpDestructor.svg`
- [x] `/resharper/PsiCSharp/CSharpIndexer.svg`; also: `/resharper/expui/PsiCSharp/CSharpIndexer.svg`
- [x] `/resharper/PsiCSharp/LocalFunction.svg`; also: `/resharper/expui/PsiCSharp/LocalFunction.svg`
- [x] `/resharper/PsiCss/Css.svg`; sister: mime/css
- [x] `/resharper/PsiCss/CssAtRule.svg`
- [x] `/resharper/PsiCss/CssClass.svg`
- [x] `/resharper/PsiCss/CssFunction.svg`
- [x] `/resharper/PsiCss/CssId.svg`
- [x] `/resharper/PsiCss/CssProperty.svg`
- [x] `/resharper/PsiCss/CssPropertyValue.svg`
- [x] `/resharper/PsiCss/CssPseudoElement.svg`
- [x] `/resharper/PsiCss/CssRuleset.svg`
- [x] `/resharper/PsiCss/CssRuleset2.svg`
- [x] `/resharper/PsiFeaturesUnsorted/AddFolder.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/AddFolder.svg`
- [x] `/resharper/PsiFeaturesUnsorted/Analyze.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/Analyze.svg`
- [x] `/resharper/PsiFeaturesUnsorted/ExpandHaircomb.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/ExpandHaircomb.svg`
- [x] `/resharper/PsiFeaturesUnsorted/FindSymbolsExternalToScope.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/FindSymbolsExternalToScope.svg`
- [x] `/resharper/PsiFeaturesUnsorted/FuncZoneGenerate.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/FuncZoneGenerate.svg`
- [x] `/resharper/PsiFeaturesUnsorted/Generate.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/Generate.svg`, `/resharper/PsiFeaturesUnsorted/GenerateQuickFix.svg`, `/resharper/expui/PsiFeaturesUnsorted/GenerateQuickFix.svg`, `/resharper/PsiFeaturesUnsorted/FuncZoneGenerateQuickFix.svg`, `/resharper/expui/PsiFeaturesUnsorted/FuncZoneGenerateQuickFix.svg`
- [x] `/resharper/PsiFeaturesUnsorted/LangInjection.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/LangInjection.svg`
- [x] `/resharper/PsiFeaturesUnsorted/LangInjectionOff.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/LangInjectionOff.svg`
- [x] `/resharper/PsiFeaturesUnsorted/Navigate.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/Navigate.svg`
- [x] `/resharper/PsiFeaturesUnsorted/NavigateToSource.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/NavigateToSource.svg`
- [x] `/resharper/PsiFeaturesUnsorted/OverrideOptions.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/OverrideOptions.svg`
- [x] `/resharper/PsiFeaturesUnsorted/OverrideOptionsBack.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/OverrideOptionsBack.svg`
- [x] `/resharper/PsiFeaturesUnsorted/Refactor.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/Refactor.svg`, `/resharper/PsiFeaturesUnsorted/RefactorQuickFix.svg`, `/resharper/expui/PsiFeaturesUnsorted/RefactorQuickFix.svg`, `/resharper/PsiFeaturesUnsorted/FuncZoneRefactoringQuickFix.svg`, `/resharper/expui/PsiFeaturesUnsorted/FuncZoneRefactoringQuickFix.svg`

## D48: ReSharper: symbols, projects and files (6 of 8)

- [x] `/resharper/PsiFeaturesUnsorted/RemoveOverlayIcon.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/RemoveOverlayIcon.svg`
- [x] `/resharper/PsiFeaturesUnsorted/RemoveUnusedRefactoring.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/RemoveUnusedRefactoring.svg`
- [x] `/resharper/PsiFeaturesUnsortedOptions/BlankLines.svg`; also: `/resharper/expui/PsiFeaturesUnsortedOptions/BlankLines.svg`
- [x] `/resharper/PsiFeaturesUnsortedOptions/Indent.svg`; also: `/resharper/expui/PsiFeaturesUnsortedOptions/Indent.svg`
- [x] `/resharper/PsiFeaturesUnsortedOptions/LineBreaks.svg`; also: `/resharper/expui/PsiFeaturesUnsortedOptions/LineBreaks.svg`
- [x] `/resharper/PsiFeaturesUnsortedOptions/MvcOptionsPage.svg`
- [x] `/resharper/PsiFeaturesUnsortedOptions/Others.svg`; also: `/resharper/expui/PsiFeaturesUnsortedOptions/Others.svg`
- [x] `/resharper/PsiFeaturesUnsortedOptions/Spaces.svg`; also: `/resharper/expui/PsiFeaturesUnsortedOptions/Spaces.svg`
- [x] `/resharper/PsiHtml/HtmlTag.svg`
- [x] `/resharper/PsiHtml/HtmlTagAttribute.svg`
- [x] `/resharper/PsiHtml/HtmlTagAttributeValue.svg`
- [x] `/resharper/PsiHtml/HtmlTagId.svg`
- [x] `/resharper/PsiIL/Il.svg`; also: `/resharper/expui/PsiIL/Il.svg`
- [x] `/resharper/PsiJavaScript/Array.svg`
- [x] `/resharper/PsiJavaScript/EcmaScript.svg`
- [x] `/resharper/PsiJavaScript/Js.svg`; also: `/resharper/expui/PsiJavaScript/Js.svg`
- [x] `/resharper/PsiJavaScript/JsFunction.svg`
- [x] `/resharper/PsiJavaScript/JsMsAjaxNs.svg`; also: `/resharper/DotTraceCore/PlainListGroupByNamespace.svg`
- [x] `/resharper/PsiJavaScript/JsParameter.svg`
- [x] `/resharper/PsiJavaScript/JsProperty.svg`
- [x] `/resharper/PsiJavaScript/JsVariable.svg`
- [x] `/resharper/PsiJavaScript/NPMpackage.svg`
- [x] `/resharper/PsiJavaScript/TsIndexer.svg`; also: `/resharper/DotCover/CoverageTreeNodeIndexer.svg`
- [x] `/resharper/PsiJavaScript/TypeScript.svg`
- [x] `/resharper/PsiMicroservices/EndpointAspnet.svg`; also: `/resharper/expui/PsiMicroservices/EndpointAspnet.svg`
- [x] `/resharper/PsiMicroservices/RouteParameterConstraint.svg`; also: `/resharper/expui/PsiMicroservices/RouteParameterConstraint.svg`
- [x] `/resharper/PsiMicroservices/RouteToken.svg`; also: `/resharper/expui/PsiMicroservices/RouteToken.svg`
- [x] `/resharper/PsiProtobuf/ProtobufOptionPage.svg`; also: `/resharper/expui/PsiProtobuf/ProtobufOptionPage.svg`
- [x] `/resharper/PsiRazor/Razor.svg`; also: `/resharper/expui/PsiRazor/Razor.svg`
- [x] `/resharper/PsiRazor/RazorHelperMethod.svg`
- [x] `/resharper/PsiRazor/RazorHelperMethodVs.svg`
- [x] `/resharper/PsiRazor/RazorSection.svg`
- [x] `/resharper/PsiRegExp/RegExp.svg`
- [x] `/resharper/PsiResx/ResxAssembly.svg`
- [x] `/resharper/PsiResx/ResxBlobValue.svg`
- [x] `/resharper/PsiResx/ResxData.svg`
- [x] `/resharper/PsiResx/ResxFileRefValue.svg`
- [x] `/resharper/PsiResx/ResxHeader.svg`
- [x] `/resharper/PsiResx/ResxRoot.svg`
- [x] `/resharper/PsiResx/ResxStringFormatValue.svg`
- [x] `/resharper/PsiResx/ResxStringValue.svg`; also: `/resharper/expui/PsiResx/ResxStringValue.svg`
- [x] `/resharper/PsiServices/HasImplementations.svg`; also: `/resharper/expui/PsiServices/HasImplementations.svg`
- [x] `/resharper/PsiServices/HasOverrides.svg`; also: `/resharper/expui/PsiServices/HasOverrides.svg`

## D49: ReSharper: symbols, projects and files (7 of 8)

- [x] `/resharper/PsiServices/Hides.svg`; also: `/resharper/expui/PsiServices/Hides.svg`
- [x] `/resharper/PsiServices/HidesAndImplements.svg`; also: `/resharper/expui/PsiServices/HidesAndImplements.svg`
- [x] `/resharper/PsiServices/Implements.svg`; also: `/resharper/expui/PsiServices/Implements.svg`
- [x] `/resharper/PsiServices/ImplementsOverDefault.svg`; also: `/resharper/PsiServices/ImplementsWithDefault.svg`, `/resharper/expui/PsiServices/ImplementsOverDefault.svg`, `/resharper/expui/PsiServices/ImplementsWithDefault.svg`
- [x] `/resharper/PsiServices/Overrides.svg`; also: `/resharper/expui/PsiServices/Overrides.svg`
- [x] `/resharper/PsiServices/OverridesAndImplements.svg`; also: `/resharper/expui/PsiServices/OverridesAndImplements.svg`
- [x] `/resharper/PsiServices/QuasiImplements.svg`; also: `/resharper/expui/PsiServices/QuasiImplements.svg`
- [x] `/resharper/PsiServices/Switch.svg`
- [x] `/resharper/PsiServices/TypeConversionHint.svg`
- [x] `/resharper/PsiSymbols/AnonymousTypeProperty.svg`; also: `/resharper/expui/PsiSymbols/AnonymousTypeProperty.svg`
- [x] `/resharper/PsiSymbols/CppSource.svg`; also: `/resharper/expui/PsiSymbols/CppSource.svg`
- [x] `/resharper/PsiSymbols/DynamicMethod.svg`; also: `/resharper/expui/PsiSymbols/DynamicMethod.svg`
- [x] `/resharper/PsiSymbols/DynamicProperty.svg`; also: `/resharper/expui/PsiSymbols/DynamicProperty.svg`
- [x] `/resharper/PsiSymbols/FileShader.svg`; also: `/resharper/expui/PsiSymbols/FileShader.svg`
- [x] `/resharper/PsiSymbols/GlobalFunction.svg`; also: `/resharper/expui/PsiSymbols/GlobalFunction.svg`
- [x] `/resharper/PsiSymbols/GlobalVariable.svg`; also: `/resharper/expui/PsiSymbols/GlobalVariable.svg`
- [x] `/resharper/PsiSymbols/Glsl.svg`; same name: `/resharper/expui/PsiSymbols/GLSL.svg`
- [x] `/resharper/PsiSymbols/Hlsl.svg`; same name: `/resharper/expui/PsiSymbols/HLSL.svg`
- [x] `/resharper/PsiSymbols/InterceptedCall.svg`; also: `/resharper/expui/PsiSymbols/InterceptedCall.svg`
- [x] `/resharper/PsiSymbols/Macro.svg`; also: `/resharper/expui/PsiSymbols/Macro.svg`
- [x] `/resharper/PsiSymbols/ModifiersLambda.svg`; also: `/resharper/expui/PsiSymbols/ModifiersLambda.svg`
- [x] `/resharper/PsiSymbols/ModifiersProtected.svg`; also: `/resharper/expui/PsiSymbols/ModifiersProtected.svg`, `/resharper/PsiSymbols/ModifiersProtectedInternal.svg`, `/resharper/expui/PsiSymbols/ModifiersProtectedInternal.svg`
- [x] `/resharper/PsiSymbols/ModifiersRead.svg` **[overlay]**; also: `/resharper/expui/PsiSymbols/ModifiersRead.svg`
- [x] `/resharper/PsiSymbols/ModifiersReadWrite.svg` **[overlay]**; also: `/resharper/expui/PsiSymbols/ModifiersReadWrite.svg`
- [x] `/resharper/PsiSymbols/ModifiersStatic.svg`; also: `/resharper/expui/PsiSymbols/ModifiersStatic.svg`
- [x] `/resharper/PsiSymbols/ModifiersVirtual.svg`; also: `/resharper/expui/PsiSymbols/ModifiersVirtual.svg`
- [x] `/resharper/PsiSymbols/Operator.svg`; also: `/resharper/expui/PsiSymbols/Operator.svg`, `/resharper/StructuralSearch/Expression.svg`, `/resharper/expui/StructuralSearch/Expression.svg`
- [x] `/resharper/PsiSymbols/Pipeline.svg`; also: `/resharper/expui/PsiSymbols/Pipeline.svg`
- [x] `/resharper/PsiSymbols/Private.svg`; also: `/resharper/expui/PsiSymbols/Private.svg`
- [x] `/resharper/PsiSymbols/Property.svg`; also: `/resharper/expui/PsiSymbols/Property.svg`
- [x] `/resharper/PsiSymbols/PropertyWrite.svg`; also: `/resharper/expui/PsiSymbols/PropertyWrite.svg`
- [x] `/resharper/PsiSymbols/Protected.svg`; also: `/resharper/expui/PsiSymbols/Protected.svg`
- [x] `/resharper/PsiSymbols/Public.svg`; also: `/resharper/expui/PsiSymbols/Public.svg`
- [x] `/resharper/PsiSymbols/Reference.svg`; also: `/resharper/expui/PsiSymbols/Reference.svg`
- [x] `/resharper/PsiSymbols/ShaderGlsl.svg`; also: `/resharper/expui/PsiSymbols/ShaderGlsl.svg`
- [x] `/resharper/PsiSymbols/ShaderHlsl.svg`; also: `/resharper/expui/PsiSymbols/ShaderHlsl.svg`
- [x] `/resharper/PsiSymbols/ShaderPass.svg`; also: `/resharper/expui/PsiSymbols/ShaderPass.svg`
- [x] `/resharper/PsiSymbols/SubShader.svg`; also: `/resharper/expui/PsiSymbols/SubShader.svg`
- [x] `/resharper/PsiSymbols/SymbolUnitTestSet.svg`; also: `/resharper/expui/PsiSymbols/SymbolUnitTestSet.svg`
- [x] `/resharper/PsiSymbols/Syntax.svg`; also: `/resharper/expui/PsiSymbols/Syntax.svg`
- [x] `/resharper/PsiSymbols/SyntheticsGroup.svg`; also: `/resharper/expui/PsiSymbols/SyntheticsGroup.svg`
- [x] `/resharper/PsiSymbols/SyntheticVariable.svg`; also: `/resharper/expui/PsiSymbols/SyntheticVariable.svg`
- [x] `/resharper/PsiSymbols/Token.svg`; also: `/resharper/expui/PsiSymbols/Token.svg`

## D50: ReSharper: symbols, projects and files (8 of 8)

- [x] `/resharper/PsiSymbols/TypeDef.svg`; also: `/resharper/expui/PsiSymbols/TypeDef.svg`
- [x] `/resharper/PsiSymbols/Typeparameter.svg`; also: `/resharper/expui/PsiSymbols/Typeparameter.svg`
- [x] `/resharper/PsiSymbols/Union.svg`; also: `/resharper/expui/PsiSymbols/Union.svg`
- [x] `/resharper/PsiSymbols/UnresolvedField.svg`; also: `/resharper/expui/PsiSymbols/UnresolvedField.svg`
- [x] `/resharper/PsiSymbols/UnresolvedMethod.svg`; also: `/resharper/expui/PsiSymbols/UnresolvedMethod.svg`
- [x] `/resharper/PsiVB/VbAnonymousMethod.svg`; also: `/resharper/expui/PsiVB/VbAnonymousMethod.svg`, `/resharper/DotCover/CoverageTreeNodeAnonymousMethod.svg`, `/resharper/expui/DotCover/CoverageTreeNodeAnonymousMethod.svg`
- [x] `/resharper/PsiVB/Vbasic.svg`; also: `/resharper/expui/PsiVB/Vbasic.svg`
- [x] `/resharper/PsiVB/VbDelegateFunction.svg`; also: `/resharper/expui/PsiVB/VbDelegateFunction.svg`
- [x] `/resharper/PsiVB/VbDelegateSub.svg`; also: `/resharper/expui/PsiVB/VbDelegateSub.svg`
- [x] `/resharper/PsiVB/VbExtensionFunction.svg`; also: `/resharper/expui/PsiVB/VbExtensionFunction.svg`
- [x] `/resharper/PsiVB/VbExtensionSub.svg`; also: `/resharper/expui/PsiVB/VbExtensionSub.svg`
- [x] `/resharper/PsiVB/VbFunction.svg`; also: `/resharper/expui/PsiVB/VbFunction.svg`
- [x] `/resharper/PsiVB/VbPropertyWithParams.svg`; also: `/resharper/expui/PsiVB/VbPropertyWithParams.svg`
- [x] `/resharper/PsiVB/VbSub.svg`; also: `/resharper/expui/PsiVB/VbSub.svg`
- [x] `/resharper/PsiWeb/AspDirective.svg`
- [x] `/resharper/PsiWeb/AspDirectiveAttribute.svg`
- [x] `/resharper/PsiWeb/AspHtmlTagAttributeValue.svg`
- [x] `/resharper/PsiXaml/PseudoClass.svg`; also: `/resharper/expui/PsiXaml/PseudoClass.svg`
- [x] `/resharper/PsiXaml/StyleClass.svg`; also: `/resharper/expui/PsiXaml/StyleClass.svg`
- [x] `/resharper/PsiXaml/XamlAttachedEvent.svg`; also: `/resharper/expui/PsiXaml/XamlAttachedEvent.svg`
- [x] `/resharper/PsiXaml/XamlAttachedProperty.svg`; also: `/resharper/expui/PsiXaml/XamlAttachedProperty.svg`
- [x] `/resharper/PsiXaml/XamlMarkupExtension.svg`; also: `/resharper/expui/PsiXaml/XamlMarkupExtension.svg`
- [x] `/resharper/PsiXaml/XamlNamespaceAlias.svg`; also: `/resharper/expui/PsiXaml/XamlNamespaceAlias.svg`
- [x] `/resharper/PsiXaml/XamlPredefinedAttributeElement.svg`; also: `/resharper/expui/PsiXaml/XamlPredefinedAttributeElement.svg`
- [x] `/resharper/PsiXaml/XamlResource.svg`; also: `/resharper/expui/PsiXaml/XamlResource.svg`
- [x] `/resharper/PsiXaml/XamlTemplateField.svg`; also: `/resharper/expui/PsiXaml/XamlTemplateField.svg`
- [x] `/resharper/Templates/FindNavigatorNext.svg`
- [x] `/resharper/Templates/FindNavigatorNextnext.svg`
- [x] `/resharper/Templates/FindNavigatorPrevious.svg`
- [x] `/resharper/Templates/FindNavigatorSearch.svg`
- [x] `/resharper/UnityGutter/HotMethod.svg`
- [x] `/resharper/UnrealBinaryFileTypes/ModuleEngine.svg`; also: `/resharper/expui/UnrealBinaryFileTypes/ModuleEngine.svg`
- [x] `/resharper/UnrealBinaryFileTypes/ModuleGame.svg`; also: `/resharper/expui/UnrealBinaryFileTypes/ModuleGame.svg`
- [x] `/resharper/UnrealBinaryFileTypes/PluginEngine.svg`; also: `/resharper/expui/UnrealBinaryFileTypes/PluginEngine.svg`
- [x] `/resharper/UnrealBinaryFileTypes/PluginGame.svg`; also: `/resharper/expui/UnrealBinaryFileTypes/PluginGame.svg`
- [x] `/resharper/UnrealBinaryFileTypes/Uasset.svg`; also: `/resharper/expui/UnrealBinaryFileTypes/Uasset.svg`
- [x] `/resharper/UnrealBinaryFileTypes/Ufont.svg`; also: `/resharper/expui/UnrealBinaryFileTypes/Ufont.svg`
- [x] `/resharper/UnrealBinaryFileTypes/Umap.svg`; also: `/resharper/expui/UnrealBinaryFileTypes/Umap.svg`
- [x] `/resharper/UnrealProject/FolderPlugins.svg`; also: `/resharper/expui/UnrealProject/FolderPlugins.svg`
- [x] `/resharper/UnrealProject/FolderSettings.svg`; also: `/resharper/expui/UnrealProject/FolderSettings.svg`
- [x] `/resharper/UnrealProject/FolderShaders.svg`; also: `/resharper/expui/UnrealProject/FolderShaders.svg`
- [x] `/resharper/UnrealProject/FolderUnrealEngine.svg`; also: `/resharper/expui/UnrealProject/FolderUnrealEngine.svg`
- [x] `/resharper/UnrealProject/FolderUnrealProject.svg`; also: `/resharper/expui/UnrealProject/FolderUnrealProject.svg`

## D51: ReSharper: common, inspections and services (1 of 11)

- [x] `/resharper/AlteringFeatu/DisplayAlphabetic.svg`
- [x] `/resharper/AlteringFeatu/DisplayByType.svg`
- [x] `/resharper/AlteringFeatu/FileHeaderText.svg`; also: `/resharper/expui/AlteringFeatu/FileHeaderText.svg`
- [x] `/resharper/AlteringFeatu/GeneratedMembers.svg`; also: `/resharper/expui/AlteringFeatu/GeneratedMembers.svg`, `/resharper/FeaturesEnvironmentOptions/GeneratedCode.svg`, `/resharper/expui/FeaturesEnvironmentOptions/GeneratedCode.svg`
- [x] `/resharper/AlteringFeatu/IconTriangle.svg`
- [x] `/resharper/Bulb/ContextAction.svg`; also: `/icons/ContextAction(RiderDay).svg`, `/resharper/expui/Bulb/ContextAction.svg`
- [x] `/resharper/Bulb/DisableBulb.svg`; also: `/resharper/expui/Bulb/DisableBulb.svg`
- [x] `/resharper/Bulb/GhostBulb.svg`; also: `/resharper/expui/Bulb/GhostBulb.svg`
- [x] `/resharper/Bulb/OptionsVS.svg`; also: `/resharper/Bulb/ContextActionVS.svg`, `/resharper/expui/Bulb/OptionsVS.svg`, `/resharper/expui/Bulb/ContextActionVS.svg`
- [x] `/resharper/Bulb/RedBulb.svg`; also: `/resharper/expui/Bulb/RedBulb.svg`
- [x] `/resharper/Bulb/RedBulbVS.svg`; also: `/resharper/expui/Bulb/RedBulbVS.svg`
- [x] `/resharper/Bulb/YellowBulb.svg`; also: `/resharper/expui/Bulb/YellowBulb.svg`
- [x] `/resharper/Bulb/YellowBulbVS.svg`; also: `/resharper/expui/Bulb/YellowBulbVS.svg`
- [x] `/resharper/CallHierarchy/Add.svg` **[overlay]**; sister: actions/symbols/add
- [x] `/resharper/CallHierarchy/CalledArrow.svg`; also: `/resharper/expui/CallHierarchy/CalledArrow.svg`
- [x] `/resharper/CallHierarchy/CalledByArrow.svg`; also: `/resharper/expui/CallHierarchy/CalledByArrow.svg`
- [x] `/resharper/CallHierarchy/CalledVirtualArrow.svg`
- [x] `/resharper/CallHierarchy/CallHierarchyRemove.svg`
- [x] `/resharper/CallHierarchy/Initializer.svg`
- [x] `/resharper/CallHierarchy/Linq.svg`
- [x] `/resharper/CallHierarchy/Raise.svg`
- [x] `/resharper/CallHierarchy/Read.svg` **[overlay]**; also: `/resharper/expui/CallHierarchy/Read.svg`
- [x] `/resharper/CallHierarchy/ReadWrite.svg` **[overlay]**; also: `/resharper/expui/CallHierarchy/ReadWrite.svg`
- [x] `/resharper/CodeInsights/InsightApi.svg`
- [x] `/resharper/CodeInsights/InsightExtension.svg`
- [x] `/resharper/CodeInsights/InsightIL.svg`
- [x] `/resharper/CodeInsights/InsightImplementation.svg`
- [x] `/resharper/CodeInsights/InsightInferredType.svg`
- [x] `/resharper/CodeInsights/InsightInstances.svg`
- [x] `/resharper/CodeInsights/InsightIssue.svg`
- [x] `/resharper/CodeInsights/InsightNavigate.svg`
- [x] `/resharper/CodeInsights/InsightReference.svg`
- [x] `/resharper/CodeInsights/InsightSize.svg`
- [x] `/resharper/CodeInsights/InsightUser.svg`
- [x] `/resharper/CodeInsights/InsightWait.svg`
- [x] `/resharper/Common/Abort.svg`; also: `/resharper/UnitTesting/Kill.svg`
- [x] `/resharper/Common/AddMissing.svg`; also: `/resharper/expui/Common/AddMissing.svg`
- [x] `/resharper/Common/AIMain12.svg` (12×12); same name: `/resharper/Common/AIMain16.svg`
- [x] `/resharper/Common/AIMain12Disabled.svg` (12×12)
- [x] `/resharper/Common/AIMenus12.svg` (12×12)
- [x] `/resharper/Common/AIStatus16.svg`

## D52: ReSharper: common, inspections and services (2 of 11)

- [x] `/resharper/Common/Appearance.svg`; also: `/resharper/expui/Common/Appearance.svg`
- [x] `/resharper/Common/Backward.svg`
- [x] `/resharper/Common/BulbYellow.svg`
- [x] `/resharper/Common/Cleanup.svg`; also: `/resharper/expui/Common/Cleanup.svg`
- [x] `/resharper/Common/ClearSearch.svg`; also: `/resharper/expui/Common/ClearSearch.svg`
- [x] `/resharper/Common/CloseTabStripItem.svg`; also: `/resharper/DotTraceCore/PlainListGroupByNone.svg`
- [x] `/resharper/Common/Clr.svg`
- [x] `/resharper/Common/CollapseAll.svg`; also: `/resharper/expui/Common/CollapseAll.svg`
- [x] `/resharper/Common/ColorSelection16x16.svg`
- [x] `/resharper/Common/Components.svg`; also: `/resharper/expui/Common/Components.svg`
- [x] `/resharper/Common/CQRS.svg`; also: `/resharper/expui/Common/CQRS.svg`
- [x] `/resharper/Common/CreateBookmark.svg`
- [x] `/resharper/Common/CreateUnitTest.svg`
- [x] `/resharper/Common/Debug.svg`; also: `/resharper/expui/Common/Debug.svg`
- [x] `/resharper/Common/DotCoverExecute.svg`
- [x] `/resharper/Common/DotMemoryExecute.svg`
- [x] `/resharper/Common/DotTraceExecute.svg`
- [x] `/resharper/Common/Duplicate.svg`; also: `/resharper/expui/Common/Duplicate.svg`
- [x] `/resharper/Common/Edit0.svg`
- [x] `/resharper/Common/ErrorLarge.svg`
- [x] `/resharper/Common/ErrorOn.svg`
- [x] `/resharper/Common/ErrorRead.svg`
- [x] `/resharper/Common/ErrorSubmit.svg`
- [x] `/resharper/Common/ExpandableMenuItemTailGlyph.svg`; also: `/resharper/expui/Common/ExpandableMenuItemTailGlyph.svg`
- [x] `/resharper/Common/ExpandAll.svg`; also: `/resharper/expui/Common/ExpandAll.svg`; sister: actions/navigation/expand-all
- [x] `/resharper/Common/FindWindow.svg`; also: `/resharper/expui/Common/FindWindow.svg`
- [x] `/resharper/Common/FlagChecked.svg`; also: `/resharper/expui/Common/FlagChecked.svg`
- [x] `/resharper/Common/FlagUnchecked.svg`; also: `/resharper/expui/Common/FlagUnchecked.svg`
- [x] `/resharper/Common/GraphML.svg`
- [x] `/resharper/Common/Hourglass.svg`; also: `/resharper/expui/Common/Hourglass.svg`
- [x] `/resharper/Common/Ignore.svg`; also: `/resharper/expui/Common/Ignore.svg`, `/resharper/UnitTesting/StatusIgnored.svg`, `/resharper/expui/UnitTesting/StatusIgnored.svg`
- [x] `/resharper/Common/Inline.svg`; also: `/resharper/expui/Common/Inline.svg`
- [x] `/resharper/Common/MenuItemCheck.svg`; also: `/resharper/expui/Common/MenuItemCheck.svg`
- [x] `/resharper/Common/MessageCritical.svg`
- [x] `/resharper/Common/MessageInfo.svg`
- [x] `/resharper/Common/MessageWarning.svg`
- [x] `/resharper/Common/Modified.svg`; also: `/resharper/expui/Common/Modified.svg`; sister: emblems/modified
- [x] `/resharper/Common/MultiChat.svg`
- [x] `/resharper/Common/NativeModule.svg`
- [x] `/resharper/Common/NativeProcess.svg`

## D53: ReSharper: common, inspections and services (3 of 11)

- [x] `/resharper/Common/PinnedTabStripItem.svg`
- [x] `/resharper/Common/Pointer.svg`; also: `/resharper/expui/Common/Pointer.svg`
- [x] `/resharper/Common/ProcessExplorer.svg`
- [x] `/resharper/Common/ProcessHierarchy.svg`
- [x] `/resharper/Common/QuickSearch.svg`; also: `/resharper/expui/Common/QuickSearch.svg`
- [x] `/resharper/Common/RasterImage.svg`
- [x] `/resharper/Common/ReSharperInProcess.svg`
- [x] `/resharper/Common/ReSharperInProcessLarge.svg` (21×21)
- [x] `/resharper/Common/ReSharperOutOfProcess.svg`
- [x] `/resharper/Common/ReSharperOutOfProcessLarge.svg` (21×21)
- [x] `/resharper/Common/ResizeCornerLeft.svg`
- [x] `/resharper/Common/ResizeCornerRight.svg` (11×11); also: `/resharper/expui/Common/ResizeCornerRight.svg`
- [x] `/resharper/Common/Save.svg`; also: `/resharper/expui/Common/Save.svg`; sister: actions/save/save
- [x] `/resharper/Common/ScanText.svg`
- [x] `/resharper/Common/Send.svg`
- [x] `/resharper/Common/SendDisabled.svg`
- [x] `/resharper/Common/ShowOverflowTabStripItems.svg`
- [x] `/resharper/Common/ShowRecentTabStripItems.svg`
- [x] `/resharper/Common/Substitute.svg`
- [x] `/resharper/Common/SuggestRefactoring.svg`
- [x] `/resharper/Common/TextSearch.svg`
- [x] `/resharper/Common/ToolWindowDebug.svg`
- [x] `/resharper/Common/Unpin.svg`; also: `/resharper/expui/Common/Unpin.svg`
- [x] `/resharper/Common/UnpinnedTabStripItem.svg`
- [x] `/resharper/Common/View.svg`; also: `/resharper/expui/Common/View.svg`
- [x] `/resharper/Common/VisualStudio.svg`; sister: apps/visual-studio
- [x] `/resharper/Common/Warning5.svg`
- [x] `/resharper/Common/XPS.svg`
- [x] `/resharper/Daemon/Recursion.svg`; also: `/resharper/expui/Daemon/Recursion.svg`
- [x] `/resharper/Daemon/RecursionInPartialCall.svg`; also: `/resharper/expui/Daemon/RecursionInPartialCall.svg`
- [x] `/resharper/Daemon/RecursionProblematic.svg`; also: `/resharper/expui/Daemon/RecursionProblematic.svg`
- [x] `/resharper/Debugger/ForceRunToCursor.svg`
- [x] `/resharper/Debugger/ForceStepInto.svg`
- [x] `/resharper/Debugger/ForceStepOver.svg`
- [x] `/resharper/Debugger/SetNextStatement.svg`; also: `/resharper/expui/Debugger/SetNextStatement.svg`
- [x] `/resharper/Debugger/SmartStepInto.svg`
- [x] `/resharper/Dfa/DfaCollection.svg`
- [x] `/resharper/Dfa/DfaFrom.svg`; also: `/resharper/expui/Dfa/DfaFrom.svg`
- [x] `/resharper/Dfa/DfaLambda.svg`
- [x] `/resharper/Dfa/DfaTo.svg`; also: `/resharper/expui/Dfa/DfaTo.svg`
- [x] `/resharper/Diagramming/ArchScrollDown.svg`
- [x] `/resharper/Diagramming/ArchScrollUp.svg`

## D54: ReSharper: common, inspections and services (4 of 11)

- [x] `/resharper/Diagramming/CollapseGraph.svg`
- [x] `/resharper/Diagramming/DiagramTypeDependency.svg`; also: `/resharper/expui/Diagramming/DiagramTypeDependency.svg`
- [x] `/resharper/Diagramming/ExpandGraph.svg`
- [x] `/resharper/Diagramming/GraphDiff.svg`
- [x] `/resharper/Diagramming/PossiblePaths.svg`
- [x] `/resharper/Diagramming/SaveGraph.svg`
- [x] `/resharper/Diagramming/ScrollLeft.svg`
- [x] `/resharper/Diagramming/ScrollRight.svg`
- [x] `/resharper/ErrorStripe/ErrorStripeError.svg`
- [x] `/resharper/ErrorStripe/errorStripeErrorPartial.svg` (13×13)
- [x] `/resharper/ErrorStripe/ErrorStripeFindNext.svg`
- [x] `/resharper/ErrorStripe/ErrorStripeInvalid.svg`
- [x] `/resharper/ErrorStripe/ErrorStripeOff.svg`
- [x] `/resharper/ErrorStripe/ErrorStripeOK.svg`
- [x] `/resharper/ErrorStripe/errorStripeOKPartial.svg` (13×13)
- [x] `/resharper/ErrorStripe/ErrorStripeRunning.svg`
- [x] `/resharper/ErrorStripe/ErrorStripeWarning.svg`
- [x] `/resharper/ErrorStripe/errorStripeWarningPartial.svg` (13×13)
- [x] `/resharper/ErrorStripe/PushToHintOff.svg` (13×13)
- [x] `/resharper/ErrorStripe/PushToHintOn.svg` (13×13)
- [x] `/resharper/FeaturesCommon/MergeOccurrencesInFeaturesCommon.svg`; also: `/resharper/expui/FeaturesCommon/MergeOccurrencesInFeaturesCommon.svg`
- [x] `/resharper/FeaturesCommon/UsageHandles.svg`
- [x] `/resharper/FeaturesCommon/UserTemplates.svg`; also: `/resharper/Services/PersonalSolutionTemplates.svg`
- [x] `/resharper/FeaturesDiagramming/Aggregation.svg`; sister: actions/uml/aggregation
- [x] `/resharper/FeaturesDiagramming/GroupingFolder.svg`
- [x] `/resharper/FeaturesDiagramming/GroupingNamespace.svg`
- [x] `/resharper/FeaturesDiagramming/GroupingNone.svg`
- [x] `/resharper/FeaturesDiagramming/Return.svg`
- [x] `/resharper/FeaturesDiagramming/TypeLayout.svg`; also: `/resharper/expui/FeaturesDiagramming/TypeLayout.svg`
- [x] `/resharper/FeaturesEnvironment/CacheNotifierGlyph.svg`
- [x] `/resharper/FeaturesEnvironment/MoveLiveTemplate.svg`
- [x] `/resharper/FeaturesEnvironment/NAEnvironment.svg`
- [x] `/resharper/FeaturesEnvironment/Tip.svg`
- [x] `/resharper/FeaturesEnvironment/TypeLayoutAlt.svg`; also: `/resharper/expui/FeaturesEnvironment/TypeLayoutAlt.svg`
- [x] `/resharper/FeaturesEnvironment/VulnerabilityCritical.svg`; also: `/resharper/expui/FeaturesEnvironment/VulnerabilityCritical.svg`
- [x] `/resharper/FeaturesEnvironment/VulnerabilityLow.svg`; also: `/resharper/expui/FeaturesEnvironment/VulnerabilityLow.svg`
- [x] `/resharper/FeaturesEnvironment/VulnerabilityMedium.svg`; also: `/resharper/expui/FeaturesEnvironment/VulnerabilityMedium.svg`
- [x] `/resharper/FeaturesEnvironmentOptions/BracesLayout.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/BracesLayout.svg`
- [x] `/resharper/FeaturesEnvironmentOptions/CodeInspections.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/CodeInspections.svg`
- [x] `/resharper/FeaturesEnvironmentOptions/CodeStyle.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/CodeStyle.svg`
- [x] `/resharper/FeaturesEnvironmentOptions/FormattingStyle.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/FormattingStyle.svg`
- [x] `/resharper/FeaturesEnvironmentOptions/GlobalAnalysis.svg`

## D55: ReSharper: common, inspections and services (5 of 11)

- [x] `/resharper/FeaturesEnvironmentOptions/NamingConvention.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/NamingConvention.svg`
- [x] `/resharper/FeaturesEnvironmentOptions/Persistence.svg`
- [x] `/resharper/FeaturesEnvironmentOptions/Quickfixes.svg`
- [x] `/resharper/FeaturesEnvironmentOptions/StringFormat.svg`
- [x] `/resharper/FeaturesEnvironmentOptions/TypeMembersLayout.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/TypeMembersLayout.svg`
- [x] `/resharper/FeaturesEnvironmentOptions/UsingDirectives.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/UsingDirectives.svg`
- [x] `/resharper/FeaturesEnvironmentOptions/ValueAnalysis.svg`; also: `/resharper/expui/FeaturesEnvironmentOptions/ValueAnalysis.svg`
- [x] `/resharper/FeaturesFinding/FindNullableWarningSuppressions.svg`; also: `/resharper/expui/FeaturesFinding/FindNullableWarningSuppressions.svg`
- [x] `/resharper/FeaturesFinding/SearchOptionsPage.svg`; also: `/resharper/expui/FeaturesFinding/SearchOptionsPage.svg`
- [x] `/resharper/FeaturesInspections/AllMembers.svg`
- [x] `/resharper/FeaturesInspections/AnonymousBookmark.svg`
- [x] `/resharper/FeaturesInspections/AnonymousBookmarkNew.svg`
- [x] `/resharper/FeaturesInspections/AnonymousBookmarkNewGray.svg`
- [x] `/resharper/FeaturesInspections/Bookmark0.svg`
- [x] `/resharper/FeaturesInspections/Bookmark1.svg`
- [x] `/resharper/FeaturesInspections/Bookmark2.svg`; also: `/resharper/DotTraceCore/UseSecondSnapshot.svg`
- [x] `/resharper/FeaturesInspections/Bookmark3.svg`
- [x] `/resharper/FeaturesInspections/Bookmark4.svg`
- [x] `/resharper/FeaturesInspections/Bookmark5.svg`
- [x] `/resharper/FeaturesInspections/Bookmark6.svg`
- [x] `/resharper/FeaturesInspections/Bookmark7.svg`
- [x] `/resharper/FeaturesInspections/Bookmark8.svg`
- [x] `/resharper/FeaturesInspections/Bookmark9.svg`
- [x] `/resharper/FeaturesInspections/Embedded.svg`
- [x] `/resharper/FeaturesInspections/Enregion.svg`
- [x] `/resharper/FeaturesInspections/ExcludeLibraryElement.svg`; also: `/resharper/expui/FeaturesInspections/ExcludeLibraryElement.svg`
- [x] `/resharper/FeaturesInspections/FileStructureToolWindow.svg`
- [x] `/resharper/FeaturesInspections/Final.svg`
- [x] `/resharper/FeaturesInspections/ImplHierarchy.svg`; also: `/resharper/expui/FeaturesInspections/ImplHierarchy.svg`
- [x] `/resharper/FeaturesInspections/InlineCollapse.svg`
- [x] `/resharper/FeaturesInspections/InlineDelete.svg`
- [x] `/resharper/FeaturesInspections/InlineExpand.svg`
- [x] `/resharper/FeaturesInspections/Invocation.svg`; also: `/resharper/expui/FeaturesInspections/Invocation.svg`
- [x] `/resharper/FeaturesInspections/LeafInterface.svg`; also: `/resharper/expui/FeaturesInspections/LeafInterface.svg`
- [x] `/resharper/FeaturesInspections/Local.svg`
- [x] `/resharper/FeaturesInspections/Outarg.svg`
- [x] `/resharper/FeaturesInspections/Outpar.svg`
- [x] `/resharper/FeaturesInspections/RaiserAccessor.svg`
- [x] `/resharper/FeaturesInspections/RemoveAllUnusedReferences.svg`
- [x] `/resharper/FeaturesInspections/RemoveSelectedReference.svg`
- [x] `/resharper/FeaturesInspections/Screw.svg`
- [x] `/resharper/FeaturesInspections/ShowUnusedReferences.svg`
- [x] `/resharper/FeaturesInspections/ToggleMembers.svg`

## D56: ReSharper: common, inspections and services (6 of 11)

- [x] `/resharper/FeaturesInspections/Unsupported.svg`
- [x] `/resharper/FeaturesInspections/VirtualMembers.svg`
- [x] `/resharper/FeaturesIntellisense/CodeCompletionPage.svg`; also: `/resharper/expui/FeaturesIntellisense/CodeCompletionPage.svg`
- [x] `/resharper/FeaturesIntellisense/CompletionAppearance.svg`; also: `/resharper/expui/FeaturesIntellisense/CompletionAppearance.svg`
- [x] `/resharper/FeaturesIntellisense/EditorOptionsPage.svg`; also: `/resharper/expui/FeaturesIntellisense/EditorOptionsPage.svg`
- [x] `/resharper/FeaturesIntellisense/IntellisenseAutopopupPage.svg`; also: `/resharper/expui/FeaturesIntellisense/IntellisenseAutopopupPage.svg`
- [x] `/resharper/FeaturesIntellisense/IntellisenseCompletingCharsPage.svg`; also: `/resharper/expui/FeaturesIntellisense/IntellisenseCompletingCharsPage.svg`
- [x] `/resharper/FeaturesIntellisense/IntellisensePage.svg`; also: `/resharper/SolBuilderDuo/SolBuilderDuoEnableHeuristics.svg`, `/resharper/expui/FeaturesIntellisense/IntellisensePage.svg`, `/resharper/expui/SolBuilderDuo/SolBuilderDuoEnableHeuristics.svg`
- [x] `/resharper/FeaturesIntellisense/NuGetIntelliSenseItem.svg`
- [x] `/resharper/FeaturesIntellisense/ParameterInfoPage.svg`; also: `/resharper/expui/FeaturesIntellisense/ParameterInfoPage.svg`
- [x] `/resharper/FeaturesInternal/CodeBehindToolWindow.svg`
- [x] `/resharper/FeaturesWebOptions/AspNetOptionPage.svg`; also: `/resharper/expui/FeaturesWebOptions/AspNetOptionPage.svg`
- [x] `/resharper/FeaturesWebOptions/CssOptionPage.svg`
- [x] `/resharper/FeaturesWebOptions/JsonOptionPage.svg`; also: `/resharper/expui/FeaturesWebOptions/JsonOptionPage.svg`
- [x] `/resharper/GrammarAndSpelling/Grammar.svg`; also: `/resharper/expui/GrammarAndSpelling/Grammar.svg`
- [x] `/resharper/GrammarAndSpelling/SpellingGeneral.svg`; also: `/resharper/SolBuilderDuo/SolBuilderDuoBuildPolicy.svg`, `/resharper/FeaturesIntellisense/IntellisenseGeneral.svg`, `/resharper/expui/GrammarAndSpelling/SpellingGeneral.svg`, `/resharper/expui/SolBuilderDuo/SolBuilderDuoBuildPolicy.svg`, `/resharper/expui/FeaturesIntellisense/IntellisenseGeneral.svg`
- [x] `/resharper/Ide/SearchResultsWindow.svg`; also: `/resharper/UnitTestingFeature/Trace.svg`
- [x] `/resharper/IntentionsAsp/MasterPage.svg`
- [x] `/resharper/LocalHistory/DiffVS.svg`
- [x] `/resharper/QuickFixesCss/QuickFixeInfo.svg`
- [x] `/resharper/RefactoringsInplace/AddedParameter.svg`
- [x] `/resharper/RefactoringsInplace/RemovedParameter.svg`
- [x] `/resharper/RegExp/Compiled.svg`; also: `/resharper/CommonFeaturesOptions/BuildScripts.svg`
- [x] `/resharper/RegExp/CultureInvariant.svg`; same name: `/resharper/Services118n/CultureInvariant.svg`, `/resharper/expui/Services118n/CultureInvariant.svg`
- [x] `/resharper/RegExp/EcmaCompliance.svg`
- [x] `/resharper/RegExp/ExplicitCapture.svg`
- [x] `/resharper/RegExp/IgnoreCase.svg`
- [x] `/resharper/RegExp/IgnorePatternWhitespace.svg`
- [x] `/resharper/RegExp/Multiline.svg`; also: `/resharper/expui/RegExp/Multiline.svg`
- [x] `/resharper/RegExp/RightToLeft.svg`; also: `/resharper/Refactorings/Subexpression.svg`
- [x] `/resharper/RegExp/SingleLine.svg`
- [x] `/resharper/ReSpeller/ReSpellerIcon.svg`; also: `/resharper/expui/ReSpeller/ReSpellerIcon.svg`, `/resharper/GrammarAndSpelling/ReSpellerIcon.svg`, `/resharper/expui/GrammarAndSpelling/ReSpellerIcon.svg`
- [x] `/resharper/RunMarkers/DebugThis.svg`; also: `/resharper/expui/RunMarkers/DebugThis.svg`
- [x] `/resharper/RunMarkers/RunThis.svg`; also: `/resharper/UnitTesting/RunTest.svg`, `/resharper/expui/RunMarkers/RunThis.svg`, `/resharper/expui/UnitTesting/RunTest.svg`
- [x] `/resharper/Services/AnalyzeThis.svg`
- [x] `/resharper/Services/Base.svg`; sister: actions/code/base

## D57: ReSharper: common, inspections and services (7 of 11)

- [x] `/resharper/Services/FileStorage.svg`
- [x] `/resharper/Services/FileTemplate.svg`
- [x] `/resharper/Services/FindResultsToolWindow.svg`
- [x] `/resharper/Services/Hierarchy.svg`; also: `/resharper/expui/Services/Hierarchy.svg`
- [x] `/resharper/Services/InspectionToolWindow.svg`
- [x] `/resharper/Services/LiveTemplate.svg`; also: `/resharper/expui/Services/LiveTemplate.svg`
- [x] `/resharper/Services/PointForExceptionsFromTracker.svg`; also: `/resharper/SolBuilderDuo/SolBuilderDuoRunningBuildWarning.svg`
- [x] `/resharper/Services/PredefinedTemplates.svg`
- [x] `/resharper/Services/Recursion2.svg`; also: `/resharper/expui/Services/Recursion2.svg`
- [x] `/resharper/Services/RecursionInFeatures.svg`
- [x] `/resharper/Services/ScopeGlobal.svg`
- [x] `/resharper/Services/ScrollDown.svg`
- [x] `/resharper/Services/ScrollUp.svg`
- [x] `/resharper/Services/SharedSolutionTemplates.svg`
- [x] `/resharper/Services/StackTraceExplorerToolWindow.svg`; also: `/resharper/expui/Services/StackTraceExplorerToolWindow.svg`
- [x] `/resharper/Services/Subtypes.svg`; also: `/resharper/expui/Services/Subtypes.svg`
- [x] `/resharper/Services/Supertypes.svg`; also: `/resharper/expui/Services/Supertypes.svg`
- [x] `/resharper/Services/SurroundTemplate.svg`; also: `/resharper/expui/Services/SurroundTemplate.svg`
- [x] `/resharper/Services/SyncCaretToView.svg`
- [x] `/resharper/Services/SyncViewToCaret.svg`
- [x] `/resharper/Services118n/BaseCulture.svg`; also: `/resharper/expui/Services118n/BaseCulture.svg`
- [x] `/resharper/Services118n/SpecificAndBaseCulture.svg`; also: `/resharper/expui/Services118n/SpecificAndBaseCulture.svg`
- [x] `/resharper/Services118n/SpecificCulture.svg`; also: `/resharper/expui/Services118n/SpecificCulture.svg`
- [x] `/resharper/ServicesAsp/AspCode.svg`
- [x] `/resharper/ServicesAsp/AspCodeDataBinding.svg`
- [x] `/resharper/ServicesAsp/AspCodeExpression.svg`
- [x] `/resharper/ServicesAsp/AspCodeHtmlEncodedDataBinding.svg`
- [x] `/resharper/ServicesAsp/AspCodeHtmlEncoding.svg`
- [x] `/resharper/ServicesAsp/AspCodeRegular.svg`
- [x] `/resharper/ServicesAsp/ScopeAsp.svg`; also: `/resharper/ServicesAspVB/ScopeAspvb.svg`, `/resharper/expui/ServicesAsp/ScopeAsp.svg`, `/resharper/ServicesAspCSharp/ScopeAspcs.svg`, `/resharper/expui/ServicesAspVB/ScopeAspvb.svg`, `/resharper/expui/ServicesAspCSharp/ScopeAspcs.svg`
- [x] `/resharper/ServicesHtml/HtmlTagAttributeIcon.svg`
- [x] `/resharper/ServicesHtml/HtmlTagAttributeValueIcon.svg`
- [x] `/resharper/ServicesHtml/HtmlTagIcon.svg`
- [x] `/resharper/ServicesNavigation/UsageArrayCreation.svg`; also: `/resharper/expui/ServicesNavigation/UsageArrayCreation.svg`
- [x] `/resharper/ServicesNavigation/UsageAttribute.svg`; also: `/resharper/expui/ServicesNavigation/UsageAttribute.svg`
- [x] `/resharper/ServicesNavigation/UsageBase.svg`; also: `/resharper/expui/ServicesNavigation/UsageBase.svg`
- [x] `/resharper/ServicesNavigation/UsageCatchClause.svg`; also: `/resharper/expui/ServicesNavigation/UsageCatchClause.svg`
- [x] `/resharper/ServicesNavigation/UsageCompilerRelated.svg`; also: `/resharper/expui/ServicesNavigation/UsageCompilerRelated.svg`
- [x] `/resharper/ServicesNavigation/UsageConstantDeclaration.svg`; also: `/resharper/expui/ServicesNavigation/UsageConstantDeclaration.svg`
- [x] `/resharper/ServicesNavigation/UsageConstraint.svg`; also: `/resharper/expui/ServicesNavigation/UsageConstraint.svg`
- [x] `/resharper/ServicesNavigation/UsageConversionType.svg`; also: `/resharper/expui/ServicesNavigation/UsageConversionType.svg`
- [x] `/resharper/ServicesNavigation/UsageDefault.svg`; also: `/resharper/expui/ServicesNavigation/UsageDefault.svg`
- [x] `/resharper/ServicesNavigation/UsageDocumentation.svg`; also: `/resharper/expui/ServicesNavigation/UsageDocumentation.svg`

## D58: ReSharper: common, inspections and services (8 of 11)

- [x] `/resharper/ServicesNavigation/UsageExtendedType.svg`; also: `/resharper/expui/ServicesNavigation/UsageExtendedType.svg`
- [x] `/resharper/ServicesNavigation/UsageExtensionMethod.svg`; also: `/resharper/expui/ServicesNavigation/UsageExtensionMethod.svg`
- [x] `/resharper/ServicesNavigation/UsageFieldTypeDeclaration.svg`; also: `/resharper/expui/ServicesNavigation/UsageFieldTypeDeclaration.svg`
- [x] `/resharper/ServicesNavigation/UsageIniFile.svg`; also: `/resharper/expui/ServicesNavigation/UsageIniFile.svg`
- [x] `/resharper/ServicesNavigation/UsageInstanceCreation.svg`; also: `/resharper/expui/ServicesNavigation/UsageInstanceCreation.svg`
- [x] `/resharper/ServicesNavigation/UsageInterface.svg`; also: `/resharper/expui/ServicesNavigation/UsageInterface.svg`
- [x] `/resharper/ServicesNavigation/UsageInUsings.svg`; also: `/resharper/expui/ServicesNavigation/UsageInUsings.svg`
- [x] `/resharper/ServicesNavigation/UsageInvocation.svg`; also: `/resharper/expui/ServicesNavigation/UsageInvocation.svg`
- [x] `/resharper/ServicesNavigation/UsageLocalVariableDeclaration.svg`; also: `/resharper/expui/ServicesNavigation/UsageLocalVariableDeclaration.svg`
- [x] `/resharper/ServicesNavigation/UsageMethod.svg`; also: `/resharper/expui/ServicesNavigation/UsageMethod.svg`
- [x] `/resharper/ServicesNavigation/UsageMethodParameterDeclaration.svg`; also: `/resharper/expui/ServicesNavigation/UsageMethodParameterDeclaration.svg`
- [x] `/resharper/ServicesNavigation/UsageNestedClassAccess.svg`; also: `/resharper/expui/ServicesNavigation/UsageNestedClassAccess.svg`
- [x] `/resharper/ServicesNavigation/UsageOther.svg`; also: `/resharper/expui/ServicesNavigation/UsageOther.svg`
- [x] `/resharper/ServicesNavigation/UsagePatternChecking.svg`; also: `/resharper/expui/ServicesNavigation/UsagePatternChecking.svg`
- [x] `/resharper/ServicesNavigation/UsagePropertyTypeDeclaration.svg`; also: `/resharper/expui/ServicesNavigation/UsagePropertyTypeDeclaration.svg`
- [x] `/resharper/ServicesNavigation/UsageRead.svg`; also: `/resharper/expui/ServicesNavigation/UsageRead.svg`
- [x] `/resharper/ServicesNavigation/UsageReadWrite.svg`; also: `/resharper/expui/ServicesNavigation/UsageReadWrite.svg`
- [x] `/resharper/ServicesNavigation/UsageRecursion.svg`; also: `/resharper/expui/ServicesNavigation/UsageRecursion.svg`
- [x] `/resharper/ServicesNavigation/UsageRecursionPartialCall.svg`; also: `/resharper/expui/ServicesNavigation/UsageRecursionPartialCall.svg`
- [x] `/resharper/ServicesNavigation/UsageRecursionProblematic.svg`; also: `/resharper/expui/ServicesNavigation/UsageRecursionProblematic.svg`
- [x] `/resharper/ServicesNavigation/UsageReturnType.svg`; also: `/resharper/expui/ServicesNavigation/UsageReturnType.svg`
- [x] `/resharper/ServicesNavigation/UsageStaticClassMemberAccess.svg`; also: `/resharper/expui/ServicesNavigation/UsageStaticClassMemberAccess.svg`
- [x] `/resharper/ServicesNavigation/UsageString.svg`; also: `/resharper/expui/ServicesNavigation/UsageString.svg`
- [x] `/resharper/ServicesNavigation/UsageStruct.svg`; also: `/resharper/expui/ServicesNavigation/UsageStruct.svg`
- [x] `/resharper/ServicesNavigation/UsageTag.svg`; also: `/resharper/expui/ServicesNavigation/UsageTag.svg`
- [x] `/resharper/ServicesNavigation/UsageTest.svg`; also: `/resharper/expui/ServicesNavigation/UsageTest.svg`
- [x] `/resharper/ServicesNavigation/UsageTupleComponent.svg`; also: `/resharper/expui/ServicesNavigation/UsageTupleComponent.svg`
- [x] `/resharper/ServicesNavigation/UsageTypeArgument.svg`; also: `/resharper/expui/ServicesNavigation/UsageTypeArgument.svg`
- [x] `/resharper/ServicesNavigation/UsageTypeConversions.svg`; also: `/resharper/expui/ServicesNavigation/UsageTypeConversions.svg`
- [x] `/resharper/ServicesNavigation/UsageTypeOf.svg`; also: `/resharper/expui/ServicesNavigation/UsageTypeOf.svg`
- [x] `/resharper/ServicesNavigation/UsageUnitTestOverlay.svg`; also: `/resharper/expui/ServicesNavigation/UsageUnitTestOverlay.svg`
- [x] `/resharper/ServicesNavigation/UsageVBHandles.svg`; also: `/resharper/expui/ServicesNavigation/UsageVBHandles.svg`, `/resharper/ServicesNavigation/UsageEventDeclaration.svg`, `/resharper/expui/ServicesNavigation/UsageEventDeclaration.svg`
- [x] `/resharper/ServicesNavigation/UsageWrite.svg`; also: `/resharper/expui/ServicesNavigation/UsageWrite.svg`
- [x] `/resharper/ServicesRazor/RazorBaseType.svg`
- [x] `/resharper/ServicesRazor/RazorCodeBlock.svg`
- [x] `/resharper/ServicesRazor/RazorImplicitExpression.svg`
- [x] `/resharper/ServicesRazor/RazorLineMarkup.svg`
- [x] `/resharper/ServicesRazor/RazorNamespaceImport.svg`
- [x] `/resharper/SolutionAnalysis/AnalysingWarnings1.svg`; also: `/resharper/SolutionAnalysis/AnalysingWarnings2.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings3.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings4.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings5.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings6.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings7.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings8.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings9.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings1.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings2.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings3.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings4.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings5.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings6.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings7.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings8.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings9.svg`
- [x] `/resharper/SolutionAnalysis/AnalysisOff.svg`; also: `/resharper/expui/SolutionAnalysis/AnalysisOff.svg`
- [x] `/resharper/SolutionAnalysis/AnalyzingErrors1.svg`; also: `/resharper/SolutionAnalysis/AnalyzingErrors2.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors3.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors4.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors5.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors6.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors7.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors8.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors9.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors1.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors2.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors3.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors4.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors5.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors6.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors7.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors8.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors9.svg`

## D59: ReSharper: common, inspections and services (9 of 11)

- [x] `/resharper/SolutionAnalysis/CacheLocked.svg`; also: `/resharper/expui/SolutionAnalysis/CacheLocked.svg`
- [x] `/resharper/SolutionAnalysis/ErrorsGroupNode.svg`
- [x] `/resharper/SolutionAnalysis/FilterIssues.svg`
- [x] `/resharper/SolutionAnalysis/FinishedWarningsSwea.svg`; also: `/resharper/expui/SolutionAnalysis/FinishedWarningsSwea.svg`
- [x] `/resharper/SolutionAnalysis/IgnoreErrors.svg`; also: `/resharper/expui/SolutionAnalysis/IgnoreErrors.svg`
- [x] `/resharper/SolutionAnalysis/InvalidError.svg`
- [x] `/resharper/SolutionAnalysis/IssueGroup.svg`
- [x] `/resharper/SolutionAnalysis/Loading1.svg`; also: `/resharper/SolutionAnalysis/Loading2.svg`, `/resharper/SolutionAnalysis/Loading3.svg`, `/resharper/SolutionAnalysis/Loading4.svg`, `/resharper/SolutionAnalysis/Loading5.svg`, `/resharper/SolutionAnalysis/Loading6.svg`, `/resharper/SolutionAnalysis/Loading7.svg`, `/resharper/SolutionAnalysis/Loading8.svg`, `/resharper/SolutionAnalysis/Loading9.svg`, `/resharper/expui/SolutionAnalysis/Loading1.svg`, `/resharper/expui/SolutionAnalysis/Loading2.svg`, `/resharper/expui/SolutionAnalysis/Loading3.svg`, `/resharper/expui/SolutionAnalysis/Loading4.svg`, `/resharper/expui/SolutionAnalysis/Loading5.svg`, `/resharper/expui/SolutionAnalysis/Loading6.svg`, `/resharper/expui/SolutionAnalysis/Loading7.svg`, `/resharper/expui/SolutionAnalysis/Loading8.svg`, `/resharper/expui/SolutionAnalysis/Loading9.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors1.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors2.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors3.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors4.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors5.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors6.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors7.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors8.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors9.svg`, `/resharper/SolutionAnalysis/CheckingForChanges1.svg`, `/resharper/SolutionAnalysis/CheckingForChanges2.svg`, `/resharper/SolutionAnalysis/CheckingForChanges3.svg`, `/resharper/SolutionAnalysis/CheckingForChanges4.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors1.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors2.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors3.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors4.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors5.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors6.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors7.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors8.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors9.svg`, `/resharper/expui/SolutionAnalysis/CheckingForChanges1.svg`, `/resharper/expui/SolutionAnalysis/CheckingForChanges2.svg`, `/resharper/expui/SolutionAnalysis/CheckingForChanges3.svg`, `/resharper/expui/SolutionAnalysis/CheckingForChanges4.svg`
- [x] `/resharper/SolutionAnalysis/ReanalyzeAllFiles.svg`; also: `/resharper/expui/SolutionAnalysis/ReanalyzeAllFiles.svg`
- [x] `/resharper/SolutionAnalysis/ReanalyzeFilesWithErrors.svg`; also: `/resharper/expui/SolutionAnalysis/ReanalyzeFilesWithErrors.svg`
- [x] `/resharper/SolutionAnalysis/ShowIgnoredErrors.svg`; also: `/resharper/expui/SolutionAnalysis/ShowIgnoredErrors.svg`
- [x] `/resharper/SolutionAnalysis/SkipFile.svg`

## D60: ReSharper: common, inspections and services (10 of 11)

- [x] `/resharper/SolutionAnalysis/SolutionAnalysisContinue.svg`
- [x] `/resharper/SolutionAnalysis/SolutionAnalysisError.svg`
- [x] `/resharper/SolutionAnalysis/SolutionAnalysisHint.svg`; also: `/resharper/expui/SolutionAnalysis/SolutionAnalysisHint.svg`
- [x] `/resharper/SolutionAnalysis/SolutionAnalysisNA.svg`
- [x] `/resharper/SolutionAnalysis/SolutionAnalysisOptions.svg`; also: `/resharper/expui/SolutionAnalysis/SolutionAnalysisOptions.svg`
- [x] `/resharper/SolutionAnalysis/SolutionAnalysisPause.svg`; also: `/resharper/expui/SolutionAnalysis/SolutionAnalysisPause.svg`
- [x] `/resharper/SolutionAnalysis/SolutionAnalysisRefresh.svg`
- [x] `/resharper/SolutionAnalysis/SolutionAnalysisSuggestion.svg`; also: `/resharper/expui/SolutionAnalysis/SolutionAnalysisSuggestion.svg`
- [x] `/resharper/SolutionAnalysis/SolutionAnalysisToolWindow.svg`
- [x] `/resharper/SolutionAnalysis/SolutionAnalysisWarning.svg`; also: `/resharper/expui/SolutionAnalysis/SolutionAnalysisWarning.svg`
- [x] `/resharper/SolutionAnalysis/UnignoreErrors.svg`; also: `/resharper/expui/SolutionAnalysis/UnignoreErrors.svg`
- [x] `/resharper/StructuralSearch/AddPattern.svg`
- [x] `/resharper/StructuralSearch/AddPlaceholder.svg`
- [x] `/resharper/StructuralSearch/EditPlaceholder.svg`
- [x] `/resharper/StructuralSearch/Identifier.svg`; also: `/resharper/expui/StructuralSearch/Identifier.svg`
- [x] `/resharper/StructuralSearch/Pattern.svg`
- [x] `/resharper/StructuralSearch/PatternsCatalogue.svg`; also: `/resharper/expui/StructuralSearch/PatternsCatalogue.svg`
- [x] `/resharper/StructuralSearch/PerformStructuralSearch.svg`
- [x] `/resharper/StructuralSearch/RemovePattern.svg`; also: `/resharper/StructuralSearch/RemovePlaceholder.svg`
- [x] `/resharper/StructuralSearch/SeverityError.svg`
- [x] `/resharper/StructuralSearch/SeverityHint.svg`
- [x] `/resharper/StructuralSearch/SeveritySuggestion.svg`
- [x] `/resharper/StructuralSearch/SeverityWarning.svg`
- [x] `/resharper/StructuralSearch/Statement.svg`; also: `/resharper/expui/StructuralSearch/Statement.svg`
- [x] `/resharper/StructuralSearch/StructuralSearchPlaceholder.svg`
- [x] `/resharper/StructuralSearch/Type.svg`; also: `/resharper/expui/StructuralSearch/Type.svg`
- [x] `/resharper/StructuralSearchServices/EditPattern.svg`
- [x] `/resharper/SystemModuleFolding/SystemModuleFolding.svg`
- [x] `/resharper/TodoItems/TodoEdit.svg`
- [x] `/resharper/TodoItems/TodoError.svg`
- [x] `/resharper/TodoItems/TodoInfo.svg`
- [x] `/resharper/TodoItems/ToDoItemsPage.svg`; also: `/resharper/expui/TodoItems/ToDoItemsPage.svg`
- [x] `/resharper/TodoItems/ToDoItemsToolWindow.svg`
- [x] `/resharper/TodoItems/TodoOptions.svg`
- [x] `/resharper/TodoItems/TodoQuestion.svg`
- [x] `/resharper/TodoItems/TodoWarning.svg`
- [x] `/resharper/TreeProgress/Progress0.svg`
- [x] `/resharper/TreeProgress/Progress1.svg`; also: `/resharper/Common/ProgressIndefinite.svg`
- [x] `/resharper/TreeProgress/Progress2.svg`
- [x] `/resharper/TreeProgress/Progress3.svg`
- [x] `/resharper/TreeProgress/Progress4.svg`

## D61: ReSharper: common, inspections and services (11 of 11)

- [x] `/resharper/TreeProgress/Progress5.svg`
- [x] `/resharper/TreeProgress/Progress6.svg`
- [x] `/resharper/TreeProgress/Progress7.svg`
- [x] `/resharper/TreeProgress/Progress8.svg`
- [x] `/resharper/TreeProgress/Progress9.svg`
- [x] `/resharper/UnitTesting/BuildPolicy.svg`; also: `/resharper/expui/UnitTesting/BuildPolicy.svg`
- [x] `/resharper/UnitTesting/Category.svg`; also: `/resharper/expui/UnitTesting/Category.svg`
- [x] `/resharper/UnitTesting/LockSession.svg`; also: `/resharper/expui/UnitTesting/LockSession.svg`
- [x] `/resharper/UnitTesting/Mstest.svg`; also: `/resharper/expui/UnitTesting/Mstest.svg`, `/resharper/VsOptionPages/VsShortcutOptionsPage.svg`, `/resharper/expui/VsOptionPages/VsShortcutOptionsPage.svg`
- [x] `/resharper/UnitTesting/Outdated.svg`; also: `/resharper/expui/UnitTesting/Outdated.svg`
- [x] `/resharper/UnitTesting/RunAborted.svg`; also: `/resharper/expui/UnitTesting/RunAborted.svg`
- [x] `/resharper/UnitTesting/RunAll.svg`; also: `/resharper/expui/UnitTesting/RunAll.svg`
- [x] `/resharper/UnitTesting/RunBroken.svg`; also: `/resharper/expui/UnitTesting/RunBroken.svg`
- [x] `/resharper/UnitTesting/RunBrokenError.svg`; also: `/resharper/expui/UnitTesting/RunBrokenError.svg`
- [x] `/resharper/UnitTesting/RunInconclusive.svg`; also: `/resharper/expui/UnitTesting/RunInconclusive.svg`
- [x] `/resharper/UnitTesting/RunningError.svg`; also: `/resharper/expui/UnitTesting/RunningError.svg`
- [x] `/resharper/UnitTesting/RunningTest.svg`; also: `/resharper/expui/UnitTesting/RunningTest.svg`
- [x] `/resharper/UnitTesting/ScrollToBottom.svg`; also: `/resharper/expui/UnitTesting/ScrollToBottom.svg`
- [x] `/resharper/UnitTesting/Session.svg`; also: `/resharper/expui/UnitTesting/Session.svg`
- [x] `/resharper/UnitTesting/StatusAborted.svg`; also: `/resharper/expui/UnitTesting/StatusAborted.svg`
- [x] `/resharper/UnitTesting/StatusBroken.svg`; also: `/resharper/expui/UnitTesting/StatusBroken.svg`
- [x] `/resharper/UnitTesting/StatusBrokenError.svg`; also: `/resharper/expui/UnitTesting/StatusBrokenError.svg`
- [x] `/resharper/UnitTesting/StatusInconclusive.svg`; also: `/resharper/expui/UnitTesting/StatusInconclusive.svg`
- [x] `/resharper/UnitTesting/StatusSuccessPassive.svg`; also: `/resharper/expui/UnitTesting/StatusSuccessPassive.svg`
- [x] `/resharper/UnitTesting/TestFixtureToolWindow.svg`; also: `/resharper/expui/UnitTesting/TestFixtureToolWindow.svg`
- [x] `/resharper/UnitTesting/TestLinker.svg`; also: `/resharper/expui/UnitTesting/TestLinker.svg`
- [x] `/resharper/UnitTesting/TestMethod.svg`; also: `/resharper/expui/UnitTesting/TestMethod.svg`
- [x] `/resharper/UnitTesting/TestMethodAborted.svg`; also: `/resharper/UnitTesting/TestFixtureAborted.svg`, `/resharper/expui/UnitTesting/TestMethodAborted.svg`, `/resharper/expui/UnitTesting/TestFixtureAborted.svg`
- [x] `/resharper/UnitTesting/TestMethodBroken.svg`; also: `/resharper/expui/UnitTesting/TestMethodBroken.svg`
- [x] `/resharper/UnitTesting/TestMethodFail.svg`; also: `/resharper/UnitTesting/TestFixtureFail.svg`, `/resharper/expui/UnitTesting/TestMethodFail.svg`, `/resharper/expui/UnitTesting/TestFixtureFail.svg`
- [x] `/resharper/UnitTesting/TestMethodIgnored.svg`; also: `/resharper/UnitTesting/TestFixtureIgnored.svg`, `/resharper/expui/UnitTesting/TestMethodIgnored.svg`, `/resharper/expui/UnitTesting/TestFixtureIgnored.svg`
- [x] `/resharper/UnitTesting/TestMethodSuccess.svg`; also: `/resharper/UnitTesting/TestFixtureSuccess.svg`, `/resharper/expui/UnitTesting/TestMethodSuccess.svg`, `/resharper/expui/UnitTesting/TestFixtureSuccess.svg`
- [x] `/resharper/UnitTesting/TestPending.svg`; also: `/resharper/expui/UnitTesting/TestPending.svg`
- [x] `/resharper/UnitTesting/TrackRun.svg`; also: `/resharper/expui/UnitTesting/TrackRun.svg`
- [x] `/resharper/UnitTesting/UnitSession.svg`; also: `/resharper/UnitTestingFeature/UnitSession.svg`
- [x] `/resharper/UnitTesting/UnitTestingOptionsPage.svg`; also: `/resharper/expui/UnitTesting/UnitTestingOptionsPage.svg`
- [x] `/resharper/UnitTesting/UnitTestRunner.svg`; also: `/resharper/expui/UnitTesting/UnitTestRunner.svg`; same name: `/resharper/UnitTestingFeature/UnitTestRunner.svg`
- [x] `/resharper/UnitTestingFeature/Fatal.svg`
- [x] `/resharper/UnitTestingFeature/Verbose.svg`
- [x] `/resharper/UnitTestingJavaScript/Jsunit.svg`
- [x] `/resharper/UnitTestingNunit/Nunit.svg`; also: `/resharper/expui/UnitTestingNunit/Nunit.svg`
- [x] `/resharper/UnitTestingXunit/Xunit.svg`; also: `/resharper/expui/UnitTestingXunit/Xunit.svg`
- [x] `/resharper/VsTest/VsTest.svg`; same name: `/resharper/UnitTestingVsTest/VsTest.svg`, `/resharper/expui/UnitTestingVsTest/VsTest.svg`

## D62: Docker, Kubernetes and cloud (1 of 3)

- [x] `/icons/autoRefresh.svg`; also: `/icons/newui/autoRefresh.svg`
- [x] `/icons/clusterRole.svg`; also: `/icons/newui/clusterRole.svg`
- [x] `/icons/clusterRoleBinding.svg`; also: `/icons/newui/clusterRoleBinding.svg`
- [x] `/icons/configMap.svg`; also: `/icons/newui/configMap.svg`
- [x] `/icons/ContainersList_2_grey.svg`; also: `/icons/expui/composeProjectStopped.svg`
- [x] `/icons/cronJobs.svg`; also: `/icons/newui/cronJobs.svg`
- [x] `/icons/customResource.svg`; also: `/icons/newui/customResource.svg`
- [x] `/icons/customResourceDefinition.svg`; also: `/icons/newui/customResourceDefinition.svg`
- [x] `/icons/customResources.svg`; also: `/icons/newui/customResources.svg`
- [x] `/icons/daemonSet.svg`; also: `/icons/newui/daemonSet.svg`
- [x] `/icons/daemonSets.svg`; also: `/icons/newui/daemonSets.svg`
- [x] `/icons/expui/dbmsInvisible.svg`; also: `/icons/newui/dbmsInvisible.svg`
- [x] `/icons/debugWithTelepresence.svg`; also: `/icons/newui/debugWithTelepresence.svg`
- [x] `/icons/defined.svg`
- [x] `/icons/Docker_toolwin.svg` (13×13); also: `/icons/expui/toolWindowDocker.svg`, `/icons/expui/toolWindowDocker@20x20.svg`
- [x] `/icons/DockerCompose.svg`; also: `/icons/DockerComposeFile.svg`, `/icons/expui/dockerCompose.svg`, `/icons/DockerComposeScaledService.svg`, `/icons/expui/dockerComposeScaledServiceUp.svg`
- [x] `/icons/DockerComposeScaledServiceStopped.svg`; also: `/icons/expui/dockerComposeScaledServiceStopped.svg`
- [x] `/icons/DockerComposeServiceStopped.svg`; also: `/icons/expui/dockerComposeServiceStopped.svg`
- [x] `/icons/dockerRegistry.svg`; also: `/icons/expui/dockerRegistry.svg`
- [x] `/icons/events.svg`; also: `/icons/newui/events.svg`
- [x] `/icons/forwardPorts.svg`; also: `/icons/newui/forwardPorts.svg`
- [x] `/icons/group.svg`; also: `/icons/newui/group.svg`
- [x] `/icons/helm.svg`; also: `/icons/newui/helm.svg`
- [x] `/icons/helmArchive.svg`; also: `/icons/newui/helmArchive.svg`
- [x] `/icons/helmChart.svg`; also: `/icons/newui/helmChart.svg`
- [x] `/icons/helmChartLock.svg`; also: `/icons/newui/helmChartLock.svg`
- [x] `/icons/helmDirectory.svg`; also: `/icons/newui/helmDirectory.svg`
- [x] `/icons/helmNotes.svg`; also: `/icons/newui/helmNotes.svg`
- [x] `/icons/helmRequirementsLock.svg`; also: `/icons/newui/helmRequirementsLock.svg`

## D63: Docker, Kubernetes and cloud (2 of 3)

- [x] `/icons/helmRequirementsYaml.svg`; also: `/icons/newui/helmRequirements.svg`
- [x] `/icons/helmUndeployable.svg`; also: `/icons/newui/helmUndeployable.svg`
- [x] `/icons/helmUpdateGutter.svg` (12×12)
- [x] `/icons/helmValues.svg`; also: `/icons/newui/helmValues.svg`
- [x] `/icons/helmValuesSchemaJson.svg`; also: `/icons/newui/helmValuesSchemaJson.svg`
- [x] `/icons/ingress.svg`; also: `/icons/newui/ingress.svg`
- [x] `/icons/jobs.svg`; also: `/icons/newui/jobs.svg`
- [x] `/icons/kubernetes_J.svg`; also: `/icons/newui/kubernetesJ.svg`
- [x] `/icons/kubernetes_Y.svg`; also: `/icons/newui/kubernetesY.svg`
- [x] `/icons/kustomize.svg`; also: `/icons/newui/kustomize.svg`
- [x] `/icons/labelsGutter.svg` (12×12)
- [x] `/icons/expui/minikube.svg`
- [x] `/icons/namespacedMark.svg`; also: `/icons/newui/namespacedMark.svg`
- [x] `/icons/newui/blankStateDataBase.svg`
- [x] `/icons/newui/blankStateDebug.svg`
- [x] `/icons/newui/blankStateForwardPorts.svg`
- [x] `/icons/newui/blankStateShowLogs.svg`
- [x] `/icons/newui/clusterError.svg`
- [x] `/icons/newui/consoleCommand.svg`
- [x] `/icons/newui/copyInvisible.svg`
- [x] `/icons/newui/customResourceDefinitionNamespace.svg`
- [x] `/icons/newui/deployment.svg`
- [x] `/icons/newui/endpoints.svg`
- [x] `/icons/newui/ephemeralContainer.svg`
- [x] `/icons/newui/ephemeralStoppedContainer.svg`
- [x] `/icons/newui/failedContainer.svg`
- [x] `/icons/newui/failedPod.svg`
- [x] `/icons/newui/failedScaled.svg`
- [x] `/icons/newui/forwardPortsInvisible.svg`
- [x] `/icons/newui/horizontalPodAutoscaler.svg`
- [x] `/icons/newui/limits.svg`

## D64: Docker, Kubernetes and cloud (3 of 3)

- [x] `/icons/newui/modStop.svg` **[overlay]**
- [x] `/icons/newui/networkPolicy.svg`
- [x] `/icons/newui/pendingScaled.svg`
- [x] `/icons/newui/persistentVolumeClaim.svg`
- [x] `/icons/newui/pod.svg`
- [x] `/icons/newui/podSecurityPolicy.svg`
- [x] `/icons/newui/quota.svg`
- [x] `/icons/newui/replicaSet.svg`
- [x] `/icons/newui/runningPod.svg`
- [x] `/icons/newui/runningPodWithErrors.svg`
- [x] `/icons/newui/serviceAccount.svg`
- [x] `/icons/newui/showInvisible.svg`
- [x] `/icons/newui/statefulSet.svg`
- [x] `/icons/newui/storageClass.svg`
- [x] `/icons/pending.svg`; also: `/icons/newui/pending.svg`
- [x] `/icons/pods.svg`; also: `/icons/newui/pods.svg`, `/icons/ContainersList_3.svg`, `/icons/expui/containersList.svg`
- [x] `/icons/expui/ppWebInvisible.svg`; also: `/icons/newui/ppWebInvisible.svg`
- [x] `/icons/PullImage.svg`; also: `/icons/expui/pullImage.svg`
- [x] `/icons/rebuildRecreate.svg`
- [x] `/icons/refreshKubernetesConfiguration.svg`; also: `/icons/newui/refreshKubernetesConfiguration.svg`
- [x] `/icons/replicaSets.svg`; also: `/icons/ContainersList_2.svg`, `/icons/newui/replicaSets.svg`, `/icons/expui/containersRunning.svg`
- [x] `/icons/roleBinding.svg`; also: `/icons/newui/roleBinding.svg`
- [x] `/icons/selectorGutter.svg` (12×12)
- [x] `/icons/started.svg`
- [x] `/icons/startResource.svg`
- [x] `/icons/statusRunning.svg` (14×14)
- [x] `/icons/succeeded.svg`; also: `/icons/newui/succeeded.svg`
- [x] `/icons/toolWindowKubernetes.svg` (13×13); also: `/icons/newui/toolWindowKubernetes.svg`, `/icons/newui/toolWindowKubernetes@20x20.svg`
- [x] `/icons/workloads.svg`; also: `/icons/ImagesList_2.svg`, `/icons/newui/workloads.svg`, `/icons/expui/imagesList.svg`

## D65: C, C++ and embedded (1 of 3)

- [x] `/icons/actionQualifiedNames.svg`; also: `/icons/expui/actionQualifiedNames.svg`
- [x] `/icons/addExecutable.svg`; also: `/icons/expui/addExecutable.svg`
- [x] `/icons/addLibrary.svg`; also: `/icons/expui/addLibrary.svg`
- [x] `/icons/addTest.svg`; also: `/icons/expui/addTest.svg`
- [x] `/icons/assocFile.svg` (12×12)
- [x] `/icons/BoostTest.svg`; also: `/icons/expui/boostTest.svg`
- [x] `/icons/CatchTest.svg`; also: `/icons/expui/catchTest.svg`
- [x] `/icons/clangdIndexerInProgress.svg` (8×8)
- [x] `/icons/clangdIndexerOff.svg` (8×8)
- [x] `/icons/clangdIndexerReady.svg` (8×8)
- [x] `/icons/expui/clangFormat.svg`
- [x] `/icons/cleanPlatformIO.svg`
- [x] `/icons/CMake.svg`; also: `/icons/expui/CMake.svg`
- [x] `/icons/CMake_Function.svg`; also: `/icons/expui/CMakeFunction.svg`
- [x] `/icons/CMake_Macro.svg`; also: `/icons/expui/CMakeMacro.svg`
- [x] `/icons/CMakeDebug.svg`; also: `/icons/expui/CMakeDebug.svg`
- [x] `/icons/CMakeLoadChanges.svg`
- [x] `/icons/CMakeToolWindow.svg` (13×13); also: `/icons/expui/CMakeToolWindow.svg`, `/icons/cmake/rider/templates/TemplateCMake.svg`, `/icons/expui/CMakeToolWindow@20x20.svg`
- [x] `/icons/codeAssistantActor.svg`; also: `/icons/expui/codeAssistantActor.svg`
- [x] `/icons/codeAssistantActorExtension.svg`; also: `/icons/expui/codeAssistantActorExtension.svg`
- [x] `/icons/codeAssistantClassExtension.svg`; also: `/icons/expui/codeAssistantClassExtension.svg`
- [x] `/icons/codeAssistantEnumExtension.svg`; also: `/icons/codeAssistantStructExtension.svg`, `/icons/expui/codeAssistantEnumExtension.svg`, `/icons/expui/codeAssistantStructExtension.svg`
- [x] `/icons/codeAssistantFieldOptional.svg`; also: `/icons/expui/codeAssistantFieldOptional.svg`
- [x] `/icons/codeAssistantFunction.svg`; also: `/icons/expui/codeAssistantFunction.svg`
- [x] `/icons/codeAssistantFunctionAbstract.svg`; also: `/icons/expui/codeAssistantFunctionAbstract.svg`
- [x] `/icons/expui/codeAssistantFunctionInvocation.svg`
- [x] `/icons/codeAssistantGlobal.svg`; also: `/icons/expui/codeAssistantGlobal.svg`
- [x] `/icons/codeAssistantLocal.svg`; also: `/icons/expui/codeAssistantLocal.svg`
- [x] `/icons/codeAssistantMacro.svg`; also: `/icons/expui/codeAssistantMacro.svg`
- [x] `/icons/codeAssistantMemberOptional.svg`; also: `/icons/expui/codeAssistantMemberOptional.svg`
- [x] `/icons/codeAssistantNamespace.svg`; also: `/icons/expui/codeAssistantNamespace.svg`

## D66: C, C++ and embedded (2 of 3)

- [x] `/icons/codeAssistantOperator.svg`; also: `/icons/expui/codeAssistantOperator.svg`
- [x] `/icons/codeAssistantParameter.svg`; also: `/icons/expui/codeAssistantParameter.svg`
- [x] `/icons/codeAssistantProperty.svg`; also: `/icons/expui/codeAssistantProperty.svg`
- [x] `/icons/codeAssistantProtocol.svg`; also: `/icons/expui/codeAssistantProtocol.svg`
- [x] `/icons/codeAssistantProtocolExtension.svg`; also: `/icons/expui/codeAssistantProtocolExtension.svg`
- [x] `/icons/compDBLoadChanges.svg`
- [x] `/icons/componentVendor.svg`
- [x] `/icons/CTest.svg`; also: `/icons/expui/cTest.svg`
- [x] `/icons/customTarget.svg`
- [x] `/icons/debugTargetComputer.svg`
- [x] `/icons/debugTargetController.svg`
- [x] `/icons/dependency.svg`; sister: actions/uml/dependency
- [x] `/icons/DoctestTest.svg`; also: `/icons/expui/docTest.svg`
- [x] `/icons/electronicBoard.svg`
- [x] `/icons/executableTarget.svg`
- [x] `/icons/framework.svg`; also: `/icons/expui/framework.svg`
- [x] `/icons/groupQualifiedName.svg`; also: `/icons/expui/groupQualifiedName.svg`
- [x] `/icons/gutterMultiArrows.svg` (12×12)
- [x] `/icons/expui/importClangFormat.svg`
- [x] `/icons/IOCFileType.svg`; also: `/icons/expui/IOCFileType.svg`
- [x] `/icons/ld.svg` (15×15); also: `/icons/expui/ld.svg`
- [x] `/icons/libraryTarget.svg`
- [x] `/icons/makefileApp.svg`; also: `/icons/expui/makefileApp.svg`
- [x] `/icons/makefileLoadChanges.svg`; also: `/icons/expui/makefileLoadChanges.svg`
- [x] `/icons/mesonReload.svg`; also: `/icons/expui/mesonReload.svg`

## D67: C, C++ and embedded (3 of 3)

- [x] `/icons/moduleTarget.svg`
- [x] `/icons/nodes/abstractMethod.svg`; also: `/icons/groovy/abstractMethod.svg`, `/icons/expui/nodes/abstractMethod.svg`, `/icons/codeAssistantMemberAbstract.svg`, `/icons/groovy/newui/abstractMethod.svg`, `/icons/expui/codeAssistantMemberAbstract.svg`
- [x] `/icons/nodes/enumVariant.svg`; also: `/icons/codeAssistantEnumConst.svg`, `/icons/expui/nodes/enumVariant.svg`, `/icons/expui/codeAssistantEnumConst.svg`
- [x] `/icons/nodes/typeAlias.svg`; also: `/icons/codeAssistantType.svg`, `/icons/expui/nodes/typeAlias.svg`, `/icons/expui/codeAssistantType.svg`
- [x] `/icons/nodes/union.svg`; also: `/icons/expui/nodes/union.svg`, `/icons/codeAssistantUnion.svg`, `/icons/expui/codeAssistantUnion.svg`
- [x] `/icons/optionCommand.svg`
- [x] `/icons/qml.svg`; also: `/icons/expui/qml.svg`
- [x] `/icons/qrc.svg`; also: `/icons/expui/qrc.svg`
- [x] `/icons/qt.svg`; also: `/icons/expui/qt.svg`
- [x] `/icons/remoteToolSet.svg`; also: `/icons/expui/remoteToolSet.svg`
- [x] `/icons/ResetMcu.svg`; also: `/icons/expui/resetMcu.svg`
- [x] `/icons/run/unrealEngineConnected.svg`; also: `/icons/expui/run/unrealEngineConnected.svg`, `/icons/expui/run/unrealEngineConnected@20x20.svg`
- [x] `/icons/run/unrealEngineDisconnected.svg`; also: `/icons/expui/run/unrealEngineDisconnected.svg`, `/icons/expui/run/unrealEngineDisconnected@20x20.svg`
- [x] `/icons/run/unrealFrameSkip.svg`; also: `/icons/expui/run/unrealFrameSkip.svg`, `/icons/expui/run/unrealFrameSkip@20x20.svg`
- [x] `/icons/run/unrealStatusOn.svg`; also: `/icons/expui/run/unrealStatusOn.svg`, `/icons/expui/run/unrealStatusOn@20x20.svg`
- [x] `/icons/run/unrealStatusPause.svg`; also: `/icons/expui/run/unrealStatusPause.svg`, `/icons/expui/run/unrealStatusPause@20x20.svg`
- [x] `/icons/run/unrealStatusPlay.svg`; also: `/icons/expui/run/unrealStatusPlay.svg`, `/icons/expui/run/unrealStatusPlay@20x20.svg`
- [x] `/icons/run/unrealStatusStop.svg`; also: `/icons/expui/run/unrealStatusStop.svg`, `/icons/expui/run/unrealStatusStop@20x20.svg`
- [x] `/icons/showCacheable.svg`; also: `/icons/OcdRunConfiguration.svg`, `/icons/expui/showCacheable.svg`, `/icons/expui/ocdRunConfiguration.svg`
- [x] `/icons/softwareFramework.svg`
- [x] `/icons/toolWindows/toolWindowUnrealLog.svg` (13×13); also: `/icons/expui/toolWindows/toolWindowUnrealLog.svg`, `/icons/expui/toolWindows/toolWindowUnrealLog@20x20.svg`

## D68: JavaScript, TypeScript and Node.js (1 of 3)

- [x] `/com/jetbrains/nodejs/icons/Navigate_inMainTree.svg`
- [x] `/com/jetbrains/nodejs/icons/nodejsTestRunner.svg`
- [x] `/com/jetbrains/nodejs/icons/OpenV8HeapSnapshot.svg`
- [x] `/com/jetbrains/nodejs/icons/OpenV8HeapSnapshot_ToolWin.svg` (13×13)
- [x] `/com/jetbrains/nodejs/icons/OpenV8ProfilingLog.svg`
- [x] `/com/jetbrains/nodejs/icons/OpenV8ProfilingLog_ToolWin.svg` (13×13)
- [x] `/icons/addToContext.svg`
- [x] `/icons/autoLayoutHorizontalBottom.svg`
- [x] `/icons/autoLayoutHorizontalCenter.svg`
- [x] `/icons/autoLayoutHorizontalTop.svg`
- [x] `/icons/autoLayoutVerticalCenter.svg`
- [x] `/icons/autoLayoutVerticalLeft.svg`
- [x] `/icons/autoLayoutVerticalRight.svg`
- [x] `/icons/classes/ActionScriptAlias.svg`; also: `/icons/expui/classes/actionScriptAlias.svg`
- [x] `/icons/classes/ActionScriptClass.svg`; also: `/icons/expui/classes/actionScriptClass.svg`
- [x] `/icons/classes/ActionScriptEnum.svg`; also: `/icons/expui/classes/actionScriptEnum.svg`
- [x] `/icons/classes/ActionScriptInterface.svg`; also: `/icons/expui/classes/actionScriptInterface.svg`
- [x] `/icons/classes/ActionScriptModule.svg`; also: `/icons/expui/classes/actionScriptModule.svg`
- [x] `/icons/classes/alias.svg`; also: `/icons/expui/classes/alias.svg`
- [x] `/icons/classes/javaScriptAlias.svg`; also: `/icons/expui/classes/javaScriptAlias.svg`
- [x] `/icons/classes/javaScriptClass.svg`; also: `/icons/expui/classes/javaScriptClass.svg`
- [x] `/icons/classes/javaScriptEnum.svg`; also: `/icons/expui/classes/javaScriptEnum.svg`

## D69: JavaScript, TypeScript and Node.js (2 of 3)

- [x] `/icons/classes/javaScriptInterface.svg`; also: `/icons/expui/classes/javaScriptInterface.svg`
- [x] `/icons/classes/javaScriptModule.svg`; also: `/icons/expui/classes/javaScriptModule.svg`
- [x] `/icons/classes/typeScript_alias.svg`; also: `/icons/expui/classes/typeScriptAlias.svg`
- [x] `/icons/classes/typescript_Enum.svg`; also: `/icons/expui/classes/typeScriptEnum.svg`
- [x] `/icons/classes/typescript_Interface.svg`; also: `/icons/expui/classes/typeScriptInterface.svg`
- [x] `/icons/classes/typescript_Module.svg`; also: `/icons/expui/classes/typeScriptModule.svg`
- [x] `/icons/classes/typeScriptClass.svg`; also: `/icons/expui/classes/typeScriptClass.svg`
- [x] `/icons/classes/XmlBackedClass.svg`; also: `/icons/expui/classes/xmlBackedClass.svg`
- [x] `/icons/component.svg`
- [x] `/icons/connecting.svg`
- [x] `/icons/disconnected.svg`
- [x] `/icons/ellipse.svg`
- [x] `/icons/frame.svg`
- [x] `/icons/instance.svg`
- [x] `/icons/jest/snapshotGutter.svg` (12×12)
- [x] `/icons/language/tsDoc.svg`
- [x] `/icons/library/jsCompact.svg`; also: `/icons/expui/library/jsCompact.svg`
- [x] `/icons/library/jsLibrary.svg`; also: `/icons/expui/library/jsLibrary.svg`
- [x] `/icons/line.svg`
- [x] `/icons/mcp.svg`
- [x] `/icons/members/typeScript_index_signature.svg`; also: `/icons/expui/members/typeScriptIndexSignature.svg`

## D70: JavaScript, TypeScript and Node.js (3 of 3)

- [x] `/icons/expui/nodejs/nodeunit.svg`
- [x] `/icons/nodejs/packageJson.svg`
- [x] `/icons/polygon.svg`
- [x] `/icons/preview.svg`; sister: actions/view/preview
- [x] `/icons/react/conditionalStatement.svg`
- [x] `/icons/react/hook.svg`
- [x] `/icons/rectangle.svg`
- [x] `/icons/row.svg`
- [x] `/icons/section.svg`
- [x] `/icons/slot.svg`
- [x] `/icons/testing/testRunnerWatch.svg`
- [x] `/icons/text.svg`
- [x] `/icons/expui/typeEngine.svg`
- [x] `/icons/expui/typeEngineDisabled.svg`
- [x] `/icons/typescript/CompileTypeScript.svg`; also: `/icons/expui/typescript/compileTypeScript.svg`
- [x] `/icons/typescript/TypeScript_Compiler.svg` (13×13); also: `/icons/expui/typescript/toolWindowTypeScript.svg`, `/icons/expui/typescript/toolWindowTypeScript@20x20.svg`
- [x] `/icons/typescript/TypeScriptServiceBasedTypeEngine.svg`
- [x] `/icons/typescript/TypeScriptServiceBasedTypeEngineOff.svg`
- [x] `/icons/typescript/TypeScriptStatusBar.svg`
- [x] `/icons/TypeScriptVue.svg`
- [x] `/icons/TypeScriptVueStatusBar.svg`
- [x] `/icons/vector.svg`

## D71: Python and notebooks (1 of 2)

- [x] `/icons/actions/runAndSelect.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/runAndSelect.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/runAndSelect.svg`
- [x] `/icons/com/intellij/python/pyproject/expui/toml.svg`
- [x] `/icons/com/intellij/python/requirements/expui/requirements.svg`
- [x] `/icons/com/jetbrains/python/packaging/addPackage.svg`
- [x] `/icons/com/jetbrains/python/packaging/changeVersion.svg`
- [x] `/icons/com/jetbrains/python/packaging/packageGray.svg`
- [x] `/icons/com/jetbrains/python/packaging/packagePipInstalled.svg`
- [x] `/icons/com/jetbrains/python/packaging/repository.svg`
- [x] `/icons/com/jetbrains/python/packaging/repositoryFailed.svg`
- [x] `/icons/com/jetbrains/python/psi/iPythonNotebook.svg`
- [x] `/icons/com/jetbrains/python/psi/nodes/cyan-dot.svg`
- [x] `/icons/com/jetbrains/python/psi/nodes/lock.svg` **[overlay]**; sister: actions/security/lock
- [x] `/icons/com/jetbrains/python/psi/nodes/red-inv-triangle.svg`
- [x] `/icons/com/jetbrains/python/psi/propertyDeleter.svg`
- [x] `/icons/com/jetbrains/python/psi/propertyGetter.svg`
- [x] `/icons/com/jetbrains/python/psi/propertySetter.svg`
- [x] `/icons/com/jetbrains/pythonCore/cython/cythonFile.svg`
- [x] `/icons/com/jetbrains/pythonCore/python/commandQueue.svg`; also: `/icons/com/jetbrains/pythonCore/python/expui/commandQueue.svg`
- [x] `/icons/com/jetbrains/pythonCore/python/condaenv.svg`; also: `/icons/com/jetbrains/pythonCore/python/expui/condaEnv.svg`
- [x] `/icons/com/jetbrains/pythonCore/python/DataView.svg` (13×13); also: `/icons/com/jetbrains/pythonCore/python/expui/sciView.svg`, `/icons/com/jetbrains/pythonCore/python/expui/sciView@20x20.svg`
- [x] `/icons/com/jetbrains/pythonCore/python/pythonClosed.svg`; also: `/icons/com/jetbrains/pythonCore/python/expui/pythonClosed.svg`, `/icons/com/intellij/python/pyproject/expui/model/pyProjectModule.svg`
- [x] `/icons/com/jetbrains/pythonCore/python/pythonConsole.svg`; also: `/icons/com/jetbrains/pythonCore/python/expui/pythonConsole.svg`
- [x] `/icons/com/jetbrains/pythonCore/python/pythonConsoleToolWindow.svg` (13×13); also: `/icons/com/jetbrains/pythonCore/python/expui/pythonConsoleToolWindow.svg`, `/icons/com/jetbrains/pythonCore/python/expui/pythonConsoleToolWindow@20x20.svg`
- [x] `/icons/com/jetbrains/pythonCore/python/pythonTests.svg`; also: `/icons/com/jetbrains/pythonCore/python/expui/pythonTests.svg`
- [x] `/icons/com/jetbrains/pythonCore/python/referencedFile.svg`
- [x] `/icons/com/jetbrains/pythonCore/python/RemoteInterpreter.svg`; also: `/icons/com/jetbrains/pythonCore/python/expui/remoteInterpreter.svg`
- [x] `/icons/fileIcon.svg`
- [x] `/icons/fileIconGreyKotlin.svg`
- [x] `/icons/fileIconRunning.svg`

## D72: Python and notebooks (2 of 2)

- [x] `/icons/jupyterVariablesToolWindow.svg`; also: `/icons/jupyterVariablesToolWindow@20x20.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/addJupyterConnection.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/addJupyterConnection.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/consoleJupyter.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/duplicateCellBelow.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/jupyterNotebook.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/jupyterNotebook.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/jupyterStatusBar.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/jupyterNotebookRunning.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/server/jupyter_waiting.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/jupyterNotebookRunning.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/jupyterProject.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/statusBarJupyter.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/jupyterRunning.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/jupyterToolWindow.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/jupyterToolWindow@20x20.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/kernel.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/kernel.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/markdownCell.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/markdownCell.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/mergeCellAbove.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/mergeCellAbove.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/mergeCellBelow.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/mergeCellBelow.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/mergeCells.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/mergeCells.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/restartKernel.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/restartKernel.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/runAndAdd.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/runAndAdd.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/runningPythonNotebook.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/runningPythonNotebook.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/server/jupyter_busy.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/server/jupyter_error.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/server/jupyter_stopped.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/splitCell.svg` (16×18); also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/splitCell.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/sqlCell.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/sqlCell.svg`
- [x] `/icons/org.jetbrains.plugins.notebooks.jupyter/toolWindowJupyter.svg` (13×13)
- [x] `/icons/process.svg`
- [x] `/icons/processHeavy.svg`
- [x] `/icons/processMedium.svg`
- [x] `/icons/resultIncorrect.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/resultIncorrect.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/resultIncorrect.svg`
- [x] `/icons/toolWindowIcon.svg`
- [x] `/images/intellij/python/pytools/frontend/expui/install.svg`
- [x] `/images/intellij/python/pytools/frontend/expui/upgrade.svg`; sister: emblems/upgrade
- [x] `/images/intellij/python/venv/common/expui/virtualEnv.svg`

## D73: Go, Rust, Kotlin, Groovy and other languages (1 of 2)

- [x] `/icons/cargo.svg`; also: `/icons/expui/cargo.svg`
- [x] `/icons/cargoGenerate.svg`; also: `/icons/expui/cargoGenerate.svg`
- [x] `/icons/cargoLock.svg`; also: `/icons/expui/cargoLock.svg`
- [x] `/icons/CPU.svg`; sister: devices/cpu
- [x] `/icons/externalLinter.svg`; also: `/icons/expui/externalLinter.svg`
- [x] `/icons/gearOff.svg`
- [x] `/icons/go_template.svg`; also: `/icons/expui/goTemplate.svg`
- [x] `/icons/goMod.svg`; also: `/icons/expui/goMod.svg`
- [x] `/icons/goSum.svg`; also: `/icons/expui/goSum.svg`
- [x] `/icons/goWork.svg`; also: `/icons/expui/goWork.svg`
- [x] `/icons/groovy/abstractField.svg`; also: `/icons/groovy/newui/abstractField.svg`
- [x] `/icons/groovy/abstractProperty.svg`; also: `/icons/groovy/newui/abstractProperty.svg`
- [x] `/icons/groovy/annotationType.svg`; also: `/icons/groovy/newui/annotationType.svg`
- [x] `/icons/groovy/classInitializer.svg`; also: `/icons/groovy/newui/classInitializer.svg`
- [x] `/icons/groovy/gant_16x16.svg`
- [x] `/icons/groovy/gant_sdk.svg`
- [x] `/icons/groovy/gant_target.svg`
- [x] `/icons/groovy/groovy_13x13.svg` (13×13)
- [x] `/icons/groovy/property.svg`; also: `/icons/groovy/newui/property.svg`
- [x] `/icons/groovy/record.svg`; also: `/icons/groovy/newui/record.svg`
- [x] `/icons/importAlias.svg`; also: `/icons/expui/importAlias.svg`
- [x] `/icons/nodes/abstractConstant.svg`; also: `/icons/expui/nodes/abstractConstant.svg`
- [x] `/icons/nodes/abstractFunction.svg`; also: `/icons/expui/nodes/abstractFunction.svg`
- [x] `/icons/nodes/abstractTypeAlias.svg`; also: `/icons/expui/nodes/abstractTypeAlias.svg`
- [x] `/icons/nodes/impl.svg`; also: `/icons/expui/nodes/impl.svg`
- [x] `/icons/nodes/macro.svg`; also: `/icons/expui/nodes/macro.svg`
- [x] `/icons/nodes/macro2.svg`; also: `/icons/expui/nodes/macro2.svg`
- [x] `/icons/nodes/macroP.svg`; also: `/icons/expui/nodes/macroP.svg`
- [x] `/icons/nodes/static.svg`; also: `/icons/expui/nodes/static.svg`; sister: actions/code/static
- [x] `/icons/nodes/trait.svg`; also: `/icons/expui/nodes/trait.svg`; same name: `/icons/groovy/trait.svg`, `/icons/groovy/newui/trait.svg`
- [x] `/icons/expui/nodes/unsafeAbstractFunction.svg`
- [x] `/icons/expui/nodes/unsafeAbstractMethod.svg`
- [x] `/icons/expui/nodes/unsafeFunction.svg`
- [x] `/icons/expui/nodes/unsafeMethod.svg`
- [x] `/icons/recordDebug.svg`; also: `/icons/expui/recordDebug.svg`
- [x] `/icons/remoteDebug.svg`; also: `/icons/expui/remoteDebug.svg`
- [x] `/icons/resumeReverse.svg`; also: `/icons/expui/resumeReverse.svg`
- [x] `/icons/runApplication.svg`; also: `/icons/expui/runApplication.svg`
- [x] `/icons/runTest.svg`; also: `/icons/expui/runTest.svg`
- [x] `/icons/rust.svg`; also: `/icons/expui/rust.svg`, `/icons/toolWindow.svg`, `/icons/expui/toolWindow.svg`, `/icons/expui/rust@20x20.svg`

## D74: Go, Rust, Kotlin, Groovy and other languages (2 of 2)

- [x] `/icons/rustBuild.svg`; also: `/icons/expui/rustBuild.svg`
- [x] `/icons/rustDocs.svg`; also: `/icons/expui/rustDocs.svg`
- [x] `/icons/rustReload.svg`; also: `/icons/expui/rustReload.svg`
- [x] `/icons/rustRepl.svg`; also: `/icons/expui/rustRepl.svg`
- [x] `/icons/targetBench.svg`; also: `/icons/expui/targetBench.svg`
- [x] `/icons/targetBin.svg`; also: `/icons/expui/targetBin.svg`
- [x] `/icons/targetCustomBuild.svg`; also: `/icons/expui/targetCustomBuild.svg`
- [x] `/icons/targetExample.svg`; also: `/icons/expui/targetExample.svg`
- [x] `/icons/targetLib.svg`; also: `/icons/expui/targetLib.svg`
- [x] `/icons/targets.svg`; also: `/icons/expui/targets.svg`
- [x] `/icons/targetTest.svg`; also: `/icons/expui/targetTest.svg`
- [x] `/icons/vendor.svg`; also: `/icons/expui/vendor.svg`
- [x] `/icons/wasmPack.svg`; also: `/icons/expui/wasmPack.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/abstract_extension_function.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/abstractExtensionFunction.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/actual.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/actual.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/annotationKotlin.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/annotationKotlin.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/classInitializerKotlin.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/classInitializerKotlin.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/dslMarkerAnnotation.svg` (12×12)
- [x] `/org/jetbrains/kotlin/idea/icons/expect.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/expect.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/field_variable.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/fieldVariable.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/fir.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/kotlin13.svg` (13×13); also: `/org/jetbrains/kotlin/idea/icons/expui/kotlinToolWindow.svg`, `/org/jetbrains/kotlin/idea/icons/expui/kotlinToolWindow@20x20.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/kotlin_js.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/kotlinJs.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/kotlin_multiplatform_project.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/kotlin_native.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/kotlinNative.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/lambda.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/lambda.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/loadScriptConfiguration.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/loadScriptConfiguration.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/objectKotlin.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/objectKotlin.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/suspendCall.svg` (12×12)
- [x] `/org/jetbrains/kotlin/idea/icons/expui/suspendDeclaration.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/expui/suspendFunction.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/expui/suspendMethod.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/typeAlias.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/typeAlias.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/wizard/android.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/android.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/wizard/ios.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/wizard/jvm.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/jvm.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/wizard/macOS.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/wizard/multiplatform.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/multiplatform.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/wizard/multiplatformLibrary.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/multiplatformLibrary.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/wizard/multiplatformMobile.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/multiplatformMobile.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/wizard/multiplatformMobileLibrary.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/multiplatformMobileLibrary.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/wizard/native.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/wizard/native.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/wizard/windows.svg`; sister: logos/windows

## D75: Java and build tools (1 of 3)

- [x] `/icons/abstract_advice.svg`; also: `/icons/expui/abstractAdvice.svg`; same name: `/icons/gutter/abstract_advice.svg`
- [x] `/icons/add-db-from-config.svg` (12×12); also: `/icons/expui/add-db-from-config.svg`
- [x] `/icons/after_advice.svg`; also: `/icons/expui/afterAdvice.svg`
- [x] `/icons/after_returning_advice.svg`; also: `/icons/expui/afterReturningAdvice.svg`
- [x] `/icons/after_throwing_advice.svg`; also: `/icons/expui/afterThrowingAdvice.svg`
- [x] `/icons/around_advice.svg`; also: `/icons/expui/aroundAdvice.svg`
- [x] `/icons/attributeId.svg`; also: `/icons/newui/attributeId.svg`, `/icons/javaee/persistenceId.svg`, `/icons/javaee/newui/persistenceId.svg`
- [x] `/icons/before_advice.svg`; also: `/icons/expui/beforeAdvice.svg`
- [x] `/icons/cdi/bean.svg`; also: `/icons/javaee/ejb.svg`, `/icons/cdi/newui/bean.svg`; same name: `/icons/cdi/gutter/bean.svg`
- [x] `/icons/cdi/beanFactory.svg`; also: `/icons/cdi/newui/beanFactory.svg`; same name: `/icons/cdi/gutter/beanFactory.svg`
- [x] `/icons/cdi/beanInfrastructure.svg`; also: `/icons/cdi/newui/beanInfrastructure.svg`; same name: `/icons/cdi/gutter/beanInfrastructure.svg`
- [x] `/icons/cdi/beanMethod.svg`; also: `/icons/cdi/newui/beanMethod.svg`; same name: `/icons/cdi/gutter/beanMethod.svg`
- [x] `/icons/cdi/beanProperty.svg`; also: `/icons/cdi/newui/beanProperty.svg`; same name: `/icons/cdi/gutter/beanProperty.svg`
- [x] `/icons/cdi/cdi.svg`; also: `/icons/cdi/newui/cdi.svg`; same name: `/icons/cdi/gutter/cdi.svg`
- [x] `/icons/cdi/cdiToolWindow.svg` (13×13); also: `/icons/cdi/newui/cdiToolWindow.svg`, `/icons/cdi/newui/cdiToolWindow@20x20.svg`
- [x] `/icons/cdi/decorator.svg`; also: `/icons/cdi/newui/decorator.svg`
- [x] `/icons/cdi/deployments.svg`; also: `/icons/cdi/newui/deployments.svg`; same name: `/icons/cdi/gutter/deployments.svg`
- [x] `/icons/cdi/gutter/configurationScan.svg` (12×12)
- [x] `/icons/cdi/gutter/scheduledEvent.svg` (12×12)
- [x] `/icons/cdi/gutter/scheduledEventRun.svg` (12×12)
- [x] `/icons/cdi/interceptors.svg`; also: `/icons/cdi/newui/interceptors.svg`; same name: `/icons/cdi/gutter/interceptors.svg`
- [x] `/icons/cdi/listener.svg`; also: `/icons/cdi/newui/listener.svg`; same name: `/icons/cdi/gutter/listener.svg`
- [x] `/icons/cdi/newui/publisher.svg`; same name: `/icons/cdi/gutter/publisher.svg`
- [x] `/icons/cdi/newui/showAutowiredCandidates.svg`; same name: `/icons/cdi/gutter/showAutowiredCandidates.svg`
- [x] `/icons/cdi/newui/showAutowiredDependencies.svg`; same name: `/icons/cdi/gutter/showAutowiredDependencies.svg`
- [x] `/icons/cdi/newui/showCacheable.svg`; same name: `/icons/cdi/gutter/showCacheable.svg`
- [x] `/icons/config.svg`; also: `/icons/expui/config.svg`
- [x] `/icons/converter.svg`; also: `/icons/jsf/converter.svg`, `/icons/newui/converter.svg`, `/icons/jsf/newui/converter.svg`
- [x] `/icons/ejb_artifact.svg`; also: `/icons/newui/ejbArtifact.svg`
- [x] `/icons/embeddable.svg`; also: `/icons/newui/embeddable.svg`, `/icons/javaee/persistenceEmbeddable.svg`, `/icons/javaee/newui/persistenceEmbeddable.svg`
- [x] `/icons/endpointsAction.svg`; also: `/icons/expui/endpoints.svg`, `/icons/toolWindowEndpoints.svg`, `/icons/expui/endpoints@20x20.svg`
- [x] `/icons/from_arrow.svg`; also: `/icons/expui/fromArrow.svg`
- [x] `/icons/gradients.svg`
- [x] `/icons/gradleLoadChanges.svg`; also: `/icons/expui/gradleLoadChanges.svg`
- [x] `/icons/gradleNavigate.svg`; also: `/icons/expui/gradleNavigate.svg`
- [x] `/icons/gradleSubproject.svg`
- [x] `/icons/gutter/introduction.svg` (12×12)
- [x] `/icons/gutter/messageQueueReceiver.svg` (12×12)
- [x] `/icons/javaee/application_xml.svg`; also: `/icons/javaee/newui/applicationXml.svg`

## D76: Java and build tools (2 of 3)

- [x] `/icons/javaee/buildOnFrameDeactivation.svg`; also: `/icons/javaee/newui/buildOnFrameDeactivation.svg`
- [x] `/icons/javaee/ejb-jar_xml.svg`; also: `/icons/javaee/newui/ejb-jarXml.svg`
- [x] `/icons/javaee/ejbBusinessMethod.svg`; also: `/icons/javaee/newui/ejbBusinessMethod.svg`
- [x] `/icons/javaee/ejbClass.svg`; also: `/icons/javaee/newui/ejbClass.svg`
- [x] `/icons/javaee/ejbCmpField.svg`; also: `/icons/javaee/newui/ejbCmpField.svg`
- [x] `/icons/javaee/ejbCmrField.svg`; also: `/icons/javaee/newui/ejbCmrField.svg`
- [x] `/icons/javaee/ejbCreateMethod.svg`; also: `/icons/javaee/newui/ejbCreateMethod.svg`
- [x] `/icons/javaee/ejbFinderMethod.svg`; also: `/icons/javaee/newui/ejbFinderMethod.svg`
- [x] `/icons/javaee/ejbModule.svg`; also: `/icons/javaee/newui/ejbModule.svg`
- [x] `/icons/javaee/ejbPrimaryKeyClass.svg`; also: `/icons/javaee/newui/ejbPrimaryKeyClass.svg`
- [x] `/icons/javaee/ejbReference.svg`; also: `/icons/javaee/newui/ejbReference.svg`
- [x] `/icons/javaee/embeddedAttributeOverlay.svg`; also: `/icons/javaee/newui/embeddedAttributeOverlay.svg`; same name: `/icons/javaee/gutter/embeddedAttributeOverlay.svg`
- [x] `/icons/javaee/entityBean.svg`; also: `/icons/javaee/newui/entityBean.svg`
- [x] `/icons/javaee/gutter/persistenceAttribute.svg` (12×12)
- [x] `/icons/javaee/gutter/persistenceEmbeddable.svg` (12×12)
- [x] `/icons/javaee/gutter/persistenceEntity.svg` (12×12)
- [x] `/icons/javaee/gutter/persistenceId.svg` (12×12)
- [x] `/icons/javaee/gutter/persistenceMappedSuperclass.svg` (12×12)
- [x] `/icons/javaee/gutter/persistenceRelationship.svg` (12×12)
- [x] `/icons/javaee/inheritedAttributeOverlay.svg`; also: `/icons/javaee/newui/inheritedAttributeOverlay.svg`
- [x] `/icons/javaee/interceptorClass.svg`; also: `/icons/javaee/newui/interceptorClass.svg`
- [x] `/icons/javaee/interceptorMethod.svg`; also: `/icons/javaee/newui/interceptorMethod.svg`
- [x] `/icons/javaee/JavaeeAppModule.svg`; also: `/icons/javaee/newui/javaeeAppModule.svg`; same name: `/icons/javaee/gutter/javaeeAppModule.svg`
- [x] `/icons/javaee/jpaFacet.svg`; also: `/icons/javaee/newui/jpaFacet.svg`; same name: `/icons/javaee/gutter/jpaFacet.svg`
- [x] `/icons/javaee/messageBean.svg`; also: `/icons/javaee/newui/messageBean.svg`
- [x] `/icons/javaee/persistenceIdRelationship.svg`; also: `/icons/javaee/newui/persistenceIdRelationship.svg`; same name: `/icons/javaee/gutter/persistenceIdRelationship.svg`
- [x] `/icons/javaee/remote.svg`; also: `/icons/javaee/newui/remote.svg`
- [x] `/icons/javaee/sessionBean.svg`; also: `/icons/javaee/newui/sessionBean.svg`
- [x] `/icons/javaee/web_xml.svg`; also: `/icons/javaee/newui/webXml.svg`
- [x] `/icons/javaee_artifact.svg`; also: `/icons/newui/javaeeArtifact.svg`
- [x] `/icons/javaeeToolWindow.svg` (13×13); also: `/icons/newui/javaeeToolWindow.svg`, `/icons/newui/javaeeToolWindow@20x20.svg`
- [x] `/icons/jpaConsoleToolWindow.svg` (13×13); also: `/icons/newui/jpaConsoleToolWindow.svg`, `/icons/newui/jpaConsoleToolWindow@20x20.svg`
- [x] `/icons/jpaToolWindow.svg` (13×13); also: `/icons/ormToolWindow.svg`, `/icons/newui/jpaToolWindow.svg`, `/icons/newui/ormToolWindow.svg`, `/icons/newui/jpaToolWindow@20x20.svg`, `/icons/newui/ormToolWindow@20x20.svg`
- [x] `/icons/jsf/component.svg`; also: `/icons/jsf/newui/component.svg`
- [x] `/icons/jsf/validator.svg`; also: `/icons/jsf/newui/validator.svg`
- [x] `/icons/mappedSuperclass.svg`; also: `/icons/newui/mappedSuperclass.svg`, `/icons/javaee/persistenceMappedSuperclass.svg`, `/icons/javaee/newui/persistenceMappedSuperclass.svg`

## D77: Java and build tools (3 of 3)

- [x] `/icons/mavenBind.svg`; also: `/icons/expui/mavenBind.svg`
- [x] `/icons/mavenBindChecksum.svg`; also: `/icons/expui/mavenBindChecksum.svg`
- [x] `/icons/mavenChecksum.svg`; also: `/icons/expui/mavenChecksum.svg`
- [x] `/icons/nodes/lombokClass.svg`; also: `/icons/expui/nodes/lombokClass.svg`
- [x] `/icons/nodes/lombokField.svg`; also: `/icons/expui/nodes/lombokField.svg`
- [x] `/icons/nodes/lombokMethod.svg`; also: `/icons/expui/nodes/lombokMethod.svg`
- [x] `/icons/persistenceUnit.svg`; also: `/icons/newui/persistenceUnit.svg`, `/icons/javaee/persistenceUnit.svg`, `/icons/javaee/newui/persistenceUnit.svg`
- [x] `/icons/pointcut.svg`; also: `/icons/expui/pointcut.svg`
- [x] `/icons/relationship.svg`; also: `/icons/newui/relationship.svg`, `/icons/javaee/persistenceRelationship.svg`, `/icons/javaee/newui/persistenceRelationship.svg`
- [x] `/icons/source-icon.svg`
- [x] `/icons/standardBasic.svg`; also: `/icons/attributeBasic.svg`, `/icons/newui/standardBasic.svg`, `/icons/newui/attributeBasic.svg`, `/icons/javaee/persistenceAttribute.svg`, `/icons/javaee/newui/persistenceAttribute.svg`
- [x] `/icons/to_arrow.svg`; also: `/icons/expui/toArrow.svg`
- [x] `/icons/toggleCycles.svg`
- [x] `/icons/toolWindowDsm.svg` (13×13)
- [x] `/icons/web/requestMapping.svg`; also: `/icons/web/newui/requestMapping.svg`; same name: `/icons/web/gutter/requestMapping.svg`
- [x] `/icons/web/webModule.svg`; also: `/icons/web/newui/webModule.svg`; same name: `/icons/web/gutter/webModule.svg`
- [x] `/icons/web/xmlService.svg`; also: `/icons/web/newui/xmlService.svg`
- [x] `/icons/web_artifact.svg`; also: `/icons/newui/webArtifact.svg`
- [x] `/images/childrenProjects.svg` (12×12); also: `/images/expui/build/mavenChildrenProjects.svg`
- [x] `/images/mavenLoadChanges.svg`; also: `/images/expui/build/mavenLoadChanges.svg`
- [x] `/images/mavenModule.svg`; also: `/images/modulesClosed.svg`, `/images/profilesClosed.svg`, `/images/mavenRepoFolder.svg`, `/images/expui/build/mavenModule.svg`, `/images/expui/build/mavenProfiles.svg`
- [x] `/images/mavenPlugin.svg`; also: `/images/expui/build/mavenPlugin.svg`
- [x] `/images/parentProject.svg` (12×12); also: `/images/expui/build/mavenParentProjects.svg`
- [x] `/images/pluginGoal.svg`; also: `/images/mavenRepoRemote.svg`, `/images/expui/build/mavenPluginGoal.svg`
- [x] `/images/updateFolders.svg`; also: `/images/expui/build/updateFolders.svg`
- [x] `/resources/icons/beanValidation.svg`; also: `/resources/icons/constraintValidator.svg`, `/resources/icons/expui/constraintValidator.svg`; same name: `/resources/icons/gutter/beanValidation.svg`
- [x] `/resources/icons/bvToolWindow.svg` (13×13); also: `/resources/icons/expui/toolWindowBeanValidator.svg`, `/resources/icons/expui/toolWindowBeanValidator@20x20.svg`
- [x] `/resources/icons/constraintMappings.svg`; also: `/resources/icons/expui/constraintMappings.svg`
- [x] `/resources/icons/constraints.svg`; also: `/resources/icons/expui/constraints.svg`
- [x] `/resources/icons/fieldInXml.svg`; also: `/resources/icons/expui/fieldInXml.svg`
- [x] `/resources/icons/getterInXml.svg`; also: `/resources/icons/expui/getterInXml.svg`
- [x] `/resources/icons/libAnnotation.svg`; also: `/resources/icons/expui/libAnnotation.svg`
- [x] `/resources/icons/libValidator.svg`; also: `/resources/icons/expui/libValidator.svg`

## D78: Spring

- [x] `/icons/expui/gutter/conditionError.svg` (14×14)
- [x] `/icons/expui/gutter/conditionSuccess.svg` (14×14)
- [x] `/icons/gutter/liveBean.svg` (12×12); also: `/icons/gutter/autowiredLiveBean.svg`
- [x] `/icons/expui/gutter/liveError.svg` (14×14)
- [x] `/icons/expui/gutter/liveSuccess.svg` (14×14)
- [x] `/icons/packageInternal.svg`
- [x] `/icons/packageNested.svg`
- [x] `/icons/packagePublic.svg`
- [x] `/icons/SpringBoot_Overlay.svg`; also: `/icons/expui/springBootOverlay.svg`
- [x] `/icons/SpringBootEndpoint.svg`; same name: `/icons/expui/springBootEndpoint.svg`
- [x] `/icons/SpringBootHealth.svg`; same name: `/icons/expui/springBootHealth.svg`
- [x] `/icons/springCloud.svg`; also: `/icons/expui/springCloud.svg`
- [x] `/icons/springCloudFileSet.svg`; also: `/icons/expui/springCloudFileSet.svg`
- [x] `/icons/springCloudStream.svg`; also: `/icons/expui/springCloudStream.svg`
- [x] `/icons/springCloudStreamFileSet.svg`; also: `/icons/expui/springCloudStreamFileSet.svg`
- [x] `/icons/SpringIntegration.svg`; also: `/icons/expui/springIntegration.svg`
- [x] `/icons/springRepositoryRun.svg` (12×12); also: `/icons/expui/springRepositoryRun.svg`
- [x] `/icons/expui/springRepositoryRunMongo.svg` (14×14)
- [x] `/icons/SpringSecurity.svg`; same name: `/icons/expui/springSecurity.svg`
- [x] `/icons/WebOverlay.svg` **[overlay]**; also: `/icons/expui/webOverlay.svg`

## D79: JPA (1 of 2)

- [x] `/icons/addChangelog.svg`; also: `/icons/newui/addChangelog.svg`
- [x] `/icons/addChangeset.svg`; also: `/icons/newui/addChangeset.svg`
- [x] `/icons/changeset.svg`; also: `/icons/newui/changeset.svg`
- [x] `/icons/createColumn.svg`; also: `/icons/newui/createColumn.svg`
- [x] `/icons/createConstraint.svg`; also: `/icons/newui/createConstraint.svg`
- [x] `/icons/createIndex.svg`; also: `/icons/newui/createIndex.svg`
- [x] `/icons/createSequence.svg`; also: `/icons/newui/createSequence.svg`
- [x] `/icons/createTable.svg`; also: `/icons/newui/createTable.svg`
- [x] `/icons/ddlScripts.svg`; also: `/icons/newui/ddlScripts.svg`
- [x] `/icons/diffLiquibaseChangelog.svg`; also: `/icons/newui/diffLiquibaseChangelog.svg`
- [x] `/icons/dropColumn.svg`; also: `/icons/newui/dropColumn.svg`
- [x] `/icons/dropConstraint.svg`; also: `/icons/newui/dropConstraint.svg`
- [x] `/icons/dropIndex.svg`; also: `/icons/newui/dropIndex.svg`
- [x] `/icons/dropSequence.svg`; also: `/icons/newui/dropSequence.svg`
- [x] `/icons/dropTable.svg`; also: `/icons/newui/dropTable.svg`
- [x] `/icons/EJB_QL.svg`; also: `/icons/JPA_QL.svg`, `/icons/Hibernate_QL.svg`, `/icons/EclispeLink_QL.svg`, `/icons/newui/jpaQueryFile.svg`
- [x] `/icons/include.svg`; also: `/icons/newui/include.svg`
- [x] `/icons/initLiquibaseChangelog.svg`; also: `/icons/newui/initLiquibaseChangelog.svg`
- [x] `/icons/liquibaseSnapshot.svg`; also: `/icons/newui/liquibaseSnapshot.svg`
- [x] `/icons/liquibaseUpdate.svg`; also: `/icons/newui/liquibaseUpdate.svg`
- [x] `/icons/mainChangelog.svg`; also: `/icons/newui/mainChangelog.svg`
- [x] `/icons/moveToAnotherChangelog.svg`; also: `/icons/newui/moveToAnotherChangelog.svg`
- [x] `/icons/newui/relations/manyToMany.svg`
- [x] `/icons/newui/relations/manyToOne.svg`
- [x] `/icons/newui/renameConstraint.svg`

## D80: JPA (2 of 2)

- [x] `/icons/newui/spring_data/customRepositoryMethod.svg`
- [x] `/icons/newui/spring_data/modifyingRepositoryMethod.svg`
- [x] `/icons/newui/spring_data/transientEntityAttribute.svg`
- [x] `/icons/relations/embedded.svg`; also: `/icons/newui/relations/embedded.svg`
- [x] `/icons/relations/referenceBy.svg`; also: `/icons/newui/relations/referenceBy.svg`
- [x] `/icons/relations/referenceTo.svg`; also: `/icons/newui/relations/referenceTo.svg`
- [x] `/icons/relations/toMany.svg`; also: `/icons/newui/relations/toMany.svg`, `/icons/newui/relations/oneToMany.svg`
- [x] `/icons/relations/toOne.svg`; also: `/icons/newui/relations/toOne.svg`, `/icons/newui/relations/oneToOne.svg`
- [x] `/icons/renameColumn.svg`; also: `/icons/newui/renameColumn.svg`
- [x] `/icons/renameIndex.svg`; also: `/icons/newui/renameIndex.svg`
- [x] `/icons/renameSequence.svg`; also: `/icons/newui/renameSequence.svg`
- [x] `/icons/renameTable.svg`; also: `/icons/newui/renameTable.svg`
- [x] `/icons/repository.svg`; also: `/icons/repositoryBean.svg`, `/icons/newui/repository.svg`, `/icons/expui/repositoryBean.svg`, `/icons/spring_data/repository.svg`, `/icons/newui/spring_data/repository.svg`
- [x] `/icons/restoreFromIgnore.svg`; also: `/icons/newui/restoreFromIgnore.svg`
- [x] `/icons/setContext.svg`; also: `/icons/newui/setContext.svg`
- [x] `/icons/setLabel.svg`; also: `/icons/newui/setLabel.svg`
- [x] `/icons/spring_data/autowire.svg`; also: `/icons/showAutowiredDependencies.svg`, `/icons/newui/spring_data/autowire.svg`, `/icons/expui/showAutowiredDependencies.svg`
- [x] `/icons/spring_data/count.svg`; also: `/icons/newui/spring_data/count.svg`
- [x] `/icons/spring_data/delete.svg`; also: `/icons/newui/spring_data/delete.svg`; sister: actions/edit/delete
- [x] `/icons/spring_data/findCollection.svg`; also: `/icons/newui/spring_data/findCollection.svg`
- [x] `/icons/spring_data/findInstance.svg`; also: `/icons/newui/spring_data/findInstance.svg`
- [x] `/icons/spring_data/projection.svg`; also: `/icons/newui/spring_data/projection.svg`
- [x] `/icons/spring_data/queryMethod.svg`; also: `/icons/newui/spring_data/queryMethod.svg`
- [x] `/icons/spring_data/save.svg`; also: `/icons/newui/spring_data/save.svg`; sister: actions/save/save
- [x] `/icons/spring_data/update.svg`; also: `/icons/newui/spring_data/update.svg`
- [x] `/icons/sqlFile.svg`; also: `/icons/newui/sqlFile.svg`

## D81: Unity, Godot and game development

- [x] `/unityIcons/actions/attachToUnityProcess.svg`; also: `/expui/unityIcons/actions/attachToUnityProcess.svg`, `/expui/unityIcons/actions/attachToUnityProcess@20x20.svg`
- [x] `/unityIcons/actions/refreshInUnity.svg`; also: `/expui/unityIcons/actions/refreshInUnity.svg`, `/expui/unityIcons/actions/refreshInUnity@20x20.svg`
- [x] `/unityIcons/actions/step.svg`; also: `/expui/unityIcons/actions/step.svg`, `/expui/unityIcons/actions/step@20x20.svg`; sister: apps/step
- [x] `/unityIcons/common/unityEditMode.svg`; also: `/expui/unityIcons/common/unityEditMode.svg`, `/expui/unityIcons/common/unityEditMode@20x20.svg`
- [x] `/unityIcons/common/unityPlayMode.svg`; also: `/expui/unityIcons/common/unityPlayMode.svg`, `/expui/unityIcons/common/unityPlayMode@20x20.svg`
- [x] `/unityIcons/debugger/db_dep_line_pausepoint.svg` (12×12)
- [x] `/unityIcons/debugger/db_disabled_pausepoint.svg` (12×12)
- [x] `/unityIcons/debugger/db_invalid_pausepoint.svg` (12×12)
- [x] `/unityIcons/debugger/db_muted_dep_pausepoint.svg` (12×12)
- [x] `/unityIcons/debugger/db_muted_disabled_pausepoint.svg` (12×12)
- [x] `/unityIcons/debugger/db_muted_pausepoint.svg` (12×12)
- [x] `/unityIcons/debugger/db_no_suspend_pausepoint.svg` (12×12)
- [x] `/unityIcons/debugger/db_verified_no_suspend_pausepoint.svg` (12×12)
- [x] `/unityIcons/Explorer/FolderAssets.svg`; also: `/expui/unityIcons/Explorer/FolderAssets.svg`
- [x] `/unityIcons/Explorer/FolderAssetsAlt.svg`; also: `/expui/unityIcons/Explorer/FolderAssetsAlt.svg`
- [x] `/unityIcons/Explorer/FolderEditor.svg`; also: `/expui/unityIcons/Explorer/FolderEditor.svg`
- [x] `/unityIcons/Explorer/FolderEditorResources.svg`; also: `/expui/unityIcons/Explorer/FolderEditorResources.svg`
- [x] `/unityIcons/Explorer/FolderGizmos.svg`; also: `/expui/unityIcons/Explorer/FolderGizmos.svg`
- [x] `/unityIcons/Explorer/FolderModules.svg`; also: `/expui/unityIcons/Explorer/FolderModules.svg`
- [x] `/unityIcons/Explorer/FolderPackageEmbedded.svg`; also: `/expui/unityIcons/Explorer/FolderPackageEmbedded.svg`
- [x] `/unityIcons/Explorer/FolderPackageLocal.svg` (16×16.007); also: `/expui/unityIcons/Explorer/FolderPackageLocal.svg`
- [x] `/unityIcons/Explorer/FolderPlugins.svg`; also: `/expui/unityIcons/Explorer/FolderPlugins.svg`
- [x] `/unityIcons/Explorer/FolderReadOnly.svg`; also: `/expui/unityIcons/Explorer/FolderReadOnly.svg`
- [x] `/unityIcons/Explorer/FolderStreamingAssets.svg`; also: `/expui/unityIcons/Explorer/FolderStreamingAssets.svg`
- [x] `/unityIcons/Explorer/FolderUnloaded.svg`; also: `/expui/unityIcons/Explorer/FolderUnloaded.svg`
- [x] `/unityIcons/Explorer/UnityModule.svg`; also: `/expui/unityIcons/Explorer/UnityModule.svg`
- [x] `/unityIcons/fileTypes/uss.svg`; also: `/expui/unityIcons/fileTypes/uss.svg`
- [x] `/unityIcons/fileTypes/uxml.svg`; also: `/expui/unityIcons/fileTypes/uxml.svg`
- [x] `/unityIcons/logView/filterBeforePlay.svg`; also: `/expui/unityIcons/logView/filterBeforePlay.svg`
- [x] `/unityIcons/logView/filterBeforeRefresh.svg`; also: `/expui/unityIcons/logView/filterBeforeRefresh.svg`
- [x] `/unityIcons/profiler/snapshotStatusDisabled.svg`; also: `/expui/unityIcons/profiler/snapshotStatusDisabled.svg`
- [x] `/unityIcons/profiler/snapshotStatusFetchInProgress.svg`; also: `/expui/unityIcons/profiler/snapshotStatusFetchInProgress.svg`
- [x] `/unityIcons/profiler/snapshotStatusHasNewData.svg`; also: `/expui/unityIcons/profiler/snapshotStatusHasNewData.svg`
- [x] `/unityIcons/profiler/snapshotStatusNoDataAvailable.svg`; also: `/expui/unityIcons/profiler/snapshotStatusNoDataAvailable.svg`
- [x] `/unityIcons/profiler/snapshotStatusUpToDate.svg`; also: `/expui/unityIcons/profiler/snapshotStatusUpToDate.svg`

## D82: dotMemory, dotTrace and dotCover (1 of 10)

- [x] `/icons/flame.svg` (14×14); also: `/icons/expui/flame.svg`, `/resharper/DpaCore/Flame.svg`, `/resharper/expui/DpaCore/Flame.svg`
- [x] `/resharper/CodeCompletion/Abbreviation.svg`; also: `/resharper/DotCover/CoverageTreeNodeSolutionFolder.svg`
- [x] `/resharper/DotCover/CodeInsightsNeutral.svg`
- [x] `/resharper/DotCover/ContinuousTestingPause.svg`; also: `/resharper/expui/DotCover/ContinuousTestingPause.svg`
- [x] `/resharper/DotCover/CoverageAnalysisUnavailable.svg`; also: `/resharper/expui/DotCover/CoverageAnalysisUnavailable.svg`
- [x] `/resharper/DotCover/CoverageToolWindow.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeAssembly.svg`; also: `/resharper/DotTraceCore/PlainListGroupByAssembly.svg`, `/resharper/expui/DotCover/CoverageTreeNodeAssembly.svg`, `/resharper/expui/DotTraceCore/PlainListGroupByAssembly.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeClass.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeConstructor.svg`; also: `/resharper/expui/DotCover/CoverageTreeNodeConstructor.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeEvent.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeExtensionMethod.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeLocalFunction.svg`; also: `/resharper/expui/DotCover/CoverageTreeNodeLocalFunction.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeMethod.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeModifierInternal.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeModifierPrivate.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeModifierProtected.svg`; also: `/resharper/DotCover/CoverageTreeNodeModifierProtectedInternal.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeModifierStatic.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeNamespace.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeOwnCoverage.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeProject.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeProperty.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeRegularRoot.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeSolutionRoot.svg`
- [x] `/resharper/DotCover/CoverageTreeNodeStruct.svg`
- [x] `/resharper/DotCover/DocumentSummaryFailure.svg`; also: `/resharper/expui/DotCover/DocumentSummaryFailure.svg`
- [x] `/resharper/DotCover/DocumentSummaryNeutral.svg`; also: `/resharper/expui/DotCover/DocumentSummaryNeutral.svg`
- [x] `/resharper/DotCover/DocumentSummarySuccess.svg`; also: `/resharper/expui/DotCover/DocumentSummarySuccess.svg`
- [x] `/resharper/DotCover/FilterEditorAssembly.svg`
- [x] `/resharper/DotCover/FilterEditorAttribute.svg`
- [x] `/resharper/DotCover/FilterEditorClass.svg`
- [x] `/resharper/DotCover/FilterEditorCreate.svg`
- [x] `/resharper/DotCover/FilterEditorError.svg`
- [x] `/resharper/DotCover/FilterEditorExclude.svg`
- [x] `/resharper/DotCover/FilterEditorExcludeByAttribute.svg`
- [x] `/resharper/DotCover/FilterEditorInclude.svg`
- [x] `/resharper/DotCover/FilterEditorInfo.svg`
- [x] `/resharper/DotCover/FilterEditorRemove.svg`
- [x] `/resharper/DotCover/NotificationsError.svg`
- [x] `/resharper/DotCover/NotificationsInfo.svg`
- [x] `/resharper/DotCover/NotificationsWarning.svg`
- [x] `/resharper/DotCover/OptionsContinuousTesting.svg`
- [x] `/resharper/DotCover/OptionsEditor.svg`

## D83: dotMemory, dotTrace and dotCover (2 of 10)

- [x] `/resharper/DotCover/OptionsFiltering.svg`
- [x] `/resharper/DotCover/StatusBarCompleteFailure.svg`; also: `/resharper/expui/DotCover/StatusBarCompleteFailure.svg`
- [x] `/resharper/DotCover/StatusBarCompleteSuccess.svg`; also: `/resharper/expui/DotCover/StatusBarCompleteSuccess.svg`
- [x] `/resharper/DotCover/StatusBarOngoingFailure.svg`; also: `/resharper/expui/DotCover/StatusBarOngoingFailure.svg`
- [x] `/resharper/DotCover/StatusBarOngoingSuccess.svg`; also: `/resharper/expui/DotCover/StatusBarOngoingSuccess.svg`
- [x] `/resharper/DotCover/ToolbarCoverageTree.svg`
- [x] `/resharper/DotCover/ToolbarDropCoverageData.svg`; also: `/resharper/expui/DotCover/ToolbarDropCoverageData.svg`
- [x] `/resharper/DotCover/ToolbarExportReport.svg`; also: `/resharper/expui/DotCover/ToolbarExportReport.svg`
- [x] `/resharper/DotCover/ToolbarExportReportHtml.svg`; also: `/resharper/expui/DotCover/ToolbarExportReportHtml.svg`
- [x] `/resharper/DotCover/ToolbarExportReportJson.svg`; also: `/resharper/expui/DotCover/ToolbarExportReportJson.svg`
- [x] `/resharper/DotCover/ToolbarExportReportXml.svg`; also: `/resharper/expui/DotCover/ToolbarExportReportXml.svg`
- [x] `/resharper/DotCover/ToolbarExportSnapshot.svg`; also: `/resharper/expui/DotCover/ToolbarExportSnapshot.svg`
- [x] `/resharper/DotCover/ToolbarFilterSettings.svg`
- [x] `/resharper/DotCover/ToolbarHighlightedFilterSettings.svg`
- [x] `/resharper/DotCover/ToolbarHotSpots.svg`
- [x] `/resharper/DotCover/ToolbarInternalToolkit.svg`
- [x] `/resharper/DotCover/ToolbarMatchWithProjectStructure.svg`
- [x] `/resharper/DotCover/ToolbarTargetFramework.svg`; also: `/resharper/expui/DotCover/ToolbarTargetFramework.svg`
- [x] `/resharper/DotCover/UnitTestingAppendToContinuousTestingSession.svg`; also: `/resharper/expui/DotCover/UnitTestingAppendToContinuousTestingSession.svg`
- [x] `/resharper/DotCover/UnitTestingCoverAll.svg`; also: `/resharper/expui/DotCover/UnitTestingCoverAll.svg`
- [x] `/resharper/DotCover/UnitTestingDebugWithBreakpoint.svg`
- [x] `/resharper/DotMemoryPublic/Feedback.svg`
- [x] `/resharper/DotMemoryPublic/OnlineHelp.svg`
- [x] `/resharper/DotMemoryPublic/ProfileApplication.svg`
- [x] `/resharper/DotMemoryUnitPrivate/DotMemoryUnitRun.svg`; also: `/resharper/expui/DotMemoryUnitPrivate/DotMemoryUnitRun.svg`
- [x] `/resharper/DotMemoryUnitPrivate/DotMemoryUnitRunAll.svg`; also: `/resharper/expui/DotMemoryUnitPrivate/DotMemoryUnitRunAll.svg`
- [x] `/resharper/DotProfiler/AddGrey.svg`
- [x] `/resharper/DotProfiler/Attach.svg`
- [x] `/resharper/DotProfiler/AttachAiAnalyses.svg`
- [x] `/resharper/DotProfiler/ConfiguratorClosedList.svg`
- [x] `/resharper/DotProfiler/ConfiguratorError.svg`
- [x] `/resharper/DotProfiler/ConfiguratorHomeHide.svg`
- [x] `/resharper/DotProfiler/ConfiguratorOpenedList.svg`
- [x] `/resharper/DotProfiler/ConfiguratorTransparentIntegration.svg`
- [x] `/resharper/DotProfiler/ControllerPinOff.svg`
- [x] `/resharper/DotProfiler/ControllerPinOn.svg`
- [x] `/resharper/DotProfiler/Detach.svg`; also: `/resharper/expui/DotProfiler/Detach.svg`; same name: `/resharper/RiderDotMemorySvg/Detach.svg`
- [x] `/resharper/DotProfiler/DotMemoryProfiling.svg`
- [x] `/resharper/DotProfiler/EditName.svg` (14×13)
- [x] `/resharper/DotProfiler/ExportWorkspace.svg` (12×12)

## D84: dotMemory, dotTrace and dotCover (3 of 10)

- [x] `/resharper/DotProfiler/InfoNotification.svg`
- [x] `/resharper/DotProfiler/Kill.svg`; also: `/resharper/expui/DotProfiler/Kill.svg`; same name: `/resharper/RiderDotMemorySvg/Kill.svg`
- [x] `/resharper/DotProfiler/Magnifier.svg`
- [x] `/resharper/DotProfiler/MonoTimeline.svg`; also: `/resharper/expui/DotProfiler/MonoTimeline.svg`
- [x] `/resharper/DotProfiler/Next.svg`
- [x] `/resharper/DotProfiler/NonFavorite.svg`
- [x] `/resharper/DotProfiler/Prev.svg`
- [x] `/resharper/DotProfiler/Profile.svg`
- [x] `/resharper/DotProfiler/ProfileAll.svg`
- [x] `/resharper/DotProfiler/ProfileAttach.svg`; also: `/resharper/expui/DotProfiler/ProfileAttach.svg`
- [x] `/resharper/DotProfiler/ProfileLineByLine.svg`; also: `/resharper/expui/DotProfiler/ProfileLineByLine.svg`
- [x] `/resharper/DotProfiler/ProfileSamplingNet3.svg`; also: `/resharper/expui/DotProfiler/ProfileSamplingNet3.svg`
- [x] `/resharper/DotProfiler/ProfileTracing.svg`; also: `/resharper/expui/DotProfiler/ProfileTracing.svg`
- [x] `/resharper/DotProfiler/ProfilingNotAvailable.svg`; also: `/resharper/expui/DotProfiler/ProfilingNotAvailable.svg`
- [x] `/resharper/DotProfiler/RemoveRed.svg`
- [x] `/resharper/DotProfiler/Restart.svg`; also: `/resharper/expui/DotProfiler/Restart.svg`
- [x] `/resharper/DotProfiler/Save.svg`; sister: actions/save/save
- [x] `/resharper/DotProfiler/Shield.svg`
- [x] `/resharper/DotProfiler/Spinner.svg`
- [x] `/resharper/DotProfiler/StartRecording.svg`; also: `/resharper/expui/DotProfiler/StartRecording.svg`
- [x] `/resharper/DotProfiler/TempStorage.svg`; also: `/resharper/expui/DotProfiler/TempStorage.svg`
- [x] `/resharper/DotProfiler/UnityTimeline.svg`; also: `/resharper/expui/DotProfiler/UnityTimeline.svg`
- [x] `/resharper/DotProfilerAppKind/AnyDotNet.svg`
- [x] `/resharper/DotProfilerAppKind/AnyDotNetMin.svg`
- [x] `/resharper/DotProfilerAppKind/Azure.svg`
- [x] `/resharper/DotProfilerAppKind/Coreclr.svg`
- [x] `/resharper/DotProfilerAppKind/CoreclrMin.svg`; also: `/resharper/expui/DotProfilerAppKind/CoreclrMin.svg`
- [x] `/resharper/DotProfilerAppKind/Iis.svg`
- [x] `/resharper/DotProfilerAppKind/IisExpress.svg`
- [x] `/resharper/DotProfilerAppKind/IisExpressMin.svg`
- [x] `/resharper/DotProfilerAppKind/IisMin.svg`
- [x] `/resharper/DotProfilerAppKind/Maui.svg`
- [x] `/resharper/DotProfilerAppKind/MauiMin.svg`
- [x] `/resharper/DotProfilerAppKind/MetroApp.svg`
- [x] `/resharper/DotProfilerAppKind/MetroMin.svg`
- [x] `/resharper/DotProfilerAppKind/Obsolete.svg`
- [x] `/resharper/DotProfilerAppKind/ObsoleteMin.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteAnyDotNet.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteAnyDotNetMin.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteCoreclr.svg`

## D85: dotMemory, dotTrace and dotCover (4 of 10)

- [x] `/resharper/DotProfilerAppKind/RemoteCoreclrMin.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteIis.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteIisExpress.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteIisExpressMin.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteIisMin.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteMetroApp.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteMetroMin.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteStandaloneApp.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteStandaloneMin.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteWcfMin.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteWcfServiceApp.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteWebDev.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteWebDevMin.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteWindowsService.svg`
- [x] `/resharper/DotProfilerAppKind/RemoteWindowsServiceMin.svg`
- [x] `/resharper/DotProfilerAppKind/StandaloneApp.svg`
- [x] `/resharper/DotProfilerAppKind/StandaloneMin.svg`
- [x] `/resharper/DotProfilerAppKind/UnitTestMin.svg`
- [x] `/resharper/DotProfilerAppKind/WcfMin.svg`
- [x] `/resharper/DotProfilerAppKind/WcfServiceApp.svg`
- [x] `/resharper/DotProfilerAppKind/WebDev.svg`
- [x] `/resharper/DotProfilerAppKind/WebDevMin.svg`
- [x] `/resharper/DotProfilerAppKind/WindowsService.svg`
- [x] `/resharper/DotProfilerAppKind/WindowsServiceMin.svg`
- [x] `/resharper/DotTraceCore/AddComparisonSnapshot.svg`
- [x] `/resharper/DotTraceCore/BackTraces.svg`; also: `/resharper/expui/DotTraceCore/BackTraces.svg`
- [x] `/resharper/DotTraceCore/BackTracesDisable.svg`
- [x] `/resharper/DotTraceCore/CallTreeBack.svg`
- [x] `/resharper/DotTraceCore/CallTreeClose.svg`
- [x] `/resharper/DotTraceCore/CallTreeSearch.svg`
- [x] `/resharper/DotTraceCore/CallTreeSearchVs.svg`
- [x] `/resharper/DotTraceCore/CalltreeTransitionDown.svg`

## D86: dotMemory, dotTrace and dotCover (5 of 10)

- [x] `/resharper/DotTraceCore/ChangeSnapshotOrder.svg`
- [x] `/resharper/DotTraceCore/ClearFilters.svg`; also: `/resharper/expui/DotTraceCore/ClearFilters.svg`
- [x] `/resharper/DotTraceCore/CompareMode.svg`
- [x] `/resharper/DotTraceCore/DatailsTableOpen.svg`
- [x] `/resharper/DotTraceCore/DebugOutputEvent.svg`
- [x] `/resharper/DotTraceCore/DotInstantProcess.svg`
- [x] `/resharper/DotTraceCore/DotInstantRun.svg`
- [x] `/resharper/DotTraceCore/DotTraceBackDisable.svg`
- [x] `/resharper/DotTraceCore/DotTraceForwardDisable.svg`
- [x] `/resharper/DotTraceCore/DotTraceNoBuild.svg`
- [x] `/resharper/DotTraceCore/DotTraceWindowsIcon.svg`
- [x] `/resharper/DotTraceCore/Events.svg`
- [x] `/resharper/DotTraceCore/ExceptionEvent.svg`
- [x] `/resharper/DotTraceCore/FileInputEvent.svg`
- [x] `/resharper/DotTraceCore/FileOperationEvent.svg`
- [x] `/resharper/DotTraceCore/FileOutputEvent.svg`
- [x] `/resharper/DotTraceCore/FlameGraph.svg`; also: `/resharper/expui/DotTraceCore/FlameGraph.svg`
- [x] `/resharper/DotTraceCore/FoundMethod.svg`; also: `/resharper/expui/DotTraceCore/FoundMethod.svg`
- [x] `/resharper/DotTraceCore/HttpRequestEvent.svg`
- [x] `/resharper/DotTraceCore/InfoVs.svg`
- [x] `/resharper/DotTraceCore/JitEvent.svg`
- [x] `/resharper/DotTraceCore/Linked.svg`; also: `/resharper/expui/DotTraceCore/Linked.svg`
- [x] `/resharper/DotTraceCore/Loading.svg`
- [x] `/resharper/DotTraceCore/Methods.svg`; also: `/resharper/expui/DotTraceCore/Methods.svg`
- [x] `/resharper/DotTraceCore/NoSystemCode.svg`; also: `/resharper/expui/DotTraceCore/NoSystemCode.svg`
- [x] `/resharper/DotTraceCore/OpenExtraSnapshot.svg`
- [x] `/resharper/DotTraceCore/PlainListGroupByClass.svg`
- [x] `/resharper/DotTraceCore/PlainListToolwindow.svg`
- [x] `/resharper/DotTraceCore/ProcessOverview.svg`
- [x] `/resharper/DotTraceCore/RecursionFoldable.svg`; also: `/resharper/expui/DotTraceCore/RecursionFoldable.svg`
- [x] `/resharper/DotTraceCore/RecursionFolded.svg`; also: `/resharper/expui/DotTraceCore/RecursionFolded.svg`
- [x] `/resharper/DotTraceCore/SearchClose.svg`
- [x] `/resharper/DotTraceCore/SearchDoubleNext.svg`
- [x] `/resharper/DotTraceCore/SearchNext.svg`
- [x] `/resharper/DotTraceCore/SearchReview.svg`
- [x] `/resharper/DotTraceCore/SnapshotOverview.svg`

## D87: dotMemory, dotTrace and dotCover (6 of 10)

- [x] `/resharper/DotTraceCore/SortArrowDown.svg`
- [x] `/resharper/DotTraceCore/SortArrowUp.svg`
- [x] `/resharper/DotTraceCore/SqlCommandEvent.svg`
- [x] `/resharper/DotTraceCore/SqlFilterMore.svg`
- [x] `/resharper/DotTraceCore/SqlFilterMoreHover.svg`
- [x] `/resharper/DotTraceCore/SystemCodeDisable.svg`
- [x] `/resharper/DotTraceCore/SystemFoldingFold.svg`; also: `/resharper/expui/DotTraceCore/SystemFoldingFold.svg`
- [x] `/resharper/DotTraceCore/SystemFoldingUnfold.svg`; also: `/resharper/expui/DotTraceCore/SystemFoldingUnfold.svg`
- [x] `/resharper/DotTraceCore/TableSearch.svg`
- [x] `/resharper/DotTraceCore/TimelineCallStacks.svg`; also: `/resharper/expui/DotTraceCore/TimelineCallStacks.svg`
- [x] `/resharper/DotTraceCore/TimelineFileIO.svg`
- [x] `/resharper/DotTraceCore/TimelineFilters.svg`
- [x] `/resharper/DotTraceCore/TimelineHttpRequests.svg`
- [x] `/resharper/DotTraceCore/TimelineSql.svg`
- [x] `/resharper/DotTraceCore/TimeRangeInterval.svg`
- [x] `/resharper/DotTraceCore/TimeRangeSelectedInterval.svg`
- [x] `/resharper/DotTraceCore/TimeRangeTimestamp.svg`
- [x] `/resharper/DotTraceCore/TimeRangeTotalTime.svg`
- [x] `/resharper/DotTraceCore/TimeRangeVisible.svg`
- [x] `/resharper/DotTraceCore/TreePath.svg`
- [x] `/resharper/DotTraceCore/UtrProfileAll.svg`; also: `/resharper/expui/DotTraceCore/UtrProfileAll.svg`
- [x] `/resharper/DotTraceLegacy/BackTrace.svg`
- [x] `/resharper/DotTraceLegacy/CallTree.svg`
- [x] `/resharper/DotTraceLegacy/ClassId.svg`
- [x] `/resharper/DotTraceLegacy/CompareSnapshots.svg`; same name: `/resharper/RiderDotMemorySvg/CompareSnapshots.svg`
- [x] `/resharper/DotTraceLegacy/CopyIcon.svg`
- [x] `/resharper/DotTraceLegacy/DiffTabPage.svg`
- [x] `/resharper/DotTraceLegacy/EventWaiting.svg`
- [x] `/resharper/DotTraceLegacy/FindFunction.svg`
- [x] `/resharper/DotTraceLegacy/HotSpot.svg`
- [x] `/resharper/DotTraceLegacy/HotSpots.svg`
- [x] `/resharper/DotTraceLegacy/InfoView.svg`
- [x] `/resharper/DotTraceLegacy/ModeHotspotsView.svg`
- [x] `/resharper/DotTraceLegacy/ModeNamedRoots.svg`
- [x] `/resharper/DotTraceLegacy/ModePlainView.svg`
- [x] `/resharper/DotTraceLegacy/ModeReversedView.svg`
- [x] `/resharper/DotTraceLegacy/ModeStraightView.svg`
- [x] `/resharper/DotTraceLegacy/ModeStraightViewPerThread.svg`
- [x] `/resharper/DotTraceLegacy/OpenSnapshot.svg`
- [x] `/resharper/DotTraceLegacy/OpenTab.svg`
- [x] `/resharper/DotTraceLegacy/PlainList.svg`
- [x] `/resharper/DotTraceLegacy/SaveSnapshot.svg`

## D88: dotMemory, dotTrace and dotCover (7 of 10)

- [x] `/resharper/DotTraceLegacy/ShowHideZeroPercent.svg`
- [x] `/resharper/DpaCore/AspControllerActionDuration.svg`; also: `/resharper/expui/DpaCore/AspControllerActionDuration.svg`
- [x] `/resharper/DpaCore/AspHandlerDuration.svg`; also: `/resharper/expui/DpaCore/AspHandlerDuration.svg`
- [x] `/resharper/DpaCore/AspViewComponentDuration.svg`; also: `/resharper/expui/DpaCore/AspViewComponentDuration.svg`
- [x] `/resharper/DpaCore/DPALogo.svg`
- [x] `/resharper/DpaCore/DpaOff.svg`; also: `/resharper/expui/DpaCore/DpaOff.svg`
- [x] `/resharper/DpaCore/DpaProgress1.svg`; also: `/resharper/DpaCore/DpaProgress2.svg`, `/resharper/DpaCore/DpaProgress3.svg`, `/resharper/DpaCore/DpaProgress4.svg`, `/resharper/DpaCore/DpaProgress5.svg`, `/resharper/DpaCore/DpaProgress6.svg`, `/resharper/expui/DpaCore/DpaProgress1.svg`, `/resharper/expui/DpaCore/DpaProgress2.svg`, `/resharper/expui/DpaCore/DpaProgress3.svg`, `/resharper/expui/DpaCore/DpaProgress4.svg`, `/resharper/expui/DpaCore/DpaProgress5.svg`, `/resharper/expui/DpaCore/DpaProgress6.svg`
- [x] `/resharper/DpaCore/DpaWarning.svg`; also: `/resharper/expui/DpaCore/DpaWarning.svg`
- [x] `/resharper/DpaCore/Loh.svg`; also: `/resharper/expui/DpaCore/Loh.svg`
- [x] `/resharper/DpaCore/ScrollDown.svg`; also: `/resharper/expui/DpaCore/ScrollDown.svg`
- [x] `/resharper/DpaCore/ScrollMiddle.svg`; also: `/resharper/expui/DpaCore/ScrollMiddle.svg`
- [x] `/resharper/DpaCore/ScrollUp.svg`; also: `/resharper/expui/DpaCore/ScrollUp.svg`
- [x] `/resharper/DpaCore/Soh.svg`; also: `/resharper/expui/DpaCore/Soh.svg`
- [x] `/resharper/DpaCore/SqlCommandCount.svg`; also: `/resharper/expui/DpaCore/SqlCommandCount.svg`
- [x] `/resharper/DpaCore/SqlCommandDuration.svg`; also: `/resharper/expui/DpaCore/SqlCommandDuration.svg`
- [x] `/resharper/DpaCore/SqlConnectionCount.svg`; also: `/resharper/expui/DpaCore/SqlConnectionCount.svg`
- [x] `/resharper/DpaCore/SqlRecordCount.svg`; also: `/resharper/expui/DpaCore/SqlRecordCount.svg`
- [x] `/resharper/DpaCore/ToolWindowIcon.svg` (13×13); also: `/resharper/expui/DpaCore/ToolWindowIcon.svg`, `/resharper/DpaCore/ToolWindowIcon@20x20.svg`, `/resharper/expui/DpaCore/ToolWindowIcon@20x20.svg`
- [x] `/resharper/MessageBox/CloseNotification.svg`; also: `/resharper/DotProfiler/CloseNotification.svg`
- [x] `/resharper/RiderDotMemorySvg/AddToFavourite.svg`
- [x] `/resharper/RiderDotMemorySvg/AddToFavouriteDark.svg`
- [x] `/resharper/RiderDotMemorySvg/AddToFavouriteRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/AddToFavouriteRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ArrayIndicatorDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ArrayIndicatorLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ArrowDownDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ArrowDownLight.svg`
- [x] `/resharper/RiderDotMemorySvg/AssemblyDark.svg`
- [x] `/resharper/RiderDotMemorySvg/AssemblyLight.svg`

## D89: dotMemory, dotTrace and dotCover (8 of 10)

- [x] `/resharper/RiderDotMemorySvg/ChartSplitRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ChartSplitRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ClassDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ClassLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ClearSearchDarcula.svg`
- [x] `/resharper/RiderDotMemorySvg/ClearSearchIdeaLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ClearSearchRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ClearSearchRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/CloneAnalysisIconRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/CloneAnalysisIconRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/CloseSmallRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/CloseSmallRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/CollapseTree.svg`
- [x] `/resharper/RiderDotMemorySvg/CollapsibleDark.svg`
- [x] `/resharper/RiderDotMemorySvg/CollapsibleLight.svg`
- [x] `/resharper/RiderDotMemorySvg/CompareSnapshotsDark.svg`
- [x] `/resharper/RiderDotMemorySvg/CompareSnapshotsRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/CompareSnapshotsRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ComparisonDarcula.svg`; also: `/resharper/RiderDotMemorySvg/ComparisonIdeaLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ComparisonRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ComparisonRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ConstructorDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ConstructorLight.svg`
- [x] `/resharper/RiderDotMemorySvg/DelegateDark.svg`
- [x] `/resharper/RiderDotMemorySvg/DelegateLight.svg`
- [x] `/resharper/RiderDotMemorySvg/DetachDark.svg`
- [x] `/resharper/RiderDotMemorySvg/DetachRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/DetachRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/DotMemoryProfiler.svg`
- [x] `/resharper/RiderDotMemorySvg/DotMemoryProfilerDark.svg`
- [x] `/resharper/RiderDotMemorySvg/DotMemoryProfilerRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/DotMemoryProfilerRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/EditPencilDark.svg`
- [x] `/resharper/RiderDotMemorySvg/EditPencilLight.svg`
- [x] `/resharper/RiderDotMemorySvg/EnumDark.svg`
- [x] `/resharper/RiderDotMemorySvg/EnumLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ExpandableDark.svg`

## D90: dotMemory, dotTrace and dotCover (9 of 10)

- [x] `/resharper/RiderDotMemorySvg/ExpandableLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ExpandTree.svg`
- [x] `/resharper/RiderDotMemorySvg/Favourite.svg`; also: `/resharper/RiderDotMemorySvg/FavouriteDark.svg`, `/resharper/RiderDotMemorySvg/FavouriteRiderDark.svg`, `/resharper/RiderDotMemorySvg/FavouriteRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/FieldDark.svg`
- [x] `/resharper/RiderDotMemorySvg/FieldLight.svg`
- [x] `/resharper/RiderDotMemorySvg/FilterDark.svg`
- [x] `/resharper/RiderDotMemorySvg/FilterRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/FilterRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ForceGC.svg`
- [x] `/resharper/RiderDotMemorySvg/ForceGCDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ForceGCRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ForceGCRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/GetSnapshot.svg`
- [x] `/resharper/RiderDotMemorySvg/GetSnapshotByConditionOnRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/GetSnapshotByConditionOnRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/GetSnapshotByConditionPauseRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/GetSnapshotByConditionPauseRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/GetSnapshotByConditionRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/GetSnapshotByConditionRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/GetSnapshotRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/GetSnapshotRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/GroupByDarcula.svg`
- [x] `/resharper/RiderDotMemorySvg/GroupByIdeaLight.svg`
- [x] `/resharper/RiderDotMemorySvg/GroupByRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/GroupByRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/InterfaceDark.svg`
- [x] `/resharper/RiderDotMemorySvg/InterfaceLight.svg`
- [x] `/resharper/RiderDotMemorySvg/KillDark.svg`
- [x] `/resharper/RiderDotMemorySvg/KillRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/KillRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/MethodDark.svg`
- [x] `/resharper/RiderDotMemorySvg/MethodLight.svg`
- [x] `/resharper/RiderDotMemorySvg/NamespaceDark.svg`
- [x] `/resharper/RiderDotMemorySvg/NamespaceLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ObjectDarkula.svg`; also: `/resharper/RiderDotMemorySvg/ObjectIdeaLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ObjectRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ObjectRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ObjectSetDarkula.svg`; also: `/resharper/RiderDotMemorySvg/ObjectSetIdeaLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ObjectSetRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ObjectSetRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/OpenAllocatedObjectsBtnRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/OpenAllocatedObjectsBtnRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/OpenAnalysisIconRiderDark.svg`

## D91: dotMemory, dotTrace and dotCover (10 of 10)

- [x] `/resharper/RiderDotMemorySvg/OpenAnalysisIconRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/OpenProcessDump.svg`
- [x] `/resharper/RiderDotMemorySvg/OpenProcessDumpDark.svg`
- [x] `/resharper/RiderDotMemorySvg/OpenProcessDumpRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/OpenProcessDumpRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/OpenWorkspace.svg`
- [x] `/resharper/RiderDotMemorySvg/OpenWorkspaceDark.svg`
- [x] `/resharper/RiderDotMemorySvg/OpenWorkspaceRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/OpenWorkspaceRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/PreviewDetailsDark.svg`
- [x] `/resharper/RiderDotMemorySvg/PreviewDetailsRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/PreviewDetailsRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/RunningProcess.svg`
- [x] `/resharper/RiderDotMemorySvg/RunningProcessActive.svg`
- [x] `/resharper/RiderDotMemorySvg/RunningProcessActiveRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/RunningProcessActiveRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/RunningProcessDark.svg`; also: `/resharper/RiderDotMemorySvg/RunningProcessActiveDark.svg`
- [x] `/resharper/RiderDotMemorySvg/RunningProcessRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/RunningProcessRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/SearchDarcula.svg`; also: `/resharper/RiderDotMemorySvg/SearchIdeaLight.svg`
- [x] `/resharper/RiderDotMemorySvg/SearchFieldWithHistory.svg`
- [x] `/resharper/RiderDotMemorySvg/SearchRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/SearchRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ShowInfoDarcula.svg`; also: `/resharper/RiderDotMemorySvg/ShowInfoIdeaLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ShowInfoRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ShowInfoRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/ShowRetainedObjectsDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ShowRetainedObjectsLight.svg`
- [x] `/resharper/RiderDotMemorySvg/StructDark.svg`
- [x] `/resharper/RiderDotMemorySvg/StructLight.svg`
- [x] `/resharper/RiderDotMemorySvg/SubsystemsResetIcon.svg`
- [x] `/resharper/RiderDotMemorySvg/SwitchSubsystemsKindIcon.svg`
- [x] `/resharper/RiderDotMemorySvg/TrafficDarcula.svg`; also: `/resharper/RiderDotMemorySvg/TrafficIdeaLight.svg`
- [x] `/resharper/RiderDotMemorySvg/TrafficRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/TrafficRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/UnresolvedFieldDark.svg`
- [x] `/resharper/RiderDotMemorySvg/UnresolvedFieldLight.svg`
- [x] `/resharper/RiderDotMemorySvg/UnselectallDark.svg`; also: `/resharper/RiderDotMemorySvg/UnselectallRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ViewMemoryAllocations.svg`
- [x] `/resharper/RiderDotMemorySvg/ViewMemoryAllocationsDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ViewMemoryAllocationsRiderDark.svg`
- [x] `/resharper/RiderDotMemorySvg/ViewMemoryAllocationsRiderLight.svg`
- [x] `/resharper/RiderDotMemorySvg/WarningDark.svg`; also: `/resharper/RiderDotMemorySvg/WarningLight.svg`

## D92: ReSharper: options, Visual Studio and product UI (1 of 5)

- [x] `/icons/ContextAction(RiderDark).svg`; also: `/icons/themes/dark/ContextAction.svg`
- [x] `/icons/ContextAction(RiderNight).svg`
- [x] `/icons/RefactorThis(RiderDark).svg`; also: `/icons/themes/dark/RefactorThis.svg`
- [x] `/icons/RefactorThis(RiderLight).svg`; also: `/icons/themes/light/RefactorThis.svg`
- [x] `/icons/RefactorThis(RiderNight).svg`
- [x] `/icons/remove-hover.svg` (18×18)
- [x] `/icons/tree_black_right_arrow.svg`
- [x] `/icons/tree_white_down_arrow.svg`
- [x] `/icons/tree_white_right_arrow.svg`
- [x] `/icons/treeDownArrow.svg`
- [x] `/icons/treeRightArrow.svg`
- [x] `/resharper/AzureAppService/MicrosoftWebFunctions.svg`; also: `/resharper/expui/AzureAppService/MicrosoftWebFunctions.svg`
- [x] `/resharper/AzureFrontend/FunctionAppRun.svg`; also: `/resharper/expui/AzureFrontend/FunctionAppRun.svg`
- [x] `/resharper/AzureFrontend/FunctionAppTemplateAzureFunc.svg`; also: `/resharper/expui/AzureFrontend/FunctionAppTemplateAzureFunc.svg`
- [x] `/resharper/AzureStorage/MicrosoftStorageAzuriteDefault.svg`; also: `/resharper/expui/AzureStorage/MicrosoftStorageAzuriteDefault.svg`
- [x] `/resharper/AzureStorage/MicrosoftStorageAzuriteRunning.svg`; also: `/resharper/expui/AzureStorage/MicrosoftStorageAzuriteRunning.svg`
- [x] `/resharper/AzureStorage/MicrosoftStorageAzuriteStopped.svg`; also: `/resharper/expui/AzureStorage/MicrosoftStorageAzuriteStopped.svg`
- [x] `/resharper/CommonFeaturesOptions/CodeStyleSharing.svg`
- [x] `/resharper/CommonFeaturesOptions/CsharpOptionPage.svg`; also: `/resharper/expui/CommonFeaturesOptions/CsharpOptionPage.svg`
- [x] `/resharper/CommonFeaturesOptions/Inc.svg`
- [x] `/resharper/CommonFeaturesOptions/LanguagesCommon.svg`
- [x] `/resharper/CommonFeaturesOptions/Master.svg`
- [x] `/resharper/CommonFeaturesOptions/Vbnet.svg`; also: `/resharper/expui/CommonFeaturesOptions/Vbnet.svg`
- [x] `/resharper/DesignSystem/BackMenu16.svg`
- [x] `/resharper/DesignSystem/CancelSearch12.svg`
- [x] `/resharper/DesignSystem/ErrorIcons16.svg`
- [x] `/resharper/DesignSystem/InformationIcons16.svg`
- [x] `/resharper/DesignSystem/MoreMenu16.svg`
- [x] `/resharper/DesignSystem/SearchIconSearch12.svg`
- [x] `/resharper/DesignSystem/ShevronMenu12.svg`
- [x] `/resharper/DesignSystem/SuccessIcons16.svg`
- [x] `/resharper/DesignSystem/WarningIcons16.svg`
- [x] `/resharper/DockPlacement/DocingRightHalf.svg`
- [x] `/resharper/DockPlacement/DocingToBottom.svg`
- [x] `/resharper/DockPlacement/DockingBottomHalf.svg`
- [x] `/resharper/DockPlacement/DockingCenter.svg`
- [x] `/resharper/DockPlacement/DockingLeftHalf.svg`
- [x] `/resharper/DockPlacement/DockingToLeft.svg`

## D93: ReSharper: options, Visual Studio and product UI (2 of 5)

- [x] `/resharper/DockPlacement/DockingTopHalf.svg`
- [x] `/resharper/DockPlacement/DockingToRight.svg`
- [x] `/resharper/DockPlacement/DockingToTop.svg`
- [x] `/resharper/EntityFramework/EntityFramework.svg`; also: `/resharper/expui/EntityFramework/EntityFramework.svg`
- [x] `/resharper/ExtensionManager/ExtensionDownlodCounter.svg`
- [x] `/resharper/ExtensionManager/ExtensionInstall.svg`
- [x] `/resharper/ExtensionManager/ExtensionLastPublished.svg`
- [x] `/resharper/ExtensionManager/ExtensionLink.svg`
- [x] `/resharper/ExtensionManager/ExtensionTags.svg`
- [x] `/resharper/ExtensionManager/ExtensionViewInformation.svg`
- [x] `/resharper/FeatureAltering/NullChecking.svg`; also: `/resharper/expui/FeatureAltering/NullChecking.svg`
- [x] `/resharper/HomeMode/GeneralGrey32.svg`
- [x] `/resharper/Ide/ExportText.svg`; also: `/resharper/expui/Ide/ExportText.svg`
- [x] `/resharper/Ide/ExportXml.svg`; also: `/resharper/Ide/XmlDocument.svg`, `/resharper/expui/Ide/ExportXml.svg`, `/resharper/expui/Ide/XmlDocument.svg`
- [x] `/resharper/Ide/HtmlDocument.svg`; also: `/resharper/expui/Ide/HtmlDocument.svg`
- [x] `/resharper/Ide/InternalPage.svg`; also: `/resharper/expui/Ide/InternalPage.svg`
- [x] `/resharper/Ide/PreviewToggle.svg`; also: `/resharper/expui/Ide/PreviewToggle.svg`
- [x] `/resharper/Ide/SearchResults.svg`; also: `/resharper/expui/Ide/SearchResults.svg`
- [x] `/resharper/Ide/TextDocument.svg`; also: `/resharper/expui/Ide/TextDocument.svg`
- [x] `/resharper/Ide/UsageAll.svg`; also: `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowAll.svg`
- [x] `/resharper/InsightUnity/InsightHot.svg`
- [x] `/resharper/Options/ConnectionSettings.svg`; also: `/resharper/expui/Options/ConnectionSettings.svg`
- [x] `/resharper/Options/CopyBetweenLayers.svg`
- [x] `/resharper/Options/CopySettingsLarge.svg`
- [x] `/resharper/Options/EditLayer.svg`; also: `/resharper/expui/Options/EditLayer.svg`
- [x] `/resharper/Options/ExportLayerLarge.svg`
- [x] `/resharper/Options/ExtensionManager.svg`; also: `/resharper/expui/Options/ExtensionManager.svg`
- [x] `/resharper/Options/ImportExportLayer.svg`
- [x] `/resharper/Options/ImportExportLayer3.svg`
- [x] `/resharper/Options/ImportLayerLarge.svg`
- [x] `/resharper/Options/LayerThisComputer.svg`
- [x] `/resharper/Options/MountLayer.svg`
- [x] `/resharper/Options/Plugins.svg`

## D94: ReSharper: options, Visual Studio and product UI (3 of 5)

- [x] `/resharper/Options/ResetLayerLarge.svg`
- [x] `/resharper/Options/SettingsLayersLarge.svg`
- [x] `/resharper/Options/Snail.svg`
- [x] `/resharper/Options/Updates.svg`; also: `/resharper/expui/Options/Updates.svg`; sister: apps/updates
- [x] `/resharper/ReSharperAiui/ReSharperAI16.svg`
- [x] `/resharper/SkipItemsDialog/SkipItemsAddMask.svg`
- [x] `/resharper/SkipItemsDialog/SkipItemsEditMask.svg`
- [x] `/resharper/SkipItemsDialog/SkipItemsRemoveMask.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoBuild.svg`; also: `/resharper/expui/SolBuilderDuo/SolBuilderDuoBuild.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoBuildSelection.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoBuildStatusUpToDate.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoCancel.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoClean.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoCleanSelection.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoDebugDontBuild.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoDebugSelection.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowConsole.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowErrors.svg`; also: `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowErrorsOnly.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowOutput.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowService.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowWarnings.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilterShowWarningsAndErrors.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoRebuild.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoRebuildSelection.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoRepeat.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoRun.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoRunDontBuild.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoRunningBuild.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoRunningBuildError.svg`
- [x] `/resharper/SolBuilderDuo/SolBuilderDuoRunSelection.svg`
- [x] `/resharper/SolBuilderDuo/VsShortcutOptionsPage.svg`
- [x] `/resharper/Special/InvalidIcon.svg`
- [x] `/resharper/Special/Placeholder.svg`

## D95: ReSharper: options, Visual Studio and product UI (4 of 5)

- [x] `/resharper/SubsystemsManagementCore/Subsystems.svg`
- [x] `/resharper/SubsystemsManagementCore/SubsystemSettings.svg`
- [x] `/resharper/ToolWindowButtons/AutoHideOff.svg`
- [x] `/resharper/ToolWindowButtons/AutoHideOffHover.svg`
- [x] `/resharper/ToolWindowButtons/AutoHideOffUnfocused.svg`
- [x] `/resharper/ToolWindowButtons/AutoHideOn.svg`
- [x] `/resharper/ToolWindowButtons/AutoHideOnHover.svg`
- [x] `/resharper/ToolWindowButtons/AutoHideOnUnfocused.svg`
- [x] `/resharper/ToolWindowButtons/CloseUnfocused.svg`
- [x] `/resharper/ToolWindowButtons/Options.svg`
- [x] `/resharper/ToolWindowButtons/OptionsHover.svg`
- [x] `/resharper/ToolWindowButtons/OptionsUnfocused.svg`
- [x] `/resharper/ToolWindowSizeButton/Maximize.svg`
- [x] `/resharper/ToolWindowSizeButton/MaximizeHover.svg`
- [x] `/resharper/ToolWindowSizeButton/MaximizeUnfocused.svg`
- [x] `/resharper/ToolWindowSizeButton/Minimize.svg`
- [x] `/resharper/ToolWindowSizeButton/MinimizeHover.svg`
- [x] `/resharper/ToolWindowSizeButton/MinimizeUnfocused.svg`
- [x] `/resharper/UsageStatistics/ProductUsagePage.svg`; also: `/resharper/expui/UsageStatistics/ProductUsagePage.svg`
- [x] `/resharper/VisualStudio/IncompleteOverlay.svg`
- [x] `/resharper/VisualStudio/Vs0x10.svg`
- [x] `/resharper/VisualStudio/Vs0x10Preview.svg`
- [x] `/resharper/VisualStudio/Vs0x10Previewunavailable.svg`
- [x] `/resharper/VisualStudio/Vs0x10unavailable.svg`
- [x] `/resharper/VisualStudio/Vs15.svg`
- [x] `/resharper/VisualStudio/Vs15unavailable.svg`
- [x] `/resharper/VisualStudio/Vs2005.svg`
- [x] `/resharper/VisualStudio/Vs2005unavailable.svg`
- [x] `/resharper/VisualStudio/Vs2008.svg`
- [x] `/resharper/VisualStudio/Vs2008unavailable.svg`
- [x] `/resharper/VisualStudio/Vs2010.svg`
- [x] `/resharper/VisualStudio/Vs2010unavailable.svg`
- [x] `/resharper/VisualStudio/Vs2012.svg`; same name: `/resharper/VisualStudio/Vs2013.svg`
- [x] `/resharper/VisualStudio/Vs2012unavailable.svg`
- [x] `/resharper/VisualStudio/Vs2013unavailable.svg`
- [x] `/resharper/VisualStudio/Vs2015.svg`

## D96: ReSharper: options, Visual Studio and product UI (5 of 5)

- [x] `/resharper/VisualStudio/Vs2015unavailable.svg`
- [x] `/resharper/VisualStudio/Vs2017.svg`
- [x] `/resharper/VisualStudio/Vs2017Preview.svg`
- [x] `/resharper/VisualStudio/Vs2017Previewunavailable.svg`
- [x] `/resharper/VisualStudio/Vs2017unavailable.svg`
- [x] `/resharper/VisualStudio/Vs2019.svg`
- [x] `/resharper/VisualStudio/Vs2019Preview.svg`
- [x] `/resharper/VisualStudio/Vs2019Previewunavailable.svg`
- [x] `/resharper/VisualStudio/Vs2019unavailable.svg`
- [x] `/resharper/VisualStudio/Vs2022.svg`
- [x] `/resharper/VisualStudio/Vs2022Preview.svg`
- [x] `/resharper/VisualStudio/Vs2022Previewunavailable.svg`
- [x] `/resharper/VisualStudio/Vs2022unavailable.svg`
- [x] `/resharper/VisualStudio/VsNoname.svg`
- [x] `/resharper/VisualStudio/VsNonameunavailable.svg`
- [x] `/resharper/VsDebugger/BreakpointConditionalDisabled.svg`
- [x] `/resharper/VsDebugger/BreakpointConditionalEnabled.svg`
- [x] `/resharper/VsDebugger/BreakpointDeleted.svg`
- [x] `/resharper/VsDebugger/BreakpointDisabled.svg`
- [x] `/resharper/VsDebugger/BreakpointEnabled.svg`
- [x] `/resharper/VsDebugger/BreakpointTraceConditionalDisabled.svg`
- [x] `/resharper/VsDebugger/BreakpointTraceConditionalEnabled.svg`
- [x] `/resharper/VsDebugger/BreakpointTraceDisabled.svg`
- [x] `/resharper/VsDebugger/BreakpointTraceEnabled.svg`
- [x] `/resharper/VsDebugger/CallStack.svg`
- [x] `/resharper/VsDebugger/CallStackActiveFrame.svg`
- [x] `/resharper/VsOptionPages/Keyboard.svg`; also: `/resharper/expui/VsOptionPages/Keyboard.svg`; sister: devices/keyboard
- [x] `/resharper/VsOptionPages/ProductSuspended.svg`
- [x] `/resharper/WinForms/Component.svg`
- [x] `/resharper/WinForms/UserControl.svg`
- [x] `/resharper/Xamarin/AssetsColors.svg`
- [x] `/resharper/Xamarin/AssetsIcons.svg`
- [x] `/resharper/Xamarin/AssetsImages.svg`
- [x] `/resharper/Xamarin/StoryboardFile.svg`; also: `/resharper/expui/Xamarin/StoryboardFile.svg`
- [x] `/resharper/Xamarin/XamarinAndroid.svg`; also: `/resharper/expui/Xamarin/XamarinAndroid.svg`
- [x] `/resharper/Xamarin/XamarinApple.svg`; also: `/resharper/expui/Xamarin/XamarinApple.svg`
- [x] `/resharper/Xamarin/XamarinArchiveAab.svg`; also: `/resharper/Xamarin/XamarinArchiveApk.svg`, `/resharper/expui/Xamarin/XamarinArchiveAab.svg`, `/resharper/expui/Xamarin/XamarinArchiveApk.svg`
- [x] `/resharper/Xamarin/XamarinArchiveIos.svg`; also: `/resharper/expui/Xamarin/XamarinArchiveIos.svg`
- [x] `/resharper/Xamarin/XibFile.svg`; also: `/resharper/expui/Xamarin/XibFile.svg`

## D97: Other platform icons (1 of 2)

- [x] `/icons/abstractBean.svg`; also: `/icons/expui/abstractBean.svg`
- [x] `/icons/backTrace.svg`; also: `/icons/arrowTopLeft.svg`, `/icons/expui/backTrace.svg`
- [x] `/icons/conflict.svg`; also: `/icons/expui/conflict.svg`
- [x] `/icons/dictionary.svg`; also: `/icons/newui/dictionary.svg`; sister: preferences/dictionary
- [x] `/icons/factoryMethodBean.svg`; also: `/icons/expui/factoryMethodBean.svg`; same name: `/icons/gutter/factoryMethodBean.svg`
- [x] `/icons/fileSet.svg`; also: `/icons/expui/fileSet.svg`
- [x] `/icons/gutter/parentBeanGutter.svg` (12×12)
- [x] `/icons/gutter/publisher.svg` (12×12)
- [x] `/icons/gutter/showAutowiredDependencies.svg` (12×12)
- [x] `/icons/gutter/showCacheable.svg` (12×12)
- [x] `/icons/gutter/springBeanMethod.svg` (12×12)
- [x] `/icons/gutter/springScan.svg` (12×12)
- [x] `/icons/ide/menuArrow.svg` (12×12)
- [x] `/icons/ide/nextStep.svg` (12×12)
- [x] `/icons/implicitBean.svg`; also: `/icons/expui/implicitBean.svg`
- [x] `/icons/infrastructureBean.svg`; also: `/icons/expui/infrastructureBean.svg`; same name: `/icons/gutter/infrastructureBean.svg`
- [x] `/icons/integration.svg`; also: `/icons/expui/integration.svg`
- [x] `/icons/keyboard.svg`; sister: devices/keyboard
- [x] `/icons/listener.svg`; also: `/icons/expui/listener.svg`; same name: `/icons/gutter/listener.svg`
- [x] `/icons/memoryView/active.svg`
- [x] `/icons/mergeCallees.svg`; also: `/icons/arrowDownRight.svg`, `/icons/expui/mergeCallees.svg`
- [x] `/icons/parallelStacks/parallelStacks.svg`
- [x] `/icons/prototypeBean.svg`; also: `/icons/expui/prototypeBean.svg`

## D98: Other platform icons (2 of 2)

- [x] `/icons/recent.svg`
- [x] `/icons/expui/recordSpringEvent.svg`
- [x] `/icons/expui/replaySpringEvent.svg`
- [x] `/icons/RequestMapping.svg`; also: `/icons/expui/requestMapping.svg`; same name: `/icons/gutter/requestMapping.svg`
- [x] `/icons/resumeScaled.svg`
- [x] `/icons/serversToolWindow.svg` (13×13)
- [x] `/icons/showAutowiredCandidates.svg`; also: `/icons/expui/showAutowiredCandidates.svg`; same name: `/icons/gutter/showAutowiredCandidates.svg`
- [x] `/icons/springBean.svg`; also: `/icons/expui/springBean.svg`; same name: `/icons/gutter/springBean.svg`
- [x] `/icons/springBeanFactory.svg`; also: `/icons/expui/springBeanFactory.svg`
- [x] `/icons/springConfig.svg`; also: `/icons/expui/springConfig.svg`; same name: `/icons/gutter/springConfig.svg`
- [x] `/icons/SpringData.svg`; also: `/icons/expui/springData.svg`
- [x] `/icons/springDiagrams.svg`; also: `/icons/expui/springDiagrams.svg`; same name: `/icons/gutter/springDiagrams.svg`
- [x] `/icons/springJavaBean.svg`; also: `/icons/expui/springJavaBean.svg`; same name: `/icons/gutter/springJavaBean.svg`
- [x] `/icons/springJavaConfig.svg`; also: `/icons/expui/springJavaConfig.svg`
- [x] `/icons/SpringProfile.svg`; also: `/icons/expui/springProfile.svg`
- [x] `/icons/springProperty.svg`; also: `/icons/expui/springProperty.svg`; same name: `/icons/gutter/springProperty.svg`
- [x] `/icons/springSessionFactory.svg`; also: `/icons/expui/springSessionFactory.svg`
- [x] `/icons/SpringWeb.svg`; also: `/icons/expui/springWeb.svg`
- [x] `/icons/expui/toolwindows/toolWindowClassLayout.svg`; also: `/icons/expui/toolwindows/toolWindowClassLayout@20x20.svg`
- [x] `/icons/transactionManager.svg`; also: `/icons/expui/transactionManager.svg`
- [x] `/linux/linux.svg`
- [x] `/expui/remoteServers/resumeScaled.svg` **[overlay]**
- [x] `/expui/remoteServers/suspendScaled.svg` **[overlay]**

## D99: Android Studio: main window, common icons and wizards (1 of 3)

- [x] `/icons/android-head.svg`; also: `/studio/icons/common/android-head.svg`, `/studio/icons/shell/filetree/android-project.svg`, `/studio/icons/layout-editor/toolbar/android-api.svg`
- [x] `/icons/bom-library.svg`; also: `/studio/icons/shell/filetree/library-unknown.svg`
- [x] `/icons/car-data.svg`; also: `/studio/icons/avd/device-car.svg`, `/studio/icons/avd/device-automotive.svg`, `/studio/icons/wizards/modules/automotive.svg`, `/studio/icons/device-explorer/physical-device-car.svg`, `/studio/icons/layout-editor/toolbar/device-automotive.svg`
- [x] `/icons/left-panel-close.svg`; also: `/studio/icons/common/left-panel-close.svg`
- [x] `/icons/left-panel-open.svg`; also: `/studio/icons/common/left-panel-open.svg`
- [x] `/icons/logout.svg`; also: `/studio/icons/common/logout.svg`
- [x] `/icons/send-feedback.svg`; also: `/intui/icons/send-feedback.svg`, `/studio/icons/shell/telemetry/send-feedback.svg`
- [x] `/icons/status-bar-nep-default.svg`; also: `/studio/icons/shell/status-bar/nep-default.svg`
- [x] `/icons/status-bar-nep-pause.svg`; also: `/studio/icons/shell/status-bar/nep-pause.svg`
- [x] `/icons/status-bar-nep-request.svg`; also: `/studio/icons/shell/status-bar/nep-request.svg`
- [x] `/icons/status-bar-nep-unavailable.svg`; also: `/studio/icons/shell/status-bar/nep-unavailable.svg`
- [x] `/icons/tool-calls/adb.svg`; also: `/icons/agents-core/tool-calls/adb.svg`, `/studio/icons/shell/status-bar/adb-managed.svg`
- [x] `/studio/icons/avd/device-tv.svg`; also: `/studio/icons/wizards/modules/android-tv.svg`, `/studio/icons/layout-editor/toolbar/device-tv.svg`, `/studio/icons/device-explorer/physical-device-tv.svg`
- [x] `/studio/icons/avd/device-wear.svg`; also: `/studio/icons/wizards/modules/wear-os.svg`, `/studio/icons/layout-editor/toolbar/device-wear.svg`, `/studio/icons/device-explorer/physical-device-wear.svg`
- [x] `/studio/icons/common/back-arrow.svg`
- [x] `/studio/icons/common/clear.svg`
- [x] `/studio/icons/common/configure-columns.svg`
- [x] `/studio/icons/common/crop.svg`
- [x] `/studio/icons/common/down-right-arrow.svg`
- [x] `/studio/icons/common/error-stack.svg`
- [x] `/studio/icons/common/grid-view.svg`
- [x] `/studio/icons/common/import-data.svg`
- [x] `/studio/icons/common/info-inline.svg`
- [x] `/studio/icons/common/list-view.svg`
- [x] `/studio/icons/common/locked-inline.svg`
- [x] `/studio/icons/common/login.svg`
- [x] `/studio/icons/common/missing.svg`
- [x] `/studio/icons/common/overflow.svg`
- [x] `/studio/icons/common/property-bound-focus-large.svg` (14×24)
- [x] `/studio/icons/common/property-bound-focus.svg` (14×20)
- [x] `/studio/icons/common/property-bound-large.svg` (14×24)
- [x] `/studio/icons/common/property-bound.svg` (14×20)
- [x] `/studio/icons/common/property-unbound-focus-large.svg` (14×24)

## D100: Android Studio: main window, common icons and wizards (2 of 3)

- [x] `/studio/icons/common/property-unbound-focus.svg` (14×20)
- [x] `/studio/icons/common/property-unbound-large.svg` (14×24)
- [x] `/studio/icons/common/property-unbound.svg` (14×20)
- [x] `/studio/icons/common/reorder.svg`
- [x] `/studio/icons/common/success-inline.svg`
- [x] `/studio/icons/common/typo-stack.svg`
- [x] `/studio/icons/common/warning-stack.svg`
- [x] `/studio/icons/common/weak-warning-stack.svg`
- [x] `/studio/icons/common/zoom-actual.svg`
- [x] `/studio/icons/common/zoom-fit-view.svg`
- [x] `/studio/icons/common/zoom-select.svg`
- [x] `/studio/icons/gutter-icons/app-quality-insights.svg` (14×14); same name: `/studio/icons/shell/tool-windows/app-quality-insights.svg`, `/studio/icons/shell/tool-windows/app-quality-insights@20x20.svg`
- [x] `/studio/icons/gutter-icons/composable-function.svg` (14×14)
- [x] `/studio/icons/gutter-icons/issue.svg` (14×14)
- [x] `/studio/icons/gutter-icons/resource-picker.svg` (14×14)
- [x] `/studio/icons/gutter-icons/run-on-device.svg` (14×14)
- [x] `/studio/icons/misc/build-type.svg`
- [x] `/studio/icons/misc/dependency-consumer.svg`; same name: `/studio/icons/gutter-icons/dependency-consumer.svg`
- [x] `/studio/icons/misc/dependency-provider.svg`; same name: `/studio/icons/gutter-icons/dependency-provider.svg`
- [x] `/studio/icons/misc/gradle-variable.svg`
- [x] `/studio/icons/misc/product-flavor-dimension.svg`
- [x] `/studio/icons/misc/product-flavor.svg`
- [x] `/studio/icons/misc/project-system-variant.svg`
- [x] `/studio/icons/misc/signing-config.svg`
- [x] `/studio/icons/misc/tutorial-indicator.svg` (18×18)
- [x] `/studio/icons/shell/filetree/activity.svg`
- [x] `/studio/icons/shell/filetree/android-file.svg`
- [x] `/studio/icons/shell/filetree/android-module.svg`
- [x] `/studio/icons/shell/filetree/android-test-root.svg`
- [x] `/studio/icons/shell/filetree/feature-module.svg`
- [x] `/studio/icons/shell/filetree/instant-apps.svg`
- [x] `/studio/icons/shell/filetree/library-module.svg`
- [x] `/studio/icons/shell/filetree/manifest-file.svg`

## D101: Android Studio: main window, common icons and wizards (3 of 3)

- [x] `/studio/icons/shell/filetree/render-script.svg`
- [x] `/studio/icons/shell/filetree/sceneform-asset-description-file.svg`
- [x] `/studio/icons/shell/filetree/sceneform-binary.svg`
- [x] `/studio/icons/shell/menu/database-inspector.svg`; also: `/studio/icons/shell/tool-windows/database-inspector.svg`, `/studio/icons/shell/tool-windows/database-inspector@20x20.svg`
- [x] `/studio/icons/shell/menu/layout-inspector.svg`
- [x] `/studio/icons/shell/menu/network-inspector.svg`
- [x] `/studio/icons/shell/menu/studio-labs.svg`
- [x] `/studio/icons/shell/menu/theme-editor.svg`
- [x] `/studio/icons/shell/status-bar/adb-unmanaged.svg`
- [x] `/studio/icons/shell/status-bar/essentials-mode.svg`
- [x] `/studio/icons/shell/tool-windows/agp-upgrade-assistant.svg`; also: `/studio/icons/shell/tool-windows/agp-upgrade-assistant@20x20.svg`
- [x] `/studio/icons/shell/tool-windows/app-links-assistant.svg`; also: `/studio/icons/shell/tool-windows/app-links-assistant@20x20.svg`
- [x] `/studio/icons/shell/tool-windows/captures.svg`; also: `/studio/icons/shell/tool-windows/captures@20x20.svg`
- [x] `/studio/icons/shell/tool-windows/device-explorer.svg`; also: `/studio/icons/shell/tool-windows/device-explorer@20x20.svg`
- [x] `/studio/icons/shell/tool-windows/inspection.svg`; also: `/studio/icons/shell/tool-windows/inspection@20x20.svg`
- [x] `/studio/icons/shell/tool-windows/lint.svg`; also: `/studio/icons/shell/tool-windows/lint@20x20.svg`
- [x] `/studio/icons/shell/tool-windows/multi-preview.svg`; also: `/studio/icons/shell/tool-windows/multi-preview@20x20.svg`
- [x] `/studio/icons/shell/toolbar/apply-code-swap.svg`; also: `/studio/icons/shell/toolbar/apply-code-swap@20x20.svg`
- [x] `/studio/icons/shell/toolbar/attach-debugger.svg`; also: `/studio/icons/shell/toolbar/attach-debugger@20x20.svg`
- [x] `/studio/icons/shell/toolbar/build-module.svg`; also: `/studio/icons/shell/toolbar/build-module@20x20.svg`
- [x] `/studio/icons/shell/toolbar/build-run-configuration.svg`; also: `/studio/icons/shell/toolbar/build-run-configuration@20x20.svg`
- [x] `/studio/icons/shell/toolbar/gradle-sync.svg`; also: `/studio/icons/shell/toolbar/gradle-sync@20x20.svg`
- [x] `/studio/icons/shell/toolbar/user-profile-active.svg`; also: `/studio/icons/shell/toolbar/user-profile-active@20x20.svg`
- [x] `/studio/icons/wear/complications-run-config.svg`
- [x] `/studio/icons/wear/tiles-run-config.svg`
- [x] `/studio/icons/wear/watch-face-run-config.svg`
- [x] `/studio/icons/wizards/modules/android-library.svg`
- [x] `/studio/icons/wizards/modules/android-things.svg`
- [x] `/studio/icons/wizards/modules/baseline-profile-generate.svg` (15×14)
- [x] `/studio/icons/wizards/modules/baseline-profile.svg`
- [x] `/studio/icons/wizards/modules/benchmark.svg`
- [x] `/studio/icons/wizards/modules/dynamic-feature.svg`
- [x] `/studio/icons/wizards/modules/instant-dynamic-feature.svg`
- [x] `/studio/icons/wizards/modules/phone-tablet.svg`

## D102: Android Studio: layout, navigation and Compose editors (1 of 5)

- [x] `/icons/composable-function.svg`; also: `/studio/icons/compose/editor/composable-function.svg`; same name: `/studio/icons/layout-editor/palette/composable-function.svg`
- [x] `/icons/show-password.svg`; also: `/studio/icons/layout-editor/properties/visible.svg`, `/studio/icons/layout-editor/toolbar/hide-constraints.svg`
- [x] `/icons/tool-calls/deploy-to-device.svg`; also: `/studio/icons/compose/toolbar/run-on-device.svg`, `/icons/agents-core/tool-calls/deploy-to-device.svg`
- [x] `/icons/tool-calls/ui-check.svg`; also: `/icons/agents-core/tool-calls/ui-check.svg`, `/studio/icons/compose/toolbar/ui-check.svg`
- [x] `/studio/icons/compose/toolbar/freeze-animation.svg`
- [x] `/studio/icons/compose/toolbar/inspect-preview.svg`
- [x] `/studio/icons/compose/toolbar/interactive-preview.svg`
- [x] `/studio/icons/compose/toolbar/resize-toolbar.svg`
- [x] `/studio/icons/compose/toolbar/stop-interactive-mode.svg`
- [x] `/studio/icons/layout-editor/extras/download-overlay-legacy-large.svg` (24×24)
- [x] `/studio/icons/layout-editor/extras/download-overlay-legacy.svg`
- [x] `/studio/icons/layout-editor/extras/pipette-large.svg` (24×24)
- [x] `/studio/icons/layout-editor/extras/root-inline.svg`
- [x] `/studio/icons/layout-editor/menu/cast.svg`
- [x] `/studio/icons/layout-editor/menu/item.svg`; also: `/studio/icons/layout-editor/palette/list-view.svg`, `/studio/icons/layout-editor/palette/recycler-view.svg`; sister: actions/misc/item
- [x] `/studio/icons/layout-editor/motion/add-constraint-set.svg`
- [x] `/studio/icons/layout-editor/motion/add-gesture.svg`
- [x] `/studio/icons/layout-editor/motion/add-keyframe.svg`
- [x] `/studio/icons/layout-editor/motion/add-transition.svg`
- [x] `/studio/icons/layout-editor/motion/base-layout.svg`
- [x] `/studio/icons/layout-editor/motion/constraint-set.svg`; also: `/studio/icons/layout-editor/palette/constraint-set.svg`, `/studio/icons/layout-editor/toolbar/constraint-set.svg`
- [x] `/studio/icons/layout-editor/motion/end-constraint.svg`
- [x] `/studio/icons/layout-editor/motion/gesture.svg`
- [x] `/studio/icons/layout-editor/motion/go-to-end.svg`
- [x] `/studio/icons/layout-editor/motion/go-to-start.svg`
- [x] `/studio/icons/layout-editor/motion/keyframe.svg`
- [x] `/studio/icons/layout-editor/motion/loop.svg`
- [x] `/studio/icons/layout-editor/motion/max-scale.svg`
- [x] `/studio/icons/layout-editor/motion/min-scale.svg`
- [x] `/studio/icons/layout-editor/motion/motion-layout.svg`; also: `/studio/icons/compose/toolbar/animation-inspector.svg`
- [x] `/studio/icons/layout-editor/motion/next-tick.svg`
- [x] `/studio/icons/layout-editor/motion/play-yoyo.svg`
- [x] `/studio/icons/layout-editor/motion/play.svg`
- [x] `/studio/icons/layout-editor/motion/previous-tick.svg`
- [x] `/studio/icons/layout-editor/motion/slow-motion.svg`
- [x] `/studio/icons/layout-editor/motion/start-constraint.svg`
- [x] `/studio/icons/layout-editor/motion/timeline-add.svg`
- [x] `/studio/icons/layout-editor/motion/timeline-end-constraint.svg`
- [x] `/studio/icons/layout-editor/motion/timeline-keyframe-header.svg`
- [x] `/studio/icons/layout-editor/motion/timeline-keyframe.svg`
- [x] `/studio/icons/layout-editor/motion/timeline-start-constraint.svg`
- [x] `/studio/icons/layout-editor/motion/transition.svg`
- [x] `/studio/icons/layout-editor/palette/ad-view.svg`
- [x] `/studio/icons/layout-editor/palette/adapter-view-flipper.svg`

## D103: Android Studio: layout, navigation and Compose editors (2 of 5)

- [x] `/studio/icons/layout-editor/palette/app-bar-layout.svg`
- [x] `/studio/icons/layout-editor/palette/auto-complete-text-view.svg`
- [x] `/studio/icons/layout-editor/palette/barrier-horizontal.svg`; same name: `/studio/icons/layout-editor/toolbar/barrier-horizontal.svg`
- [x] `/studio/icons/layout-editor/palette/barrier-vertical.svg`; same name: `/studio/icons/layout-editor/toolbar/barrier-vertical.svg`
- [x] `/studio/icons/layout-editor/palette/bottom-app-bar.svg`
- [x] `/studio/icons/layout-editor/palette/bottom-navigation-view.svg`
- [x] `/studio/icons/layout-editor/palette/button.svg`
- [x] `/studio/icons/layout-editor/palette/card-view.svg`
- [x] `/studio/icons/layout-editor/palette/checked-text-view.svg`
- [x] `/studio/icons/layout-editor/palette/chip-group.svg`
- [x] `/studio/icons/layout-editor/palette/chip.svg`
- [x] `/studio/icons/layout-editor/palette/collapsing-toolbar-layout.svg`
- [x] `/studio/icons/layout-editor/palette/constraint-helper.svg`
- [x] `/studio/icons/layout-editor/palette/constraint-layout.svg`
- [x] `/studio/icons/layout-editor/palette/coordinator-layout.svg`
- [x] `/studio/icons/layout-editor/palette/custom-view.svg`
- [x] `/studio/icons/layout-editor/palette/date-picker.svg`
- [x] `/studio/icons/layout-editor/palette/dialog-popup.svg`
- [x] `/studio/icons/layout-editor/palette/edit-text.svg`
- [x] `/studio/icons/layout-editor/palette/expandable-list-view.svg`
- [x] `/studio/icons/layout-editor/palette/floating-action-button.svg`
- [x] `/studio/icons/layout-editor/palette/frame-layout.svg`
- [x] `/studio/icons/layout-editor/palette/grid-layout.svg`
- [x] `/studio/icons/layout-editor/palette/grid-view.svg`
- [x] `/studio/icons/layout-editor/palette/horizontal-divider.svg`
- [x] `/studio/icons/layout-editor/palette/horizontal-scroll-view.svg`
- [x] `/studio/icons/layout-editor/palette/image-button.svg`
- [x] `/studio/icons/layout-editor/palette/image-switcher.svg`
- [x] `/studio/icons/layout-editor/palette/layer.svg`; same name: `/studio/icons/layout-editor/toolbar/layer.svg`
- [x] `/studio/icons/layout-editor/palette/linear-layout-horz.svg`
- [x] `/studio/icons/layout-editor/palette/linear-layout-vert.svg`
- [x] `/studio/icons/layout-editor/palette/multi-auto-complete-text-view.svg`
- [x] `/studio/icons/layout-editor/palette/nav-host-fragment.svg`
- [x] `/studio/icons/layout-editor/palette/nested-scroll-view.svg`
- [x] `/studio/icons/layout-editor/palette/number-decimal-textfield.svg`
- [x] `/studio/icons/layout-editor/palette/number-picker.svg`
- [x] `/studio/icons/layout-editor/palette/number-signed-textfield.svg`
- [x] `/studio/icons/layout-editor/palette/number-textfield.svg`
- [x] `/studio/icons/layout-editor/palette/password-numeric-textfield.svg`
- [x] `/studio/icons/layout-editor/palette/password-textfield.svg`
- [x] `/studio/icons/layout-editor/palette/progress-bar-horizontal.svg`
- [x] `/studio/icons/layout-editor/palette/progress-bar.svg`
- [x] `/studio/icons/layout-editor/palette/quick-contact-badge.svg`
- [x] `/studio/icons/layout-editor/palette/radio-group.svg`

## D104: Android Studio: layout, navigation and Compose editors (3 of 5)

- [x] `/studio/icons/layout-editor/palette/relative-layout.svg`
- [x] `/studio/icons/layout-editor/palette/request-focus.svg`
- [x] `/studio/icons/layout-editor/palette/scroll-view.svg`
- [x] `/studio/icons/layout-editor/palette/seek-bar-discrete.svg`
- [x] `/studio/icons/layout-editor/palette/seek-bar.svg`
- [x] `/studio/icons/layout-editor/palette/space.svg`
- [x] `/studio/icons/layout-editor/palette/stack-view.svg`
- [x] `/studio/icons/layout-editor/palette/surface-view.svg`
- [x] `/studio/icons/layout-editor/palette/tab-host.svg`
- [x] `/studio/icons/layout-editor/palette/tab-item.svg`; also: `/studio/icons/layout-editor/palette/tab-widget.svg`
- [x] `/studio/icons/layout-editor/palette/table-row.svg`
- [x] `/studio/icons/layout-editor/palette/text-switcher.svg`
- [x] `/studio/icons/layout-editor/palette/text-view.svg`
- [x] `/studio/icons/layout-editor/palette/time-picker.svg`
- [x] `/studio/icons/layout-editor/palette/toggle-button.svg`
- [x] `/studio/icons/layout-editor/palette/unknown-view.svg`
- [x] `/studio/icons/layout-editor/palette/vertical-divider.svg`
- [x] `/studio/icons/layout-editor/palette/video-view.svg`
- [x] `/studio/icons/layout-editor/palette/view-animator.svg`
- [x] `/studio/icons/layout-editor/palette/view-flipper.svg`
- [x] `/studio/icons/layout-editor/palette/view-pager.svg`
- [x] `/studio/icons/layout-editor/palette/view-stub.svg`
- [x] `/studio/icons/layout-editor/palette/view-switcher.svg`
- [x] `/studio/icons/layout-editor/palette/web-view.svg`
- [x] `/studio/icons/layout-editor/properties/add-connection.svg`
- [x] `/studio/icons/layout-editor/properties/design-property-enabled.svg` (12×12)
- [x] `/studio/icons/layout-editor/properties/design-property.svg` (12×12)
- [x] `/studio/icons/layout-editor/properties/favorites.svg`
- [x] `/studio/icons/layout-editor/properties/flag.svg` (14×14)
- [x] `/studio/icons/layout-editor/properties/gone-tools-attribute.svg`
- [x] `/studio/icons/layout-editor/properties/gone.svg`; also: `/studio/icons/layout-editor/extras/visibility-gone-inline.svg`
- [x] `/studio/icons/layout-editor/properties/invisible-tools-attribute.svg`
- [x] `/studio/icons/layout-editor/properties/modify-nav.svg`
- [x] `/studio/icons/layout-editor/properties/modify-text.svg`
- [x] `/studio/icons/layout-editor/properties/modify-theme.svg`
- [x] `/studio/icons/layout-editor/properties/packed-horizontal.svg`
- [x] `/studio/icons/layout-editor/properties/packed-vertical.svg`
- [x] `/studio/icons/layout-editor/properties/spread-horizontal.svg`
- [x] `/studio/icons/layout-editor/properties/spread-inside-horizontal.svg`
- [x] `/studio/icons/layout-editor/properties/spread-inside-vertical.svg`
- [x] `/studio/icons/layout-editor/properties/spread-vertical.svg`
- [x] `/studio/icons/layout-editor/properties/text-align-center.svg`
- [x] `/studio/icons/layout-editor/properties/text-align-layout-left.svg`
- [x] `/studio/icons/layout-editor/properties/text-align-layout-right.svg`
- [x] `/studio/icons/layout-editor/properties/text-align-left.svg`

## D105: Android Studio: layout, navigation and Compose editors (4 of 5)

- [x] `/studio/icons/layout-editor/properties/text-align-right.svg`
- [x] `/studio/icons/layout-editor/properties/text-style-bold.svg`
- [x] `/studio/icons/layout-editor/properties/text-style-italic.svg`
- [x] `/studio/icons/layout-editor/properties/text-style-uppercase.svg`
- [x] `/studio/icons/layout-editor/properties/toggle-properties.svg`
- [x] `/studio/icons/layout-editor/properties/visible-tools-attribute.svg`
- [x] `/studio/icons/layout-editor/toolbar/accessibility.svg`; sister: objects/accessibility
- [x] `/studio/icons/layout-editor/toolbar/add-component.svg`
- [x] `/studio/icons/layout-editor/toolbar/add-locale.svg`
- [x] `/studio/icons/layout-editor/toolbar/auto-correct-off.svg`
- [x] `/studio/icons/layout-editor/toolbar/baseline-aligned-off.svg`
- [x] `/studio/icons/layout-editor/toolbar/baseline-aligned.svg`
- [x] `/studio/icons/layout-editor/toolbar/bottom-aligned-constraint.svg`
- [x] `/studio/icons/layout-editor/toolbar/bottom-aligned.svg`
- [x] `/studio/icons/layout-editor/toolbar/center-horizontal-parent.svg`
- [x] `/studio/icons/layout-editor/toolbar/center-vertical-parent.svg`
- [x] `/studio/icons/layout-editor/toolbar/center-vertical.svg`
- [x] `/studio/icons/layout-editor/toolbar/clear-constraints.svg`
- [x] `/studio/icons/layout-editor/toolbar/clear-weight.svg`
- [x] `/studio/icons/layout-editor/toolbar/constrain-bottom-to-bottom.svg`
- [x] `/studio/icons/layout-editor/toolbar/constrain-bottom-to-top.svg`
- [x] `/studio/icons/layout-editor/toolbar/constrain-end-to-end.svg`
- [x] `/studio/icons/layout-editor/toolbar/constrain-end-to-start.svg`
- [x] `/studio/icons/layout-editor/toolbar/constrain-start-to-end.svg`
- [x] `/studio/icons/layout-editor/toolbar/constrain-start-to-start.svg`
- [x] `/studio/icons/layout-editor/toolbar/constrain-top-to-bottom.svg`
- [x] `/studio/icons/layout-editor/toolbar/constrain-top-to-top.svg`
- [x] `/studio/icons/layout-editor/toolbar/create-constraints.svg`
- [x] `/studio/icons/layout-editor/toolbar/create-horiz-chain.svg`
- [x] `/studio/icons/layout-editor/toolbar/create-vert-chain.svg`
- [x] `/studio/icons/layout-editor/toolbar/cycle-chain-packed.svg`
- [x] `/studio/icons/layout-editor/toolbar/cycle-chain-spread-inline.svg`
- [x] `/studio/icons/layout-editor/toolbar/cycle-chain-spread.svg`
- [x] `/studio/icons/layout-editor/toolbar/device-desktop.svg`
- [x] `/studio/icons/layout-editor/toolbar/device-phone.svg`
- [x] `/studio/icons/layout-editor/toolbar/device-screen.svg`
- [x] `/studio/icons/layout-editor/toolbar/device-tablet.svg`
- [x] `/studio/icons/layout-editor/toolbar/distribute-horizontal-constraint.svg`
- [x] `/studio/icons/layout-editor/toolbar/distribute-horizontal.svg`; sister: actions/alignment/distribute-horizontal
- [x] `/studio/icons/layout-editor/toolbar/distribute-vertical-constraint.svg`
- [x] `/studio/icons/layout-editor/toolbar/distribute-vertical.svg`; sister: actions/alignment/distribute-vertical
- [x] `/studio/icons/layout-editor/toolbar/distribute-weight.svg`
- [x] `/studio/icons/layout-editor/toolbar/empty-flag.svg`
- [x] `/studio/icons/layout-editor/toolbar/expand-horizontal.svg`

## D106: Android Studio: layout, navigation and Compose editors (5 of 5)

- [x] `/studio/icons/layout-editor/toolbar/expand-to-fit.svg`
- [x] `/studio/icons/layout-editor/toolbar/expand-vertical.svg`
- [x] `/studio/icons/layout-editor/toolbar/horizontal-center-aligned-constraint.svg`
- [x] `/studio/icons/layout-editor/toolbar/horizontal-center-aligned.svg`
- [x] `/studio/icons/layout-editor/toolbar/infer-constraints.svg`
- [x] `/studio/icons/layout-editor/toolbar/insert-horiz-chain.svg`
- [x] `/studio/icons/layout-editor/toolbar/insert-vert-chain.svg`
- [x] `/studio/icons/layout-editor/toolbar/margin.svg`
- [x] `/studio/icons/layout-editor/toolbar/match-parent-height.svg`
- [x] `/studio/icons/layout-editor/toolbar/match-parent-width.svg`
- [x] `/studio/icons/layout-editor/toolbar/move-down-vert-chain.svg`
- [x] `/studio/icons/layout-editor/toolbar/move-left-horiz-chain.svg`
- [x] `/studio/icons/layout-editor/toolbar/move-right-horiz-chain.svg`
- [x] `/studio/icons/layout-editor/toolbar/move-up-vert-chain.svg`
- [x] `/studio/icons/layout-editor/toolbar/normal-render.svg`
- [x] `/studio/icons/layout-editor/toolbar/orient-horizontal.svg`
- [x] `/studio/icons/layout-editor/toolbar/orient-vertical.svg`
- [x] `/studio/icons/layout-editor/toolbar/pan-tool-selected.svg`
- [x] `/studio/icons/layout-editor/toolbar/pan-tool.svg`
- [x] `/studio/icons/layout-editor/toolbar/remove-from-horiz-chain.svg`
- [x] `/studio/icons/layout-editor/toolbar/remove-from-vert-chain.svg`
- [x] `/studio/icons/layout-editor/toolbar/right-aligned-constraint.svg`
- [x] `/studio/icons/layout-editor/toolbar/theme-button.svg`
- [x] `/studio/icons/layout-editor/toolbar/tools-attribute-off.svg`
- [x] `/studio/icons/layout-editor/toolbar/tools-attribute-on.svg`
- [x] `/studio/icons/layout-editor/toolbar/top-aligned-constraint.svg`
- [x] `/studio/icons/layout-editor/toolbar/top-aligned.svg`
- [x] `/studio/icons/layout-editor/toolbar/variants.svg`
- [x] `/studio/icons/layout-editor/toolbar/vertical-center-aligned-constraint.svg`
- [x] `/studio/icons/layout-editor/toolbar/vertical-center-aligned.svg`
- [x] `/studio/icons/layout-editor/toolbar/view-mode.svg`
- [x] `/studio/icons/layout-editor/toolbar/viewport-render.svg`
- [x] `/studio/icons/layout-editor/toolbar/wrap-height.svg`
- [x] `/studio/icons/layout-editor/toolbar/wrap-width.svg`
- [x] `/studio/icons/nav-editor/properties/pop-action.svg`
- [x] `/studio/icons/nav-editor/properties/source.svg`
- [x] `/studio/icons/nav-editor/toolbar/action.svg`; also: `/studio/icons/nav-editor/properties/action.svg`
- [x] `/studio/icons/nav-editor/toolbar/add-destination.svg`
- [x] `/studio/icons/nav-editor/toolbar/assign-start.svg`
- [x] `/studio/icons/nav-editor/toolbar/auto-arrange.svg`
- [x] `/studio/icons/nav-editor/toolbar/deeplink.svg`; also: `/studio/icons/nav-editor/properties/deeplink.svg`
- [x] `/studio/icons/nav-editor/tree/activity.svg`
- [x] `/studio/icons/nav-editor/tree/fragment.svg`; same name: `/studio/icons/layout-editor/palette/fragment.svg`
- [x] `/studio/icons/nav-editor/tree/include-graph.svg`
- [x] `/studio/icons/nav-editor/tree/nested-graph.svg`; also: `/studio/icons/nav-editor/toolbar/nested-graph.svg`

## D107: Android Studio: devices and emulator (1 of 3)

- [x] `/icons/device-pose.svg`; also: `/studio/icons/emulator/menu/virtual_sensors.svg`
- [x] `/icons/tool-calls/connection.svg`; also: `/studio/icons/avd/connection-generic.svg`, `/icons/agents-core/tool-calls/connection.svg`
- [x] `/oem-labs-assets-offline/google/car.svg`; also: `/studio/icons/device-explorer/firebase-device-car.svg`; same name: `/oem-labs-assets-offline/unknown/car.svg`, `/studio/icons/device-explorer/oem-lab-device-car.svg`, `/oem-labs-assets-offline/google_cloud/car.svg`, `/studio/icons/device-explorer/gc-device-car.svg`; sister: applets/car
- [x] `/oem-labs-assets-offline/google/phone.svg`; also: `/studio/icons/device-explorer/firebase-device-phone.svg`; same name: `/oem-labs-assets-offline/unknown/phone.svg`, `/oem-labs-assets-offline/google/ai_glasses.svg`, `/oem-labs-assets-offline/google/xr_headset.svg`, `/oem-labs-assets-offline/unknown/ai_glasses.svg`, `/oem-labs-assets-offline/unknown/xr_headset.svg`, `/oem-labs-assets-offline/google_cloud/ai_glasses.svg`, `/oem-labs-assets-offline/google_cloud/xr_headset.svg`, `/studio/icons/device-explorer/oem-lab-device-phone.svg`, `/oem-labs-assets-offline/google_cloud/phone.svg`, `/studio/icons/device-explorer/gc-device-phone.svg`
- [x] `/oem-labs-assets-offline/google/tv.svg`; also: `/studio/icons/device-explorer/firebase-device-tv.svg`; same name: `/oem-labs-assets-offline/unknown/tv.svg`, `/studio/icons/device-explorer/oem-lab-device-tv.svg`, `/oem-labs-assets-offline/google_cloud/tv.svg`, `/studio/icons/device-explorer/gc-device-tv.svg`
- [x] `/oem-labs-assets-offline/google/wear.svg`; also: `/studio/icons/device-explorer/firebase-device-wear.svg`; same name: `/oem-labs-assets-offline/unknown/wear.svg`, `/studio/icons/device-explorer/oem-lab-device-wear.svg`, `/oem-labs-assets-offline/google_cloud/wear.svg`, `/studio/icons/device-explorer/gc-device-wear.svg`
- [x] `/studio/icons/avd/connection-usb.svg`
- [x] `/studio/icons/avd/connection-wifi.svg`
- [x] `/studio/icons/avd/device-desktop.svg`
- [x] `/studio/icons/avd/device-glass.svg`; also: `/studio/icons/device-explorer/physical-device-glass.svg`
- [x] `/studio/icons/avd/device-mobile.svg`
- [x] `/studio/icons/avd/device-tablet.svg`
- [x] `/studio/icons/avd/start-mirror.svg`
- [x] `/studio/icons/avd/start-reservation.svg`
- [x] `/studio/icons/avd/status-available-low.svg`
- [x] `/studio/icons/avd/status-available-moderate.svg`
- [x] `/studio/icons/avd/status-decorator-offline.svg`
- [x] `/studio/icons/avd/status-decorator-online.svg`
- [x] `/studio/icons/avd/stop-mirror.svg`
- [x] `/studio/icons/device-configuration/country-code.svg`
- [x] `/studio/icons/device-configuration/density.svg`
- [x] `/studio/icons/device-configuration/dimension.svg`
- [x] `/studio/icons/device-configuration/layout-direction.svg`
- [x] `/studio/icons/device-configuration/navigation-method.svg`
- [x] `/studio/icons/device-configuration/navigation-state.svg`
- [x] `/studio/icons/device-configuration/network-code.svg`
- [x] `/studio/icons/device-configuration/orientation.svg`
- [x] `/studio/icons/device-configuration/screen-height.svg`
- [x] `/studio/icons/device-configuration/screen-ratio.svg`
- [x] `/studio/icons/device-configuration/screen-roundness.svg`
- [x] `/studio/icons/device-configuration/screen-size.svg`

## D108: Android Studio: devices and emulator (2 of 3)

- [x] `/studio/icons/device-configuration/screen-width.svg`
- [x] `/studio/icons/device-configuration/smallest-screen-size.svg`
- [x] `/studio/icons/device-configuration/text-input.svg`
- [x] `/studio/icons/device-configuration/touch-screen.svg`
- [x] `/studio/icons/device-configuration/ui-mode.svg`
- [x] `/studio/icons/device-configuration/version.svg`
- [x] `/studio/icons/device-explorer/database-folder.svg`
- [x] `/studio/icons/device-explorer/device-lab-settings.svg`
- [x] `/studio/icons/device-explorer/device-paired.svg`
- [x] `/studio/icons/device-explorer/firebase-device-desktop.svg`
- [x] `/studio/icons/device-explorer/gc-device-desktop.svg`
- [x] `/studio/icons/device-explorer/multiple-devices.svg`
- [x] `/studio/icons/device-explorer/oem-lab-device-desktop.svg`
- [x] `/studio/icons/device-explorer/physical-device-headset.svg`
- [x] `/studio/icons/device-explorer/physical-device-things.svg`
- [x] `/studio/icons/device-explorer/sd-card-folder.svg`
- [x] `/studio/icons/device-explorer/shared-prefs.svg`
- [x] `/studio/icons/device-explorer/virtual-device-car.svg`
- [x] `/studio/icons/device-explorer/virtual-device-desktop.svg`
- [x] `/studio/icons/device-explorer/virtual-device-glass.svg`
- [x] `/studio/icons/device-explorer/virtual-device-headset.svg`
- [x] `/studio/icons/device-explorer/virtual-device-tv.svg`
- [x] `/studio/icons/device-explorer/virtual-device-wear.svg`
- [x] `/studio/icons/emulator/menu/mode-desktop.svg`
- [x] `/studio/icons/emulator/menu/mode-tablet.svg`
- [x] `/studio/icons/emulator/menu/posture-closed.svg`
- [x] `/studio/icons/emulator/menu/posture-dual-display.svg`
- [x] `/studio/icons/emulator/menu/posture-flipped.svg`
- [x] `/studio/icons/emulator/menu/posture-half-folded.svg`
- [x] `/studio/icons/emulator/menu/posture-rear-display.svg`
- [x] `/studio/icons/emulator/menu/posture-tent.svg`
- [x] `/studio/icons/emulator/snapshots/invalid-snapshot-decorator.svg`

## D109: Android Studio: devices and emulator (3 of 3)

- [x] `/studio/icons/emulator/snapshots/load-snapshot.svg`
- [x] `/studio/icons/emulator/toolbar/device-settings.svg`
- [x] `/studio/icons/emulator/toolbar/overview.svg`
- [x] `/studio/icons/emulator/toolbar/power-menu.svg`
- [x] `/studio/icons/emulator/toolbar/resize-desktop.svg`
- [x] `/studio/icons/emulator/toolbar/resize-foldable.svg`
- [x] `/studio/icons/emulator/toolbar/resize-phone.svg`
- [x] `/studio/icons/emulator/toolbar/resize-tablet.svg`
- [x] `/studio/icons/emulator/toolbar/screen-record.svg`
- [x] `/studio/icons/emulator/toolbar/snapshots.svg`
- [x] `/studio/icons/emulator/tv/dashboard.svg`
- [x] `/studio/icons/emulator/tv/live-channels.svg`
- [x] `/studio/icons/emulator/tv/watchlist.svg`
- [x] `/studio/icons/emulator/wear/button-1.svg`
- [x] `/studio/icons/emulator/wear/button-2.svg`
- [x] `/studio/icons/emulator/wear/health-services.svg`
- [x] `/studio/icons/emulator/wear/palm.svg`
- [x] `/studio/icons/emulator/wear/tilt.svg`
- [x] `/studio/icons/emulator/xr/dolly.svg`
- [x] `/studio/icons/emulator/xr/environment-day.svg`
- [x] `/studio/icons/emulator/xr/environment.svg`
- [x] `/studio/icons/emulator/xr/eye-gaze.svg`
- [x] `/studio/icons/emulator/xr/glasses-camera.svg`
- [x] `/studio/icons/emulator/xr/glasses-display.svg`
- [x] `/studio/icons/emulator/xr/glasses-touchbar.svg`
- [x] `/studio/icons/emulator/xr/hand-tracking.svg`
- [x] `/studio/icons/emulator/xr/interact.svg`
- [x] `/studio/icons/emulator/xr/mouse-keyboard-mode.svg`
- [x] `/studio/icons/emulator/xr/pan.svg`
- [x] `/studio/icons/emulator/xr/passthrough-off.svg`
- [x] `/studio/icons/emulator/xr/reset-position.svg`
- [x] `/studio/icons/emulator/xr/taskbar.svg`

## D110: Android Studio: profiler, inspectors, logs and tests (1 of 2)

- [x] `/studio/icons/app-quality-insights/anr-inline.svg`
- [x] `/studio/icons/app-quality-insights/anr-with-note.svg`
- [x] `/studio/icons/app-quality-insights/anr.svg`
- [x] `/studio/icons/app-quality-insights/early-signal.svg`
- [x] `/studio/icons/app-quality-insights/fatal-inline.svg`
- [x] `/studio/icons/app-quality-insights/fatal-with-note.svg`
- [x] `/studio/icons/app-quality-insights/fresh-signal.svg`
- [x] `/studio/icons/app-quality-insights/issue.svg`
- [x] `/studio/icons/app-quality-insights/non-fatal-inline.svg`
- [x] `/studio/icons/app-quality-insights/non-fatal-with-note.svg`
- [x] `/studio/icons/app-quality-insights/non-fatal.svg`
- [x] `/studio/icons/app-quality-insights/regressed-signal.svg`
- [x] `/studio/icons/app-quality-insights/repetitive-signal.svg`
- [x] `/studio/icons/database-inspector/allow-databases-to-close.svg`
- [x] `/studio/icons/database-inspector/database-forced-connection.svg`
- [x] `/studio/icons/database-inspector/database-offline.svg`
- [x] `/studio/icons/database-inspector/database-unavailable.svg`
- [x] `/studio/icons/database-inspector/keep-databases-open.svg`
- [x] `/studio/icons/database-inspector/new-query.svg`
- [x] `/studio/icons/database-inspector/primary-key.svg`
- [x] `/studio/icons/layout-inspector/panel/bottom-swap.svg`
- [x] `/studio/icons/layout-inspector/panel/left-vertical-swap.svg`
- [x] `/studio/icons/layout-inspector/panel/left-vertical.svg`
- [x] `/studio/icons/layout-inspector/panel/right-vertical-swap.svg`
- [x] `/studio/icons/layout-inspector/panel/right-vertical.svg`
- [x] `/studio/icons/layout-inspector/panel/vertical-split-swap.svg`
- [x] `/studio/icons/layout-inspector/panel/vertical-split.svg`
- [x] `/studio/icons/layout-inspector/toolbar/clear-overlay.svg`
- [x] `/studio/icons/layout-inspector/toolbar/degree.svg`
- [x] `/studio/icons/layout-inspector/toolbar/live-updates.svg`
- [x] `/studio/icons/layout-inspector/toolbar/load-overlay.svg`
- [x] `/studio/icons/layout-inspector/toolbar/mode-2d.svg`
- [x] `/studio/icons/layout-inspector/toolbar/mode-3d.svg`
- [x] `/studio/icons/layout-inspector/toolbar/recomposition-children-count.svg`
- [x] `/studio/icons/layout-inspector/toolbar/recomposition-count.svg`
- [x] `/studio/icons/logcat/input/favorite-filled-hover.svg`
- [x] `/studio/icons/logcat/input/favorite-filled.svg`
- [x] `/studio/icons/logcat/input/favorite-outline-hover.svg`
- [x] `/studio/icons/logcat/toolbar/crash-app.svg`
- [x] `/studio/icons/logcat/toolbar/wrap-text.svg`

## D111: Android Studio: profiler, inspectors, logs and tests (2 of 2)

- [x] `/studio/icons/profiler/events/allocation-tracking-full.svg` (22×22)
- [x] `/studio/icons/profiler/events/allocation-tracking-none.svg` (22×22)
- [x] `/studio/icons/profiler/events/allocation-tracking-sampled.svg` (22×22)
- [x] `/studio/icons/profiler/events/back-button.svg` (22×22)
- [x] `/studio/icons/profiler/events/garbage-event.svg` (22×22)
- [x] `/studio/icons/profiler/events/gps.svg` (22×22)
- [x] `/studio/icons/profiler/events/keyboard-event.svg` (22×22)
- [x] `/studio/icons/profiler/events/rotate-event.svg` (22×22)
- [x] `/studio/icons/profiler/memoryleakstask/leak-maybe.svg`
- [x] `/studio/icons/profiler/memoryleakstask/leak-no.svg`
- [x] `/studio/icons/profiler/memoryleakstask/leak-yes.svg`
- [x] `/studio/icons/profiler/overlays/array-stack.svg`
- [x] `/studio/icons/profiler/overlays/class-stack.svg`
- [x] `/studio/icons/profiler/overlays/field-stack.svg`
- [x] `/studio/icons/profiler/overlays/interface-stack.svg`
- [x] `/studio/icons/profiler/overlays/method-stack.svg`
- [x] `/studio/icons/profiler/overlays/package-stack.svg`
- [x] `/studio/icons/profiler/overlays/thread-suspended-stack.svg`
- [x] `/studio/icons/profiler/sessions/allocations.svg`
- [x] `/studio/icons/profiler/sessions/heap.svg`; also: `/studio/icons/profiler/toolbar/heap-dump.svg`
- [x] `/studio/icons/profiler/tasks/app-startup-insights.svg`
- [x] `/studio/icons/profiler/tasks/callstack-sample.svg`
- [x] `/studio/icons/profiler/tasks/find-memory-leaks.svg`
- [x] `/studio/icons/profiler/tasks/heap-dump.svg`
- [x] `/studio/icons/profiler/tasks/improve-energy-use.svg`
- [x] `/studio/icons/profiler/tasks/java-kotlin-allocations.svg`
- [x] `/studio/icons/profiler/tasks/java-kotlin-method-trace.svg`
- [x] `/studio/icons/profiler/tasks/live-view.svg`
- [x] `/studio/icons/profiler/tasks/native-allocations.svg`
- [x] `/studio/icons/profiler/tasks/reduce-jank.svg`
- [x] `/studio/icons/profiler/tasks/system-trace.svg`
- [x] `/studio/icons/profiler/tasks/view-power-consumption.svg`
- [x] `/studio/icons/profiler/toolbar/capture-clock.svg`
- [x] `/studio/icons/profiler/toolbar/expand-session.svg`
- [x] `/studio/icons/profiler/toolbar/force-garbage-collection.svg`
- [x] `/studio/icons/profiler/toolbar/pause-live.svg`
- [x] `/studio/icons/profiler/toolbar/select-entire-range.svg`
- [x] `/studio/icons/test/record-espresso-test.svg`
- [x] `/studio/icons/test/rich-test-result-error.svg`
- [x] `/studio/icons/test/rich-test-result-failed.svg`
- [x] `/studio/icons/test/rich-test-result-passed.svg`

## D112: Android Studio: Gemini (1 of 2)

- [x] `/icons/action_item_bullet.svg`
- [x] `/icons/agent-context.svg`
- [x] `/icons/agent-mode-query.svg`
- [x] `/icons/ai-action-toolbar.svg`
- [x] `/icons/ai-action.svg`; also: `/studio/icons/studio-bot/generic-ai-action.svg`
- [x] `/icons/ai-studio-provider.svg`
- [x] `/icons/ask-studio-bot.svg`
- [x] `/icons/blue_arrow.svg` (24×24)
- [x] `/icons/change-review.svg`; also: `/studio/icons/studio-bot/change-review.svg`
- [x] `/icons/cloud_alert.svg` (24×24)
- [x] `/icons/current-file-context.svg`
- [x] `/icons/diff-editor.svg`
- [x] `/icons/double-arrow-down.svg`
- [x] `/icons/down-right-arrow.svg`
- [x] `/icons/feature-chat.svg` (24×24)
- [x] `/icons/feature-completion.svg` (24×24)
- [x] `/icons/feature-quickfixes.svg` (23×22)
- [x] `/icons/generate-commit-message-gca.svg`
- [x] `/icons/generic-bot-toolwindow.svg`
- [x] `/icons/outlines_icon.svg` (20×20)
- [x] `/icons/pen_spark.svg` (12×12)
- [x] `/icons/permissions/strict.svg`; also: `/icons/tool-calls/security.svg`; sister: preferences/security
- [x] `/icons/permissions/supervised.svg`
- [x] `/icons/permissions/unrestricted.svg`
- [x] `/icons/planning/editor/add-comment.svg` (24×24)
- [x] `/icons/planning/editor/loupe.svg` (24×24)
- [x] `/icons/planning/editor/task-list-item-checked.svg`
- [x] `/icons/planning/editor/task-list-item-in-progress.svg`

## D113: Android Studio: Gemini (2 of 2)

- [x] `/icons/planning/editor/task-list-item-unchecked.svg`
- [x] `/icons/project-context-disabled.svg`
- [x] `/icons/quota_exhausted.svg` (24×24)
- [x] `/icons/quota_info.svg` (24×24)
- [x] `/icons/quota_warn.svg` (24×24)
- [x] `/icons/recent-files-context.svg`
- [x] `/icons/resolve-conflicts.svg`
- [x] `/icons/rules-context.svg`
- [x] `/icons/security-large.svg` (24×24)
- [x] `/icons/send-prompt.svg`
- [x] `/icons/show-recent-chats.svg`
- [x] `/icons/slash-action.svg`
- [x] `/icons/status-bar-active.svg`
- [x] `/icons/status-bar-gca-active.svg`
- [x] `/icons/status-bar-gca-ignored.svg`
- [x] `/icons/status-bar-gca-inactive.svg`
- [x] `/icons/status-bar-gca-offline.svg`
- [x] `/icons/status-bar-inactive.svg`
- [x] `/icons/status-bar-offline.svg`
- [x] `/icons/stop-query.svg`
- [x] `/icons/transform-doc.svg`
- [x] `/icons/transform-fix.svg`
- [x] `/icons/transform-simplify.svg`
- [x] `/icons/visibility.svg` (20×20); same name: `/icons/sml/visibility.svg`
- [x] `/icons/visibility_off.svg` (20×20); same name: `/icons/sml/visibility_off.svg`
- [x] `/icons/whitespace.svg`
- [x] `/studio/icons/assistant/app-links/missing-links.svg`
- [x] `/studio/icons/studio-bot/ask.svg`

## D114: Android Studio: other icons

- [x] `/icons/battery.svg`; sister: devices/battery
- [x] `/icons/camera.svg`
- [x] `/icons/car-rotary.svg`
- [x] `/icons/cellular.svg`
- [x] `/icons/displays.svg`
- [x] `/icons/filter/filterSelected.svg`
- [x] `/icons/fingerprint.svg`; sister: actions/system/fingerprint
- [x] `/icons/flag/flag.svg` (24×24)
- [x] `/icons/flag/flag_filled.svg` (24×24)
- [x] `/icons/flag/flag_greyed.svg` (24×24)
- [x] `/icons/landscape.svg`
- [x] `/icons/location.svg`
- [x] `/icons/phone.svg`
- [x] `/icons/reverse-landscape.svg`
- [x] `/icons/reverse-portrait.svg`
- [x] `/icons/sensor-replay.svg`
- [x] `/icons/sensors.svg`
- [x] `/icons/user-profile-active.svg`; also: `/intui/icons/user-profile-active.svg`, `/intui/icons/user-profile-active@20x20.svg`

## D115: Go, Rust, Kotlin, Groovy and other languages

- [x] `/org/jetbrains/kotlin/idea/icons/expui/convertJavaToKotlin.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/expui/fieldValueKotlin.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/expui/fieldVariableKotlin.svg`
- [x] `/org/jetbrains/kotlin/idea/icons/expui/functionKotlin.svg`

## D116: Android Studio: from A10 to A12

- [x] `/studio/icons/compose/toolbar/run-configuration.svg`
- [x] `/studio/icons/emulator/toolbar/fold.svg`; also: `/studio/icons/emulator/menu/posture-open.svg`, `/studio/icons/emulator/menu/mode-foldable.svg`
- [x] `/studio/icons/layout-editor/menu/switch.svg`
- [x] `/studio/icons/layout-editor/palette/flow.svg`; also: `/studio/icons/layout-editor/palette/grid-layout-compat.svg`
- [x] `/studio/icons/layout-editor/palette/guideline-horizontal.svg`
- [x] `/studio/icons/layout-editor/palette/guideline-vertical.svg`
- [x] `/studio/icons/layout-editor/palette/toolbar.svg`
- [x] `/studio/icons/layout-editor/palette/view.svg`
- [x] `/studio/icons/layout-inspector/panel/bottom.svg`

## A10: Known twins (1 of 1)

- [x] `actions/build/build` <- `/studio/icons/shell/tool-windows/build-variants@20x20.svg`
- [x] `actions/code/annotation` <- `/org/jetbrains/kotlin/idea/icons/expui/dslMarkerAnnotation.svg`
- [x] `actions/code/brackets` <- `/icons/codebase-references.svg`
- [x] `actions/code/package` <- `/studio/icons/shell/toolbar/sdk-manager@20x20.svg`
- [x] `actions/code/stack-frame` <- `/icons/frame/frame.svg`
- [x] `actions/code/struct` <- `/icons/tool-calls/task.svg`
- [x] `actions/code/xml-node` <- `/icons/transform-generate.svg`
- [x] `actions/edit/insert-link` <- `/icons/citations.svg`
- [x] `actions/edit/search` <- `/studio/icons/layout-editor/menu/search.svg`
- [x] `actions/favourites/favourites` <- `/studio/icons/layout-editor/properties/favorites-hover.svg`
- [x] `actions/navigation/exit` <- `/studio/icons/common/close.svg`
- [x] `actions/navigation/go-bottom` <- `/icons/scrollDown.svg`
- [x] `actions/symbols/error` <- `/icons/error-inline.svg`
- [x] `actions/symbols/eye` <- `/studio/icons/emulator/xr/passthrough-on.svg` **[choose]** or: actions/window/view-groups
- [x] `actions/symbols/warning` <- `/icons/warning-inline.svg`
- [x] `actions/table/table` <- `/studio/icons/app-quality-insights/details.svg`
- [x] `actions/user/user` <- `/icons/user-profile.svg`, `/intui/icons/user-profile@20x20.svg`
- [x] `actions/view/preview` <- `/icons/attach-image.svg`, `/icons/tool-calls/image.svg`, `/icons/agents-core/tool-calls/image.svg`
- [x] `actions/view/preview` <- `/studio/icons/layout-editor/properties/image-picker.svg`
- [x] `actions/view/view-hidden` <- `/icons/hide-password.svg`, `/studio/icons/layout-editor/properties/invisible.svg`, `/studio/icons/layout-editor/toolbar/show-constraints.svg`
- [x] `actions/window/view-list-tree` <- `/studio/icons/shell/tool-windows/component-tree@20x20.svg`
- [x] `devices/cellphone` <- `/icons/portrait.svg`, `/studio/icons/avd/device-phone.svg`, `/studio/icons/emulator/menu/mode-phone.svg`
- [x] `devices/cpu` <- `/icons/kernel/kernel.svg`
- [x] `devices/hardware` <- `/icons/tool-calls/device-manager.svg`, `/icons/agents-core/tool-calls/device-manager.svg`, `/studio/icons/shell/toolbar/device-manager@20x20.svg`
- [x] `emblems/checkmark` <- `/icons/success.svg`, `/studio/icons/common/success.svg`
- [x] `emblems/checkmark` <- `/studio/icons/shell/toolbar/apply-all-changes@20x20.svg`
- [x] `mime/application-x-designer` <- `/com/intellij/designer/toolWindowUIDesigner.svg`
- [x] `mime/document` <- `/icons/tool-calls/logcat.svg`, `/icons/agents-core/tool-calls/logcat.svg`
- [x] `network/globe` <- `/icons/tool-calls/web.svg`, `/icons/agents-core/tool-calls/web.svg`
- [x] `network/globe` <- `/studio/icons/layout-editor/palette/map-fragment.svg`
- [x] `objects/book` <- `/icons/tool-calls/knowledge.svg`, `/icons/agents-core/tool-calls/knowledge.svg`
- [x] `objects/clock` <- `/icons/tool-calls/timer.svg`, `/icons/agents-core/tool-calls/timer.svg`
- [x] `objects/clock` <- `/studio/icons/profiler/toolbar/clock.svg`, `/studio/icons/layout-editor/palette/analog-clock.svg`
- [x] `objects/compass` <- `/icons/add-dependency.svg`
- [x] `objects/key-grey` <- `/icons/api-key.svg`
- [x] `objects/stopwatch` <- `/studio/icons/shell/tool-windows/android-profiler@20x20.svg`
- [x] `objects/tools` <- `/studio/icons/shell/tool-windows/palette.svg`, `/studio/icons/shell/tool-windows/palette@20x20.svg`
- [x] `places/resources-folder` <- `/studio/icons/shell/tool-windows/visual-assets@20x20.svg`
- [x] `preferences/preferences` <- `/studio/icons/shell/tool-windows/attributes@20x20.svg` **[choose]** or: actions/tools/configure

## A11: Same name, to be checked (1 of 2)

- [x] `actions/code/bulb` <- `/icons/thinking.svg` **[check]**
- [x] `actions/code/hierarchy` <- `/icons/hierarchy/hierarchy.svg` **[check]**
- [x] `actions/code/interface-home` <- `/studio/icons/emulator/tv/home.svg` **[check]** or: places/home
- [x] `actions/code/struct` <- `/studio/icons/profiler/toolbar/record.svg` **[check]** or: emblems/record-mark
- [x] `actions/code/struct` <- `/studio/icons/shell/tool-windows/structure.svg`, `/studio/icons/shell/tool-windows/structure@20x20.svg` **[check]**
- [x] `actions/code/variable` <- `/studio/icons/nav-editor/properties/argument.svg` **[check]**
- [x] `actions/code/xml-node` <- `/icons/tool-calls/generic.svg`, `/icons/agents-core/tool-calls/generic.svg` **[check]**
- [x] `actions/draw/color-picker` <- `/studio/icons/layout-editor/extras/pipette.svg`, `/studio/icons/layout-inspector/toolbar/color-picker.svg` **[check]**
- [x] `actions/edit/edit` <- `/studio/icons/avd/edit.svg` **[check]** or: emblems/pencil-mark
- [x] `actions/edit/edit` <- `/studio/icons/common/edit.svg` **[check]** or: emblems/pencil-mark
- [x] `actions/edit/filter` <- `/icons/filter/filter.svg` **[check]**
- [x] `actions/edit/filter` <- `/studio/icons/common/filter.svg` **[check]**
- [x] `actions/edit/insert-link` <- `/studio/icons/common/link.svg`, `/studio/icons/assistant/app-links/all-links.svg` **[check]** or: actions/navigation/pan-end
- [x] `actions/edit/reset` <- `/studio/icons/layout-inspector/toolbar/reset-view.svg` **[check]**
- [x] `actions/edit/search` <- `/icons/search.svg`, `/studio/icons/common/search.svg` **[check]** or: emblems/search-mark
- [x] `actions/edit/search` <- `/studio/icons/layout-editor/toolbar/search.svg` **[check]** or: emblems/search-mark
- [x] `actions/favourites/dislike-off` <- `/icons/dislike.svg` **[check]** or: actions/favourites/dislike
- [x] `actions/favourites/dislike-off` <- `/studio/icons/common/dislike.svg` **[check]** or: actions/favourites/dislike
- [x] `actions/favourites/favourites` <- `/studio/icons/profiler/sessions/bookmark.svg` **[check]** or: emblems/book-mark
- [x] `actions/favourites/like-off` <- `/icons/like.svg` **[check]**
- [x] `actions/favourites/like-off` <- `/studio/icons/common/like.svg` **[check]**
- [x] `actions/file/add-file` <- `/studio/icons/layout-editor/palette/include.svg` **[check]** or: actions/folder/import
- [x] `actions/file/export` <- `/studio/icons/common/export.svg` **[check]**
- [x] `actions/finance/percent` <- `/studio/icons/layout-editor/toolbar/percent.svg` **[check]**
- [x] `actions/im/chat` <- `/icons/planning/editor/comment.svg` **[check]**
- [x] `actions/im/chat` <- `/icons/toolwindow_chat.svg`, `/icons/toolwindow_chat@20x20.svg` **[check]**
- [x] `actions/layout/radio-button` <- `/studio/icons/layout-editor/palette/radio-button.svg` **[check]**
- [x] `actions/localization/character-set` <- `/studio/icons/device-configuration/locale.svg`, `/studio/icons/nav-editor/properties/global-action.svg` **[check]**
- [x] `actions/mail/mail-send` <- `/studio/icons/app-quality-insights/send.svg` **[check]**
- [x] `actions/menu/menu-more` <- `/studio/icons/layout-editor/menu/menu.svg` **[check]**
- [x] `actions/menu/menu-more` <- `/studio/icons/layout-editor/palette/menu.svg` **[check]**
- [x] `actions/navigation/collapse` <- `/icons/expand/collapse.svg` **[check]**
- [x] `actions/navigation/collapse` <- `/studio/icons/emulator/tv/chevron-up.svg` **[check]**
- [x] `actions/navigation/collapse` <- `/studio/icons/layout-editor/toolbar/arrow-up.svg` **[check]**
- [x] `actions/navigation/expand` <- `/icons/expand/expand.svg` **[check]**
- [x] `actions/navigation/expand` <- `/studio/icons/emulator/tv/chevron-down.svg` **[check]**
- [x] `actions/navigation/expand` <- `/studio/icons/layout-editor/toolbar/arrow-down.svg` **[check]**
- [x] `actions/navigation/move-back` <- `/studio/icons/emulator/tv/back.svg` **[check]**
- [x] `actions/navigation/move-back` <- `/studio/icons/layout-editor/toolbar/arrow-left.svg` **[check]** or: actions/navigation/pan-start
- [x] `actions/navigation/move-forward` <- `/icons/arrow-right.svg` **[check]** or: actions/navigation/pan-end, emblems/arrow-right-mark
- [x] `actions/navigation/move-forward` <- `/studio/icons/layout-editor/toolbar/arrow-right.svg` **[check]** or: actions/navigation/pan-end, emblems/arrow-right-mark
- [x] `actions/navigation/pan-down` <- `/icons/fold/fold.svg` **[check]**
- [x] `actions/navigation/pan-end` <- `/icons/fold/unfold.svg` **[check]**
- [x] `actions/navigation/pan-end` <- `/studio/icons/emulator/tv/chevron-right.svg` **[check]**
- [x] `actions/navigation/pan-start` <- `/studio/icons/emulator/tv/chevron-left.svg` **[check]**
- [x] `actions/network/upload` <- `/studio/icons/profiler/toolbar/upload.svg` **[check]**
- [x] `actions/object/object-group` <- `/studio/icons/common/group.svg`, `/studio/icons/layout-editor/menu/group.svg` **[check]** or: emblems/group-mark
- [x] `actions/object/object-group` <- `/studio/icons/layout-editor/palette/group.svg`, `/studio/icons/layout-editor/toolbar/group.svg` **[check]** or: emblems/group-mark
- [x] `actions/pim/view-task` <- `/icons/tool-calls/plan.svg`, `/icons/agents-core/tool-calls/plan.svg`, `/studio/icons/shell/tool-windows/assistant.svg`, `/studio/icons/shell/tool-windows/assistant@20x20.svg` **[check]**
- [x] `actions/player/pause` <- `/studio/icons/layout-editor/motion/pause.svg` **[check]**
- [x] `actions/player/play-backward` <- `/studio/icons/layout-editor/motion/play-backward.svg` **[check]**
- [x] `actions/player/start` <- `/studio/icons/layout-editor/motion/play-forward.svg` **[check]**
- [x] `actions/player/stop` <- `/studio/icons/profiler/toolbar/stop-recording.svg` **[check]**

## A12: Same name, to be checked (2 of 2)

- [x] `actions/run/run` <- `/studio/icons/avd/run.svg` **[check]** or: emblems/start-mark
- [x] `actions/save/save` <- `/studio/icons/profiler/sessions/save.svg` **[check]** or: actions/save/save-all, emblems/save-mark
- [x] `actions/security/lock` <- `/studio/icons/layout-editor/toolbar/lock.svg` **[check]** or: emblems/private-modifier
- [x] `actions/security/unlock` <- `/studio/icons/layout-editor/toolbar/unlock.svg` **[check]**
- [x] `actions/symbols/add` <- `/icons/attach.svg` **[check]** or: status/mail/mail-attachment, actions/debug/bug-attach
- [x] `actions/symbols/error` <- `/icons/errorOutline.svg` **[check]**
- [x] `actions/symbols/error` <- `/studio/icons/common/error.svg` **[check]**
- [x] `actions/symbols/eye` <- `/studio/icons/database-inspector/view.svg` **[check]**
- [x] `actions/symbols/information` <- `/studio/icons/common/info.svg` **[check]** or: actions/symbols/help
- [x] `actions/symbols/note` <- `/studio/icons/app-quality-insights/note.svg` **[check]**
- [x] `actions/symbols/question` <- `/icons/tool-calls/question.svg` **[check]**
- [x] `actions/symbols/question` <- `/studio/icons/layout-editor/toolbar/question.svg` **[check]**
- [x] `actions/symbols/remove` <- `/studio/icons/common/remove.svg` **[check]** or: actions/edit/delete, actions/symbols/remove-inline
- [x] `actions/symbols/skipped` <- `/icons/skipped.svg`, `/studio/icons/layout-inspector/toolbar/recomposition-skipped.svg` **[check]**
- [x] `actions/symbols/warning` <- `/icons/warning.svg`, `/studio/icons/common/warning.svg` **[check]**
- [x] `actions/table/table` <- `/studio/icons/database-inspector/table.svg` **[check]** or: emblems/table-mark
- [x] `actions/table/table-column` <- `/studio/icons/database-inspector/column.svg` **[check]**
- [x] `actions/test/unit-tests` <- `/studio/icons/emulator/toolbar/session.svg`, `/studio/icons/layout-editor/palette/chronometer.svg` **[check]**
- [x] `actions/tools/configure` <- `/studio/icons/common/settings.svg` **[check]**
- [x] `actions/tools/configure` <- `/studio/icons/emulator/tv/settings.svg` **[check]**
- [x] `actions/tools/pin` <- `/icons/pin/pin.svg` **[check]**
- [x] `actions/tools/pin` <- `/icons/pin/pinSelected.svg` **[check]**
- [x] `actions/transform/rotate-right` <- `/studio/icons/emulator/xr/rotate.svg` **[check]**
- [x] `actions/user/user` <- `/studio/icons/shell/toolbar/user-profile.svg`, `/studio/icons/shell/toolbar/user-profile@20x20.svg` **[check]**
- [x] `actions/vcs/merge` <- `/studio/icons/layout-editor/palette/merge.svg` **[check]**
- [x] `actions/view/preview` <- `/icons/tool-calls/preview.svg`, `/icons/agents-core/tool-calls/preview.svg`, `/studio/icons/compose/editor/preview-usage.svg` **[check]** or: actions/file/document-preview
- [x] `actions/zoom/zoom-in` <- `/studio/icons/common/zoom-in.svg` **[check]**
- [x] `actions/zoom/zoom-out` <- `/studio/icons/common/zoom-out.svg` **[check]**
- [x] `devices/camera-photo` <- `/icons/tool-calls/screenshot.svg`, `/icons/agents-core/tool-calls/screenshot.svg` **[check]** or: apps/screenshot
- [x] `devices/cpu` <- `/studio/icons/profiler/sessions/cpu.svg` **[check]**
- [x] `devices/cpu` <- `/studio/icons/wizards/modules/native.svg` **[check]**
- [x] `devices/keyboard` <- `/studio/icons/device-configuration/keyboard.svg` **[check]**
- [x] `devices/microphone` <- `/icons/microphone.svg` **[check]**
- [x] `devices/virtual-cellphone` <- `/studio/icons/shell/menu/avd-manager.svg` **[check]**
- [x] `emblems/camera-mark` <- `/studio/icons/layout-inspector/toolbar/snapshot.svg` **[check]**
- [x] `emblems/checkmark` <- `/studio/icons/common/checked.svg` **[check]**
- [x] `emblems/critical` <- `/studio/icons/app-quality-insights/fatal.svg`, `/studio/icons/device-process-monitor/force-stop.svg` **[check]**
- [x] `mime/config-file` <- `/studio/icons/shell/filetree/config-file.svg` **[check]**
- [x] `mime/database-file` <- `/studio/icons/shell/filetree/database-file.svg` **[check]**
- [x] `mime/document-compass` <- `/studio/icons/common/navigate-to-source.svg` **[check]**
- [x] `mime/document-placeholder` <- `/studio/icons/layout-editor/palette/placeholder.svg` **[check]**
- [x] `mime/document-placeholder` <- `/studio/icons/nav-editor/tree/placeholder.svg` **[check]**
- [x] `mime/file-ignored` <- `/icons/tool-calls/gitignore.svg`, `/icons/agents-core/tool-calls/gitignore.svg` **[check]**
- [x] `mime/library-warning` <- `/studio/icons/shell/filetree/library-warning.svg` **[check]**
- [x] `mime/schema` <- `/studio/icons/common/layout.svg` **[check]**
- [x] `mime/schema` <- `/studio/icons/database-inspector/schema.svg` **[check]** or: emblems/hierarchy-mark
- [x] `mime/script-file` <- `/icons/tool-calls/shell.svg`, `/icons/agents-core/tool-calls/shell.svg` **[check]**
- [x] `mime/text-refresh` <- `/icons/generate-commit-message.svg` **[check]**
- [x] `objects/database` <- `/studio/icons/database-inspector/database.svg` **[check]**
- [x] `objects/stopwatch` <- `/studio/icons/shell/menu/profiler.svg` **[check]**
- [x] `preferences/sound` <- `/studio/icons/profiler/events/volume-up.svg` **[check]**
- [x] `status/audio/sound-medium` <- `/studio/icons/profiler/events/volume-down.svg` **[check]**

## D117: Plugin JetBrains AI Assistant (1 of 2)

- [ ] `/icons/agent-model.svg`
- [ ] `/icons/aiAssistantHashTag.svg`
- [ ] `/icons/aiGroups/AIGroupsLogo.svg`
- [ ] `/icons/aiGroups/priority/mid.svg`
- [ ] `/icons/AIInsightItem.svg`
- [ ] `/icons/AIInsightLoader.svg` (14×14); also: `/icons/aiGroups/AIGroupsLoader.svg`
- [ ] `/icons/AIInsightWidgetDisabled.svg` (12×12)
- [ ] `/icons/AIInsightWidgetEnabled.svg` (12×12)
- [ ] `/icons/aiTree.svg`
- [ ] `/icons/attached.svg` (13×13)
- [ ] `/icons/brain.svg`; also: `/icons/chat/model/brain.svg`
- [ ] `/icons/bullet.svg` (20×20)
- [ ] `/icons/expui/byokIcon.svg` (15×15)
- [ ] `/icons/chartGeneration.svg`
- [ ] `/icons/expui/chat/agentMode.svg`
- [ ] `/icons/chat/context/autoContextOff.svg`
- [ ] `/icons/chat/context/autoContextOn.svg`
- [ ] `/icons/chat/context/pickContextOff.svg`; also: `/icons/chat/contextPicker/pickContextOff.svg`
- [ ] `/icons/chat/context/pickContextOn.svg`; also: `/icons/chat/contextPicker/pickContextOn.svg`
- [ ] `/icons/chat/context/scissors.svg`
- [ ] `/icons/chat/mode/beta_purple.svg`
- [ ] `/icons/chat/mode/downloadAgent.svg`
- [ ] `/icons/chat/mode/downloadAgentInProgress.svg`
- [ ] `/icons/chat/model/beta.svg`
- [ ] `/icons/expui/chat/sendFollowUp.svg`
- [ ] `/icons/chatResponse.svg` (20×20)
- [ ] `/icons/convertToComment.svg`
- [ ] `/icons/copyChat.svg`
- [ ] `/icons/copyInsight.svg`
- [ ] `/icons/doneButton.svg`
- [ ] `/icons/doneStatus.svg`
- [ ] `/icons/errorState.svg` (20×20)
- [ ] `/icons/hideInsight.svg`
- [ ] `/icons/hub/airplane.svg`
- [ ] `/icons/hub/airplaneDisabled.svg`
- [ ] `/icons/hub/experimentalFeatures.svg`
- [ ] `/icons/hub/logoNoLogin.svg` (20×20)
- [ ] `/icons/hub/toolbarAirplane.svg` (20×20)

## D118: Plugin JetBrains AI Assistant (2 of 2)

- [ ] `/icons/hub/toolbarDisabled.svg` (20×20)
- [ ] `/icons/insight.svg`
- [ ] `/icons/insightActive.svg`
- [ ] `/icons/insightDisabled.svg`
- [ ] `/icons/intentionBulbInlinePrompt.svg`
- [ ] `/icons/lightEdit.svg`; also: `/icons/chat/mode/codeGeneration.svg`
- [ ] `/icons/pauseState.svg` (20×20)
- [ ] `/icons/pauseStatus.svg`
- [ ] `/icons/perplexity.svg` (20×20)
- [ ] `/icons/projectWizard.svg`
- [ ] `/icons/rate.svg` (20×20)
- [ ] `/icons/RecapIcon.svg`
- [ ] `/icons/RecapSuspendedIcon.svg`
- [ ] `/icons/resetTask.svg`
- [ ] `/icons/RiderNextCodeReview.svg`
- [ ] `/icons/RiderNextLogo.svg`
- [ ] `/icons/RiderNextSend.svg`; also: `/icons/expui/chat/IJNextSend.svg`
- [ ] `/icons/sendToEditor.svg`; also: `/icons/expui/sendToEditor.svg`
- [ ] `/icons/sendToJupyter.svg`
- [ ] `/icons/setCurrentDirectory.svg`
- [ ] `/icons/smallBetaLabel.svg` (10×16)
- [ ] `/icons/spinner/01.svg`; also: `/icons/spinner/23.svg`, `/icons/spinner/24.svg`
- [ ] `/icons/spinner/02.svg`
- [ ] `/icons/spinner/03.svg`
- [ ] `/icons/spinner/04.svg`
- [ ] `/icons/spinner/05.svg`; also: `/icons/spinner/06.svg`, `/icons/spinner/07.svg`
- [ ] `/icons/spinner/08.svg`
- [ ] `/icons/spinner/09.svg`
- [ ] `/icons/spinner/10.svg`
- [ ] `/icons/spinner/11.svg`; also: `/icons/spinner/12.svg`, `/icons/spinner/13.svg`
- [ ] `/icons/spinner/14.svg`; same name: `/icons/spinner/16.svg`, `/icons/spinner/20.svg`
- [ ] `/icons/spinner/15.svg`
- [ ] `/icons/spinner/17.svg`; also: `/icons/spinner/18.svg`, `/icons/spinner/19.svg`
- [ ] `/icons/spinner/21.svg`
- [ ] `/icons/spinner/22.svg`
- [ ] `/icons/stoppedState.svg` (20×20)
- [ ] `/icons/stoppedStatus.svg`
- [ ] `/icons/webSearch/webSearchOn.svg`

## D119: Plugins Python, Plugin DevKit, Rider Android Support, and icons missed before

- [ ] `/icons/add_sdk.svg`; also: `/icons/expui/addSDK.svg`
- [ ] `/icons/expui/apiDumpExperimental.svg`
- [ ] `/icons/expui/apiDumpExposed.svg`
- [ ] `/icons/expui/apiDumpUnreviewed.svg`
- [ ] `/icons/default.svg`; also: `/icons/expui/default.svg`
- [ ] `/icons/devkitDozingOff.svg`; also: `/icons/expui/devkitDozingOff.svg`
- [ ] `/icons/devkitUnavailable.svg`; also: `/icons/expui/devkitUnavailable.svg`
- [ ] `/icons/devkitWakingOn.svg`; also: `/icons/expui/devkitWakingOn.svg`
- [ ] `/icons/gutter/descriptionFile.svg` (12×12)
- [ ] `/icons/expui/pluginV2.svg`
- [ ] `/icons/processBack.svg`
- [ ] `/icons/processBackError.svg`
- [ ] `/icons/processError.svg`
- [ ] `/icons/expui/projectService.svg`
- [ ] `/icons/sdk_closed.svg`; also: `/icons/expui/sdkClosed.svg`
- [ ] `/icons/expui/service.svg`
- [ ] `/icons/TscnFile.svg`; also: `/icons/tscnFile.svg`
- [ ] `/rider/expui/toolwindows/toolWindowCSharpPromo@20x20.svg` (20×20)
- [ ] `/studio/icons/common/video-capture.svg`
- [ ] `/studio/icons/emulator/xr/environment-night.svg`
- [ ] `/studio/icons/emulator/xr/glasses-button-1.svg`
- [ ] `/studio/icons/emulator/xr/glasses-button-2.svg`

## A13: Known twins (1 of 1)

- [ ] `actions/code/brackets` <- `/icons/codeCell.svg`
- [ ] `actions/code/dependency-analyzer` <- `/icons/targetgroup.svg`
- [ ] `actions/code/function` <- `/icons/com/jetbrains/pythonCore/python/function.svg`, `/icons/com/jetbrains/pythonCore/python/expui/function.svg`
- [ ] `actions/code/module` <- `/icons/skills/skills.svg`
- [ ] `actions/code/package` <- `/icons/com/intellij/python/sdk/ui/expui/pythonPackages.svg`
- [ ] `actions/code/variable-star` <- `/icons/com/jetbrains/pythonCore/python/debug/specialVar.svg`, `/icons/com/jetbrains/pythonCore/python/expui/debug/specialVar.svg`
- [ ] `actions/debug/bug` <- `/icons/com/jetbrains/pythonCore/python/attachDebugger.svg`, `/icons/com/jetbrains/pythonCore/python/expui/attachDebugger.svg`
- [ ] `actions/edit/edit` <- `/icons/com/intellij/python/pytools/ui/expui/edit.svg`
- [ ] `actions/favourites/dislike-off` <- `/icons/Dislike.svg`, `/icons/expui/Dislike.svg`
- [ ] `actions/favourites/like-off` <- `/icons/Like.svg`, `/icons/expui/Like.svg`
- [ ] `actions/file/document-analyze` <- `/icons/expui/apiDump.svg`
- [ ] `actions/im/chat` <- `/icons/aiAssistantChat.svg`
- [ ] `actions/im/chat` <- `/icons/toolwindow/toolWindowAskAI.svg`, `/icons/toolwindow/toolWindowAskAI@20x20.svg`
- [ ] `actions/mail/mail-send` <- `/icons/chat/send.svg`, `/icons/expui/chat/send.svg`
- [ ] `actions/navigation/expand` <- `/icons/chevronDown.svg` **[choose]** or: actions/navigation/move-down
- [ ] `actions/network/upload` <- `/icons/externalAgent.svg`
- [ ] `actions/run/run` <- `/icons/com/jetbrains/pythonCore/python/executeCurrentStatement.svg`, `/icons/com/jetbrains/pythonCore/python/expui/executeCurrentStatement.svg`
- [ ] `actions/sort/queue` <- `/icons/commandQueue.svg`
- [ ] `actions/step/debug-step-into-user` <- `/icons/com/jetbrains/pythonCore/python/debug/stepIntoMyCode.svg`, `/icons/com/jetbrains/pythonCore/python/expui/debug/stepIntoMyCode.svg`
- [ ] `actions/symbols/cancel` <- `/icons/adcNotAvailable.svg`
- [ ] `actions/symbols/eye` <- `/icons/show.svg` **[choose]** or: actions/window/view-groups
- [ ] `actions/tools/configure` <- `/icons/com/intellij/python/pytools/ui/expui/settings.svg`
- [ ] `actions/vcs/vcs-pull` <- `/icons/com/intellij/python/pytools/ui/expui/install.svg`
- [ ] `actions/window/view-right-new` <- `/icons/splitVertically.svg`
- [ ] `actions/window/window-minimize` <- `/icons/openInToolWindow.svg`
- [ ] `apps/console` <- `/icons/com/jetbrains/pythonCore/python/ssh.svg`, `/icons/com/jetbrains/pythonCore/python/expui/ssh.svg` **[choose]** or: apps/application, mime/script-file
- [ ] `apps/notepad-run` <- `/icons/jupyterNotebookRunning.svg`
- [ ] `emblems/upgrade` <- `/icons/com/intellij/python/pytools/ui/expui/upgrade.svg`
- [ ] `mime/image-file` <- `/icons/com/jetbrains/pythonCore/python/viewAsImage.svg`, `/icons/com/jetbrains/pythonCore/python/expui/viewAsImage.svg`
- [ ] `mime/outline-file` <- `/icons/com/intellij/python/community/impl/conda/expui/yaml.svg`
- [ ] `network/browser` <- `/icons/webSearch/webSearchOff.svg`
- [ ] `objects/database` <- `/icons/expui/state.svg` **[choose]** or: devices/hard-disk
- [ ] `objects/database-share` <- `/icons/expui/projectState.svg`
- [ ] `objects/script` <- `/icons/remoteMapping.svg`, `/icons/expui/remoteMapping.svg`
- [ ] `places/folder-python` <- `/icons/com/intellij/python/community/impl/pipenv/expui/pythonClosed.svg`
- [ ] `places/folder-python` <- `/icons/com/intellij/python/venv/expui/virtualEnv.svg`, `/icons/com/jetbrains/pythonCore/python/virtualenv.svg`, `/icons/com/jetbrains/pythonCore/python/expui/virtualEnv.svg`
- [ ] `places/folder-violet` <- `/icons/com/jetbrains/pythonCore/python/templateRoot.svg`, `/icons/com/jetbrains/pythonCore/python/expui/templateRoot.svg`
- [ ] `status/mail/mail-attachment` <- `/icons/Attached.svg`, `/icons/expui/Attached.svg`
- [ ] `status/process/process-working-1` <- `/icons/spinner_gray/step_1.svg`
- [ ] `status/process/process-working-2` <- `/icons/spinner_gray/step_2.svg`
- [ ] `status/process/process-working-3` <- `/icons/spinner_gray/step_3.svg`
- [ ] `status/process/process-working-4` <- `/icons/spinner_gray/step_4.svg`
- [ ] `status/process/process-working-5` <- `/icons/spinner_gray/step_5.svg`
- [ ] `status/process/process-working-6` <- `/icons/spinner_gray/step_6.svg`
- [ ] `status/process/process-working-7` <- `/icons/spinner_gray/step_7.svg`
- [ ] `status/process/process-working-8` <- `/icons/spinner_gray/step_8.svg`

## A14: Same name, to be checked (1 of 1)

- [ ] `actions/code/git` <- `/icons/vcs.svg` **[check]**
- [ ] `actions/edit/edit` <- `/icons/edit.svg` **[check]** or: emblems/pencil-mark
- [ ] `actions/favourites/dislike` <- `/icons/DislikeSelected.svg`, `/icons/expui/DislikeSelected.svg` **[check]**
- [ ] `actions/favourites/favourites` <- `/icons/bookmarks.svg` **[check]**
- [ ] `actions/favourites/like-liked` <- `/icons/LikeSelected.svg`, `/icons/expui/LikeSelected.svg` **[check]**
- [ ] `actions/favourites/like-off` <- `/icons/com.python.community.impl.huggingFace/like.svg` **[check]**
- [ ] `actions/file/diff` <- `/icons/gutter/diff.svg` **[check]**
- [ ] `actions/im/chat` <- `/icons/com/intellij/python/pytools/expui/logo.svg` **[check]**
- [ ] `actions/menu/menu-more` <- `/icons/moreVertical.svg` **[check]**
- [ ] `actions/navigation/move-down` <- `/icons/down.svg` **[check]** or: emblems/down-mark
- [ ] `actions/navigation/move-forward` <- `/icons/arrowRight.svg` **[check]** or: actions/navigation/pan-end, emblems/arrow-right-mark
- [ ] `actions/network/download` <- `/icons/com.python.community.impl.huggingFace/download.svg` **[check]**
- [ ] `actions/refresh/refresh` <- `/icons/refresh.svg` **[check]** or: emblems/refresh-mark
- [ ] `actions/symbols/add` <- `/icons/nextFile/add.svg` **[check]** or: emblems/add-mark-top
- [ ] `actions/symbols/note` <- `/icons/aiGroups/priority/low.svg` **[check]**
- [ ] `actions/symbols/warning` <- `/icons/aiGroups/priority/high.svg` **[check]**
- [ ] `actions/window/view-list-text` <- `/icons/editorOnly.svg` **[check]**
- [ ] `devices/smartwatch-1` <- `/studio/icons/emulator/glasses/button-1.svg` **[check]**
- [ ] `mime/config-file` <- `/icons/gutter/properties.svg` **[check]** or: preferences/preferences, actions/tools/configure
- [ ] `mime/image-file` <- `/icons/chat/image.svg` **[check]** or: actions/view/preview
- [ ] `mime/image-file` <- `/icons/dropAnimation/image.svg` **[check]** or: actions/view/preview
- [ ] `mime/js-source-file` <- `/icons/dropAnimation/javaScript.svg` **[check]**
- [ ] `mime/kotlin` <- `/icons/dropAnimation/kotlin.svg` **[check]**
- [ ] `mime/ruby` <- `/icons/chat/model/ruby.svg` **[check]**
- [ ] `objects/gift` <- `/icons/chat/model/gift.svg` **[check]**
- [ ] `objects/plugin` <- `/icons/gutter/plugin.svg` **[check]**

## D120: Window buttons, check boxes and other controls

- [ ] `/com/intellij/ide/ui/laf/icons/darcula/checkmarkDisabled.svg`; same name: `/com/intellij/ide/ui/laf/icons/intellij/checkmarkDisabled.svg`
- [ ] `/com/intellij/ide/ui/laf/icons/darcula/checkmarkSelected.svg`; same name: `/com/intellij/ide/ui/laf/icons/intellij/checkmarkSelected.svg`
- [ ] `/com/intellij/ide/ui/laf/icons/darcula/treeCollapsed.svg` (9×11); also: `/com/intellij/ide/ui/laf/icons/darcula/treeCollapsedSelected.svg`; same name: `/com/intellij/ide/ui/laf/icons/intellij/treeCollapsed.svg`
- [ ] `/com/intellij/ide/ui/laf/icons/darcula/treeExpanded.svg` (11×9); also: `/com/intellij/ide/ui/laf/icons/darcula/treeExpandedSelected.svg`; same name: `/com/intellij/ide/ui/laf/icons/intellij/treeExpanded.svg`
- [ ] `/com/intellij/ide/ui/laf/icons/intellij/treeCollapsedSelected.svg` (9×11)
- [ ] `/com/intellij/ide/ui/laf/icons/intellij/treeExpandedSelected.svg` (11×9)
- [ ] `/icons/ide/menuArrowSelected.svg` (12×12)
- [ ] `/icons/ide/nextStepInverted.svg` (12×12)
- [ ] `/linux/theme/kde/closePressed.svg` (20×20); same name: `/linux/theme/gnome/closePressed.svg`
- [ ] `/linux/theme/kde/maximizePressed.svg` (20×20); same name: `/linux/theme/gnome/maximizePressed.svg`
- [ ] `/linux/theme/kde/minimizePressed.svg` (20×20); same name: `/linux/theme/gnome/minimizePressed.svg`
- [ ] `/linux/theme/kde/restoreHover.svg` (20×20); same name: `/linux/theme/gnome/restoreHover.svg`
- [ ] `/linux/theme/kde/restorePressed.svg` (20×20); same name: `/linux/theme/gnome/restorePressed.svg`
- [ ] `/themes/expUI/icons/dark/checkBoxDisabled.svg` (24×24); same name: `/com/intellij/ide/ui/laf/icons/darcula/checkBoxDisabled.svg`, `/com/intellij/ide/ui/laf/icons/intellij/checkBoxDisabled.svg`
- [ ] `/themes/expUI/icons/dark/checkBoxFocused.svg` (24×24); same name: `/com/intellij/ide/ui/laf/icons/darcula/checkBoxFocused.svg`, `/com/intellij/ide/ui/laf/icons/intellij/checkBoxFocused.svg`
- [ ] `/themes/expUI/icons/dark/checkBoxIndeterminateSelected.svg` (24×24); same name: `/com/intellij/ide/ui/laf/icons/darcula/checkBoxIndeterminateSelected.svg`, `/com/intellij/ide/ui/laf/icons/intellij/checkBoxIndeterminateSelected.svg`
- [ ] `/themes/expUI/icons/dark/checkBoxIndeterminateSelectedDisabled.svg` (24×24); same name: `/com/intellij/ide/ui/laf/icons/darcula/checkBoxIndeterminateSelectedDisabled.svg`, `/com/intellij/ide/ui/laf/icons/intellij/checkBoxIndeterminateSelectedDisabled.svg`
- [ ] `/themes/expUI/icons/dark/checkBoxIndeterminateSelectedFocused.svg` (24×24); same name: `/com/intellij/ide/ui/laf/icons/darcula/checkBoxIndeterminateSelectedFocused.svg`, `/com/intellij/ide/ui/laf/icons/intellij/checkBoxIndeterminateSelectedFocused.svg`
- [ ] `/themes/expUI/icons/dark/checkBoxSelected.svg` (24×24); same name: `/com/intellij/ide/ui/laf/icons/darcula/checkBoxSelected.svg`, `/com/intellij/ide/ui/laf/icons/intellij/checkBoxSelected.svg`
- [ ] `/themes/expUI/icons/dark/checkBoxSelectedDisabled.svg` (24×24); same name: `/com/intellij/ide/ui/laf/icons/darcula/checkBoxSelectedDisabled.svg`, `/com/intellij/ide/ui/laf/icons/intellij/checkBoxSelectedDisabled.svg`
- [ ] `/themes/expUI/icons/dark/checkBoxSelectedFocused.svg` (24×24); same name: `/com/intellij/ide/ui/laf/icons/darcula/checkBoxSelectedFocused.svg`, `/com/intellij/ide/ui/laf/icons/intellij/checkBoxSelectedFocused.svg`
- [ ] `/themes/expUI/icons/dark/radio.svg` (24×24); same name: `/com/intellij/ide/ui/laf/icons/darcula/radio.svg`, `/com/intellij/ide/ui/laf/icons/intellij/radio.svg`
- [ ] `/themes/expUI/icons/dark/radioDisabled.svg` (24×24); same name: `/com/intellij/ide/ui/laf/icons/darcula/radioDisabled.svg`, `/com/intellij/ide/ui/laf/icons/intellij/radioDisabled.svg`
- [ ] `/themes/expUI/icons/dark/radioFocused.svg` (24×24); same name: `/com/intellij/ide/ui/laf/icons/darcula/radioFocused.svg`, `/com/intellij/ide/ui/laf/icons/intellij/radioFocused.svg`
- [ ] `/themes/expUI/icons/dark/radioSelected.svg` (24×24); same name: `/com/intellij/ide/ui/laf/icons/darcula/radioSelected.svg`, `/com/intellij/ide/ui/laf/icons/intellij/radioSelected.svg`
- [ ] `/themes/expUI/icons/dark/radioSelectedDisabled.svg` (24×24); same name: `/com/intellij/ide/ui/laf/icons/darcula/radioSelectedDisabled.svg`, `/com/intellij/ide/ui/laf/icons/intellij/radioSelectedDisabled.svg`
- [ ] `/themes/expUI/icons/dark/radioSelectedFocused.svg` (24×24); same name: `/com/intellij/ide/ui/laf/icons/darcula/radioSelectedFocused.svg`, `/com/intellij/ide/ui/laf/icons/intellij/radioSelectedFocused.svg`
- [ ] `/windows/closeActive.svg`; also: `/expui/windows/closeActive.svg`, `/icons/expUI/light/closeActive.svg`
- [ ] `/windows/closeInactive.svg`; also: `/expui/windows/closeInactive.svg`, `/icons/expUI/light/closeInactive.svg`; same name: `/linux/theme/gnome/closeInactive.svg`
- [ ] `/windows/helpInactive.svg`; also: `/expui/windows/helpInactive.svg`, `/windows/helpButtonInactive.svg`
- [ ] `/windows/maximizeInactive.svg`; also: `/expui/windows/maximizeInactive.svg`, `/icons/expUI/light/maximizeInactive.svg`; same name: `/linux/theme/gnome/maximizeInactive.svg`
- [ ] `/windows/maximizeSmall.svg`; also: `/expui/windows/maximizeSmall.svg`
- [ ] `/windows/minimizeInactive.svg`; also: `/expui/windows/minimizeInactive.svg`, `/icons/expUI/light/minimizeInactive.svg`; same name: `/linux/theme/gnome/minimizeInactive.svg`
- [ ] `/windows/minimizeSmall.svg`; also: `/expui/windows/minimizeSmall.svg`
- [ ] `/windows/restoreInactive.svg`; also: `/expui/windows/restoreInactive.svg`, `/icons/expUI/light/restoreInactive.svg`; same name: `/linux/theme/gnome/restoreInactive.svg`
- [ ] `/windows/restoreSmall.svg`; also: `/expui/windows/restoreSmall.svg`

## D121: Logos of IDEs and JetBrains products (1 of 2)

- [ ] `/artwork/androidstudio-small.svg`; also: `/artwork/preview/androidstudio-small.svg`
- [ ] `/artwork/clion-eap_16.svg`; same name: `/icons/products/clionEAP.svg`
- [ ] `/artwork/clion_16.svg`; same name: `/icons/products/clion.svg`
- [ ] `/artwork/goland-eap_16.svg`; same name: `/icons/products/golandEAP.svg`
- [ ] `/artwork/goland_16.svg`; same name: `/icons/products/goland.svg`
- [ ] `/artwork/webstorm-eap_16.svg`; same name: `/icons/products/webstormEAP.svg`
- [ ] `/artwork/webstorm_16.svg`; same name: `/icons/products/webstorm.svg`
- [ ] `/cursor/Cursor_24.svg` (24×24)
- [ ] `/gateway_16.svg`
- [ ] `/gateway_16_EAP.svg`
- [ ] `/icons/datagrip.svg`
- [ ] `/icons/jetBrains.svg`; also: `/icons/expui/jetBrains.svg`
- [ ] `/icons/jetBrainsGray.svg`
- [ ] `/icons/junie.svg`; also: `/icons/expui/junie.svg`; same name: `/icons/agents/junie.svg`, `/icons/agentSetup/clients/junie.svg`, `/resharper/Common/Junie.svg`, `/resharper/expui/Common/Junie.svg`
- [ ] `/icons/junieCloud.svg`
- [ ] `/icons/junieGray.svg`
- [ ] `/icons/JunieIcon.svg` (13×15)
- [ ] `/icons/products/appcode.svg`
- [ ] `/icons/products/appcodeEAP.svg`
- [ ] `/icons/products/dataspell.svg`
- [ ] `/icons/products/dataspellEAP.svg`
- [ ] `/icons/products/fleet.svg`
- [ ] `/icons/products/phpstorm.svg`
- [ ] `/icons/products/phpstormEAP.svg`
- [ ] `/icons/products/pycharm.svg`
- [ ] `/icons/products/pycharmEAP.svg`
- [ ] `/icons/products/riderEAP.svg`
- [ ] `/icons/products/rubymine.svg`
- [ ] `/icons/products/rubymineEAP.svg`
- [ ] `/icons/products/rustrover.svg`
- [ ] `/icons/products/rustroverEAP.svg`
- [ ] `/idea-eap_16.svg`; same name: `/icons/products/ideaEAP.svg`
- [ ] `/idea_16.svg`; same name: `/icons/products/idea.svg`
- [ ] `/ideIcons/AC_20.svg` (20×20)
- [ ] `/ideIcons/AC_24.svg` (24×24)
- [ ] `/ideIcons/Aqua_20.svg` (20×20)
- [ ] `/ideIcons/Aqua_24.svg` (24×24)
- [ ] `/ideIcons/CL_20.svg` (20×20)

## D122: Logos of IDEs and JetBrains products (2 of 2)

- [ ] `/ideIcons/CL_24.svg` (24×24)
- [ ] `/ideIcons/DG_20.svg` (20×20)
- [ ] `/ideIcons/DG_24.svg` (24×24)
- [ ] `/ideIcons/DS_20.svg` (20×20)
- [ ] `/ideIcons/DS_24.svg` (24×24)
- [ ] `/ideIcons/GO_24.svg` (24×24)
- [ ] `/ideIcons/IC_20.svg` (20×20)
- [ ] `/ideIcons/IC_24.svg` (24×24)
- [ ] `/ideIcons/IU_20.svg` (20×20)
- [ ] `/ideIcons/IU_24.svg` (24×24)
- [ ] `/ideIcons/MPS_20.svg` (20×20)
- [ ] `/ideIcons/MPS_24.svg` (24×24)
- [ ] `/ideIcons/PC_20.svg` (20×20)
- [ ] `/ideIcons/PC_24.svg` (24×24)
- [ ] `/ideIcons/PS_20.svg` (20×20)
- [ ] `/ideIcons/PS_24.svg` (24×24)
- [ ] `/ideIcons/PY_20.svg` (20×20)
- [ ] `/ideIcons/PY_24.svg` (24×24)
- [ ] `/ideIcons/RD_20.svg` (20×20)
- [ ] `/ideIcons/RD_24.svg` (24×24)
- [ ] `/ideIcons/RM_20.svg` (20×20)
- [ ] `/ideIcons/RM_24.svg` (24×24)
- [ ] `/ideIcons/RR_20.svg` (20×20)
- [ ] `/ideIcons/RR_24.svg` (24×24)
- [ ] `/ideIcons/Writerside_20.svg` (20×20)
- [ ] `/ideIcons/Writerside_24.svg` (24×24)
- [ ] `/ideIcons/WS_20.svg` (20×20)
- [ ] `/ideIcons/WS_24.svg` (24×24)
- [ ] `/JetBrainsClient_16.svg`
- [ ] `/JetBrainsClient_16_EAP.svg`
- [ ] `/rider/general/dotUltimate.svg`; also: `/rider/expui/general/dotUltimate.svg`, `/rider/expui/general/dotUltimate@20x20.svg`
- [ ] `/rider/rider_16.svg`; same name: `/icons/products/rider.svg`
- [ ] `/rider/rider_16_EAP.svg`
- [ ] `/visualStudio/VisualStudio_24.svg` (24×24)
- [ ] `/vscode/VSCode_20.svg` (20×20)
- [ ] `/vscode/VSCode_24.svg` (24×24)
- [ ] `/windsurf/Windsurf_20.svg` (20×20)
- [ ] `/windsurf/Windsurf_24.svg` (24×24)

## D123: Logos of tools, languages and services (1 of 8)

- [ ] `/codeWithMe/cwmLogoToolbar.svg`
- [ ] `/CodeWithMeProduct_20.svg` (20×20)
- [ ] `/com/jetbrains/nodejs/icons/v8.svg` (17×16)
- [ ] `/com/jetbrains/nodejs/icons/v8_ToolWin.svg` (13×13)
- [ ] `/expui/fileTypes/bazel.svg`
- [ ] `/expui/fileTypes/graphql.svg`
- [ ] `/fileTypes/jupyter.svg`; also: `/expui/fileTypes/jupyter.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/jupyter.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/jupyter.svg`
- [ ] `/expui/fileTypes/swiftLang.svg`
- [ ] `/expui/fileTypes/terraform.svg`
- [ ] `/firebase/firebase-icon.svg`; same name: `/studio/illustrations/common/firebase-icon.svg`
- [ ] `/expui/Godot.svg`; same name: `/icons/Godot.svg`, `/resharper/Icons/Godot.svg`
- [ ] `/icons/actixRS.svg`
- [ ] `/icons/agents/claude-code.svg`; also: `/icons/agentSetup/clients/claude.svg`
- [ ] `/icons/agentSetup/clients/vscode.svg`
- [ ] `/icons/agentSetup/clients/windsurf.svg`
- [ ] `/icons/air.svg`; also: `/icons/agentSetup/clients/air.svg`, `/icons/air@20x20.svg`; same name: `/icons/migration/air.svg`
- [ ] `/icons/angular2.svg`
- [ ] `/icons/appEngine.svg`; also: `/icons/expui/appEngine.svg`
- [ ] `/icons/asana.svg`
- [ ] `/icons/assembla.svg`
- [ ] `/icons/asyncAPI.svg`
- [ ] `/icons/axum.svg`
- [ ] `/icons/AzureDevOps.svg`
- [ ] `/icons/AzureDevOpsToolWindow.svg`; also: `/icons/AzureDevOpsToolWindow@20x20.svg`
- [ ] `/icons/AzureDevOpsWarning.svg`
- [ ] `/icons/bot-avatar-small.svg`
- [ ] `/icons/bot-toolwindow.svg` (13×13); also: `/intui/icons/bot-toolwindow.svg`, `/intui/icons/bot-toolwindow@20x20.svg`
- [ ] `/icons/bugzilla.svg`
- [ ] `/icons/buildTools/grunt/grunt.svg`
- [ ] `/icons/buildTools/grunt/grunt_toolwindow.svg` (13×13)
- [ ] `/icons/buildTools/gulp16.svg`
- [ ] `/icons/buildTools/gulp_toolwindow.svg` (13×13)
- [ ] `/icons/bun.svg`
- [ ] `/icons/ci/bitbucket.svg`
- [ ] `/icons/ci/circleCI.svg`
- [ ] `/icons/ci/gitHub.svg`; also: `/vcs/vendors/github.svg`; same name: `/modifiers/github.svg`
- [ ] `/icons/ci/jenkins.svg`; also: `/expui/fileTypes/jenkins.svg`
- [ ] `/icons/ci/teamCity.svg`
- [ ] `/icons/claude.svg`; also: `/icons/expui/claude.svg`
- [ ] `/icons/claudeCloud.svg`
- [ ] `/icons/claudeGray.svg`

## D124: Logos of tools, languages and services (2 of 8)

- [ ] `/icons/codex.svg`; also: `/icons/expui/codex.svg`; same name: `/icons/agents/codex.svg`, `/icons/agentSetup/clients/codex.svg`
- [ ] `/icons/codexCloud.svg`
- [ ] `/icons/codexGray.svg`
- [ ] `/icons/expui/colima.svg`
- [ ] `/icons/com.python.community.impl.huggingFace/toolWindowHuggingFace.svg`; also: `/icons/com.python.community.impl.huggingFace/toolWindowHuggingFace@20x20.svg`
- [ ] `/icons/com/intellij/python/community/system/providers/expui/asdf.svg`
- [ ] `/icons/com/intellij/python/community/system/providers/expui/homebrew.svg`
- [ ] `/icons/com/intellij/python/community/system/providers/expui/pyenv.svg`
- [ ] `/icons/com/intellij/python/pyproject/expui/model/preview/poetry.svg`; same name: `/icons/intellij/python/community/impl/poetry/common/expui/poetry.svg`
- [ ] `/icons/com/intellij/python/sdk/ui/expui/tools/pip.svg`
- [ ] `/icons/com/jetbrains/pythonCore/python/anaconda.svg`; also: `/icons/com/jetbrains/pythonCore/python/expui/anaconda.svg`, `/icons/com/intellij/python/sdk/ui/expui/tools/anaconda.svg`, `/icons/com/intellij/python/community/impl/conda/expui/anaconda.svg`, `/images/intellij/python/community/impl/conda/common/expui/anaconda.svg`
- [ ] `/icons/com/jetbrains/pythonCore/python/origami.svg`
- [ ] `/icons/copilot.svg`; also: `/icons/expui/copilot.svg`, `/icons/agentSetup/clients/githubCopilot.svg`
- [ ] `/icons/cucumberJS.svg`
- [ ] `/icons/cuda.svg`; also: `/icons/expui/cuda.svg`, `/icons/fileTypes/cu.svg`, `/icons/expui/fileTypes/cu.svg`
- [ ] `/icons/cygwin.svg`
- [ ] `/icons/cypress.svg`; also: `/icons/cypress@20x20.svg`
- [ ] `/icons/dataframes/numPy.svg`; also: `/icons/com/jetbrains/pythonCore/python/numPy.svg`
- [ ] `/icons/dataframes/pandas.svg`; also: `/icons/com/jetbrains/pythonCore/python/pandas.svg`
- [ ] `/icons/dataframes/polars.svg`; also: `/icons/com/jetbrains/pythonCore/python/polars.svg`
- [ ] `/icons/dataframes/pyTorch.svg`
- [ ] `/icons/dep.svg`
- [ ] `/icons/devkit.svg`; also: `/icons/expui/devkit.svg`, `/unityIcons/devices/pico.svg`, `/expui/unityIcons/devices/pico.svg`
- [ ] `/icons/evo.svg`; also: `/icons/com/intellij/python/sdk/ui/expui/evo.svg`
- [ ] `/icons/figma-colorful@20x20.svg` (20×20)
- [ ] `/icons/figma.svg`; also: `/icons/figma@20x20.svg`
- [ ] `/icons/fileTypes/closure.svg`
- [ ] `/icons/fileTypes/eslint.svg`; also: `/icons/expui/fileTypes/eslint.svg`
- [ ] `/icons/expui/fileTypes/prettier.svg`
- [ ] `/icons/fileTypes/stylelint.svg`; also: `/icons/expui/fileTypes/stylelint.svg`
- [ ] `/icons/flyway.svg`
- [ ] `/icons/fogbugz.svg`
- [ ] `/icons/forgejo.svg`
- [ ] `/icons/gemini-logo.svg`; same name: `/icons/gemini/gemini-logo.svg`, `/studio/icons/studio-bot/gemini-logo.svg`
- [ ] `/icons/gemini.svg`; also: `/icons/expui/gemini.svg`
- [ ] `/icons/gemini_spark.svg` (12×12)
- [ ] `/icons/gemma.svg`; also: `/studio/icons/studio-bot/gemma.svg`
- [ ] `/icons/gitlab.svg`; also: `/icons/ci/gitLab.svg`, `/org/jetbrains/plugins/gitlab/gitLabLogo.svg`
- [ ] `/icons/gitlabLogo.svg` (12×12)
- [ ] `/Icons/GodotDisconnected.svg`; also: `/expui/GodotDisconnected.svg`, `/icons/GodotDisconnected.svg`
- [ ] `/icons/google-assistant.svg`
- [ ] `/icons/expui/google.svg`

## D125: Logos of tools, languages and services (3 of 8)

- [ ] `/icons/gradle.svg`; also: `/icons/gradleFile.svg`, `/icons/expui/gradle.svg`, `/expui/fileTypes/gradle.svg`, `/icons/toolWindowGradle.svg`, `/icons/expui/gradle@20x20.svg`; same name: `/icons/tool-calls/gradle.svg`, `/studio/icons/shell/filetree/gradle-file.svg`
- [ ] `/icons/hibernate.svg`; also: `/icons/javaee/hibernate.svg`, `/icons/javaee/newui/hibernate.svg`
- [ ] `/icons/htmx.svg`
- [ ] `/icons/inlayKtor.svg` (12×12)
- [ ] `/icons/inlaySpring.svg` (12×12)
- [ ] `/icons/javaee/jakartaEE.svg`; also: `/icons/javaee/newui/jakartaEE.svg`
- [ ] `/icons/jest/jest.svg`; also: `/icons/expui/jest/jest.svg`, `/icons/fileTypes/jestSnapshot.svg`
- [ ] `/icons/jetBrainsClient.svg`
- [ ] `/icons/jira.svg`
- [ ] `/icons/karma2.svg`
- [ ] `/icons/ktor.svg`
- [ ] `/icons/ktorGutter.svg` (14×14)
- [ ] `/icons/lauterbach.svg`; also: `/icons/lauterbach@24x24.svg`
- [ ] `/icons/lighthouse.svg`
- [ ] `/icons/Logo/Noesis.svg`; also: `/icons/Logo/expui/Noesis.svg`
- [ ] `/icons/logoPlatformIO.svg`
- [ ] `/icons/logos/Foundation.svg`
- [ ] `/icons/logos/twitter-bootstrap-logo.svg`
- [ ] `/icons/lombok.svg`; also: `/icons/expui/lombok.svg`
- [ ] `/icons/mantis.svg`
- [ ] `/icons/expui/maven.svg`; also: `/images/mavenProject.svg`, `/images/mavenRepoLocal.svg`, `/icons/repositoryLibraryLogo.svg`, `/images/expui/build/mavenProject.svg`; same name: `/studio/icons/shell/filetree/maven.svg`
- [ ] `/icons/megachat.svg`; also: `/icons/megachat@20x20.svg`
- [ ] `/icons/meson.svg`; also: `/icons/expui/meson.svg`
- [ ] `/icons/mesonRC.svg`; also: `/icons/expui/mesonRC.svg`
- [ ] `/icons/micronautLogo.svg`; also: `/icons/newui/micronautLogo.svg`
- [ ] `/icons/microprofile.svg`
- [ ] `/icons/minGW.svg`; also: `/icons/minGW@16x16.svg`, `/icons/minGW@24x24.svg`
- [ ] `/icons/mistral.svg`
- [ ] `/icons/modPlatformIO.svg`
- [ ] `/icons/MSVC.svg`
- [ ] `/icons/newui/micronautInlay.svg` (12×12)
- [ ] `/icons/nextJsGen.svg`
- [ ] `/icons/nodejs/express.svg`
- [ ] `/icons/nodejs/nodejs.svg`; same name: `/resharper/JavaScript/NodeJS.svg`, `/org/jetbrains/kotlin/idea/icons/wizard/nodejs.svg`, `/org/jetbrains/kotlin/idea/icons/expui/wizard/nodejs.svg`
- [ ] `/icons/nodejs/pnpm.svg`
- [ ] `/icons/nodejs/yarn.svg`; also: `/icons/expui/nodejs/yarn.svg`
- [ ] `/icons/nuxt.svg`
- [ ] `/icons/nx-console.svg`
- [ ] `/icons/oas/openapi.svg`; also: `/icons/expui/openApi.svg`, `/webreferences/openapi.svg`, `/expui/webReferences/openApi.svg`
- [ ] `/icons/openai.svg`; also: `/icons/expui/openai.svg`
- [ ] `/icons/opencode.svg`; also: `/icons/opencodeGray.svg`

## D126: Logos of tools, languages and services (4 of 8)

- [ ] `/icons/openRewrite.svg`
- [ ] `/icons/openRouter.svg`
- [ ] `/icons/perforceP4.svg`
- [ ] `/icons/pi.svg`
- [ ] `/icons/pivotal.svg`
- [ ] `/icons/Pixel-icon.svg` (14×14)
- [ ] `/icons/playwright.svg`
- [ ] `/icons/expui/podman.svg`
- [ ] `/icons/projectReactor.svg`
- [ ] `/icons/protractor/protractor.svg`
- [ ] `/icons/qnx.svg`; also: `/icons/qnx@24x24.svg`
- [ ] `/icons/qodana.svg`; same name: `/resharper/Qodana/Qodana.svg`
- [ ] `/icons/qtCMake.svg`; also: `/icons/expui/qtCMake.svg`
- [ ] `/icons/quarkus.svg`
- [ ] `/icons/quarkusInlay.svg` (12×12)
- [ ] `/icons/redmine.svg`
- [ ] `/icons/redoc.svg`
- [ ] `/icons/serviceAspire.svg`; also: `/icons/runConfigAspire.svg`, `/icons/expui/serviceAspire.svg`, `/icons/expui/runConfigAspire.svg`, `/rider/templates/TemplateAspire.svg`, `/rider/expui/templates/TemplateAspire.svg`
- [ ] `/icons/spring.svg`; also: `/icons/expui/spring.svg`, `/icons/spring-promo.svg`, `/icons/newui/spring-promo.svg`; same name: `/modifiers/spring.svg`, `/icons/gutter/spring.svg`, `/icons/expui/gutter/spring@14x14.svg`
- [ ] `/icons/SpringBoot.svg`; also: `/icons/SpringInitializr.svg`, `/icons/expui/springBoot.svg`; same name: `/icons/gutter/springBoot.svg`, `/icons/expui/gutter/springBoot@14x14.svg`
- [ ] `/icons/springToolWindow.svg` (13×13); also: `/icons/expui/springToolWindow.svg`, `/icons/expui/springToolWindow@20x20.svg`
- [ ] `/icons/sprintly.svg`
- [ ] `/icons/STM32CubeMX.svg`; also: `/icons/expui/STM32CubeMX.svg`
- [ ] `/icons/swagger.svg`
- [ ] `/icons/tailwind_16.svg`
- [ ] `/icons/testing/vitest/vitest.svg`
- [ ] `/icons/toolbox_logo_large.svg` (24×24)
- [ ] `/icons/toolboxWelcome.svg` (20×20)
- [ ] `/icons/toolwindowLogo.svg` (20×20)
- [ ] `/icons/toolWindowMeson.svg` (13×13); also: `/icons/expui/toolWindowMeson.svg`, `/icons/expui/toolWindowMeson@20x20.svg`
- [ ] `/icons/toolWindowPlatformIO.svg`; also: `/icons/toolWindowPlatformIO@20x20.svg`
- [ ] `/icons/trac.svg`
- [ ] `/icons/trello.svg`
- [ ] `/icons/tSQLt.svg`
- [ ] `/icons/utPLSQL.svg`
- [ ] `/icons/vagrant.svg`
- [ ] `/icons/vcpkg.svg`
- [ ] `/icons/vite.svg`
- [ ] `/icons/vue.svg`; also: `/expui/fileTypes/vue.svg`
- [ ] `/icons/werf.svg`; also: `/icons/newui/werf.svg`
- [ ] `/icons/west.svg`
- [ ] `/icons/westToolWindow.svg`; also: `/icons/westToolWindow@20x20.svg`

## D127: Logos of tools, languages and services (5 of 8)

- [ ] `/icons/youtrack.svg`
- [ ] `/images/intellij/python/black/common/expui/black.svg`
- [ ] `/images/intellij/python/community/impl/pipenv/common/expui/pipenv.svg`
- [ ] `/images/intellij/python/pyright/common/expui/basedpyright.svg`
- [ ] `/images/intellij/python/pyright/common/expui/pyright.svg`
- [ ] `/images/intellij/python/ruff/common/expui/ruff.svg`
- [ ] `/images/intellij/python/uv/common/expui/uv.svg`; also: `/images/intellij/python/community/impl/uv/common/expui/uv.svg`, `/icons/com/intellij/python/pyproject/expui/model/preview/uv.svg`
- [ ] `/images/mavenIgnored.svg`; also: `/images/toolWindowMaven.svg`, `/images/executeMavenGoal.svg`, `/images/expui/build/mavenGoal.svg`, `/images/expui/toolwindow/maven.svg`, `/images/expui/fileTypes/mavenIgnored.svg`, `/images/expui/toolwindow/maven@20x20.svg`
- [ ] `/modifiers/jetbrains.svg`
- [ ] `/nodes/cvs_global.svg`
- [ ] `/nodes/cvs_roots.svg`
- [ ] `/expui/nodes/folderGithub.svg`
- [ ] `/org/jetbrains/plugins/cucumber/icons/cucumber.svg`; also: `/org/jetbrains/plugins/cucumber/icons/newui/cucumber.svg`
- [ ] `/org/jetbrains/plugins/github/githubWarning.svg`
- [ ] `/org/jetbrains/plugins/gitlab/gitLabToolWindow.svg` (13×13); also: `/org/jetbrains/plugins/gitlab/expui/gitLabToolWindow.svg`, `/org/jetbrains/plugins/gitlab/expui/gitLabToolWindow@20x20.svg`
- [ ] `/org/jetbrains/plugins/gitlab/gitLabWarning.svg`
- [ ] `/providers/activeMQ.svg`
- [ ] `/providers/amazonWebServices.svg`
- [ ] `/providers/apache.svg`
- [ ] `/providers/apacheDerby.svg`
- [ ] `/providers/apacheIgnite.svg`
- [ ] `/providers/apachePhoenix.svg`
- [ ] `/providers/athena.svg`
- [ ] `/providers/aws.svg`
- [ ] `/providers/bigQuery.svg`
- [ ] `/providers/cassandra.svg`
- [ ] `/providers/clickHouse.svg`
- [ ] `/providers/cockroachDB.svg`
- [ ] `/providers/couchbase.svg`
- [ ] `/providers/databricks.svg`
- [ ] `/providers/DB2.svg`
- [ ] `/providers/denodo.svg`
- [ ] `/providers/documentDB.svg`
- [ ] `/providers/duckDB.svg`
- [ ] `/providers/dynamoDB.svg`
- [ ] `/providers/eclipse.svg`; also: `/expui/fileTypes/eclipse.svg`
- [ ] `/providers/elasticsearch.svg`
- [ ] `/providers/exasol.svg`
- [ ] `/providers/firebird.svg`
- [ ] `/providers/gaussDB.svg`
- [ ] `/providers/geminiDb.svg`

## D128: Logos of tools, languages and services (6 of 8)

- [ ] `/providers/googleCloud.svg`; same name: `/studio/icons/common/google-cloud.svg`
- [ ] `/providers/googleCloudSpanner.svg`
- [ ] `/providers/greenplum.svg`
- [ ] `/providers/h2.svg`
- [ ] `/providers/HANA.svg`
- [ ] `/providers/hive.svg`
- [ ] `/providers/hsqldb.svg`
- [ ] `/providers/ibm.svg`
- [ ] `/providers/impala.svg`
- [ ] `/providers/influxDB.svg`
- [ ] `/providers/informix.svg`
- [ ] `/providers/intersystemCache.svg`
- [ ] `/providers/kafka.svg`
- [ ] `/providers/liquibase.svg`
- [ ] `/providers/mariadb.svg`
- [ ] `/providers/microsoft.svg`
- [ ] `/providers/mimerSQL.svg`
- [ ] `/providers/mongoDB.svg`
- [ ] `/providers/mysql.svg`
- [ ] `/providers/netezza.svg`
- [ ] `/providers/openedge.svg`
- [ ] `/providers/oracle.svg`
- [ ] `/providers/postgresql.svg`
- [ ] `/providers/presto.svg`
- [ ] `/providers/rabbitMQ.svg`
- [ ] `/providers/redis.svg`
- [ ] `/providers/redshift.svg`
- [ ] `/providers/singlestore.svg`
- [ ] `/providers/spark.svg`
- [ ] `/providers/sqlite.svg`
- [ ] `/providers/sqlServer.svg`
- [ ] `/providers/sun.svg`
- [ ] `/providers/sybase.svg`
- [ ] `/providers/tair.svg`
- [ ] `/providers/tarantool.svg`
- [ ] `/providers/taurusDB.svg`
- [ ] `/providers/tensorFlow.svg`; also: `/icons/dataframes/tensorFlow.svg`, `/icons/com/jetbrains/pythonCore/python/tensorFlow.svg`
- [ ] `/providers/teradata.svg`
- [ ] `/providers/tibero.svg`
- [ ] `/providers/tidb.svg`
- [ ] `/providers/trino.svg`
- [ ] `/providers/turso.svg`

## D129: Logos of tools, languages and services (7 of 8)

- [ ] `/providers/vertica.svg`
- [ ] `/providers/yugabyte.svg`
- [ ] `/resharper/AIChat/JBLogo16.svg`
- [ ] `/resharper/Browsers/BrowserChrome.svg`
- [ ] `/resharper/Browsers/BrowserChromeCanary.svg`
- [ ] `/resharper/Browsers/BrowserEdge.svg`
- [ ] `/resharper/Browsers/BrowserFirefox.svg`
- [ ] `/resharper/Browsers/BrowserFirefoxNightly.svg`
- [ ] `/resharper/Browsers/BrowserIExplorer.svg`
- [ ] `/resharper/Browsers/BrowserOpera.svg`
- [ ] `/resharper/Browsers/BrowserSafari.svg`
- [ ] `/resharper/Browsers/BrowserSystemDefault.svg`
- [ ] `/resharper/Common/ReSharperLogo.svg`; also: `/resharper/AIChat/ReSharper16x16.svg`, `/resharper/Services/ReSharperServices16x16.svg`
- [ ] `/resharper/Cpp/Unreal.svg`
- [ ] `/resharper/DotCover/OptionsGeneral.svg`; also: `/resharper/Options/DotCoverIntegration.svg`
- [ ] `/resharper/DotCoverProduct/DotCover.svg`
- [ ] `/resharper/DotMemoryPublic/DotMemory.svg`
- [ ] `/resharper/DotProfilerAppKind/MonoApp.svg`
- [ ] `/resharper/DotProfilerAppKind/MonoAppMin.svg`; also: `/resharper/expui/DotProfilerAppKind/MonoAppMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteMonoApp.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteMonoAppMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteSilverlightApp.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteSilverlightMin.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteUnityAppMin.svg`
- [ ] `/resharper/DotProfilerAppKind/SilverlightApp.svg`
- [ ] `/resharper/DotProfilerAppKind/SilverlightMin.svg`
- [ ] `/resharper/DotProfilerAppKind/UnityAppMin.svg`
- [ ] `/resharper/DotProfilerAppKind/UnrealEngine.svg`
- [ ] `/resharper/DotProfilerAppKind/UnrealEngine2.svg`
- [ ] `/resharper/DotProfilerAppKind/UnrealEngineMin.svg`
- [ ] `/resharper/DotTraceCore/DotTrace16.svg`
- [ ] `/resharper/FeaturesInternal/QuickStartToolWindow.svg`; also: `/resharper/FeaturesInternal/TypeBrowserToolWindow.svg`
- [ ] `/resharper/HomeMode/UnrealEngineWhite40.svg`
- [ ] `/resharper/Icons/TemplateGodot.svg`
- [ ] `/resharper/InsightUnity/InsightOdin.svg`; also: `/resharper/expui/InsightUnity/InsightOdin.svg`
- [ ] `/resharper/InsightUnity/InsightUnity.svg`; also: `/resharper/expui/InsightUnity/InsightUnity.svg`
- [ ] `/resharper/JavaScript/Jasmine.svg`; same name: `/resharper/UnitTestingJavaScript/Jasmine.svg`
- [ ] `/resharper/JavaScript/Mocha.svg`; same name: `/com/jetbrains/nodejs/icons/mocha.svg`
- [ ] `/resharper/JavaScript/PhantomJS.svg`
- [ ] `/resharper/JavaScript/Qunit.svg`; same name: `/resharper/UnitTestingJavaScript/Qunit.svg`
- [ ] `/resharper/Logo/Unity.svg`; also: `/expui/resharper/Logo/Unity.svg`, `/resharper/expui/Logo/Unity.svg`, `/resharper/PsiSymbols/UnityHint.svg`, `/resharper/Toolbar/UnityToolbar.svg`, `/resharper/UnityGutter/UnityLogo.svg`, `/resharper/UnityFileType/FileUnity.svg`, `/expui/resharper/Toolbar/UnityToolbar.svg`, `/resharper/expui/PsiSymbols/UnityHint.svg`, `/resharper/expui/UnityGutter/UnityLogo.svg`, `/expui/resharper/UnityFileType/FileUnity.svg`, `/resharper/expui/UnityFileType/FileUnity.svg`, `/expui/resharper/Logo/Unity@20x20.svg`, `/expui/resharper/Toolbar/UnityToolbar@20x20.svg`

## D130: Logos of tools, languages and services (8 of 8)

- [ ] `/resharper/Options/EnvironmentGeneral.svg`
- [ ] `/resharper/ReSharperAiui/AILogo16.svg`
- [ ] `/resharper/Toolbar/UnityToolbarConnected.svg`; also: `/expui/resharper/Toolbar/UnityToolbarConnected.svg`, `/expui/resharper/Toolbar/UnityToolbarConnected@20x20.svg`
- [ ] `/resharper/Toolbar/UnityToolbarDisconnected.svg`; also: `/expui/resharper/Toolbar/UnityToolbarDisconnected.svg`, `/expui/resharper/Toolbar/UnityToolbarDisconnected@20x20.svg`
- [ ] `/resharper/UnityGutter/Odin.svg`; also: `/resharper/expui/UnityGutter/Odin.svg`
- [ ] `/resources/icons/hibConsoleToolWindow.svg` (13×13)
- [ ] `/resources/icons/Thymeleaf.svg`
- [ ] `/resources/jboss.svg`
- [ ] `/resources/testNG.svg`
- [ ] `/rider/actions/OpenInXcode.svg`; also: `/rider/expui/actions/OpenInXcode.svg`
- [ ] `/rider/templates/TemplateAngular.svg`; also: `/rider/expui/templates/TemplateAngular.svg`
- [ ] `/rider/templates/TemplateAppleApp.svg`; also: `/rider/expui/templates/TemplateAppleApp.svg`
- [ ] `/rider/templates/TemplateBlazor.svg`; also: `/rider/expui/templates/TemplateBlazor.svg`
- [ ] `/rider/templates/TemplateGRPC.svg`; also: `/rider/expui/templates/TemplateGRPC.svg`
- [ ] `/rider/templates/TemplateReactJS.svg`; also: `/rider/expui/templates/TemplateReactJS.svg`
- [ ] `/rider/templates/TemplateRedux.svg`; also: `/rider/expui/templates/TemplateRedux.svg`
- [ ] `/rider/toolwindows/toolWindowUnreal.svg` (13×13)
- [ ] `/rider/unreal/newClass.svg`; also: `/rider/unreal/connectionStatus.svg`
- [ ] `/rider/wizard/resharper.svg` (20×20); also: `/transferSettings/resharper.svg`
- [ ] `/runConfigurations/tomcat.svg`
- [ ] `/studio/icons/avd/device-play-store.svg`
- [ ] `/studio/icons/shell/filetree/tflite-file.svg`
- [ ] `/studio/icons/studio-bot/gemini-logo-monochrome.svg`
- [ ] `/studio/illustrations/common/google-logo.svg`
- [ ] `/studio/illustrations/common/play-console-icon.svg`
- [ ] `/studio/illustrations/common/play-store.svg`
- [ ] `/toolbar/Xcode.svg`; same name: `/rider/toolwindows/Xcode.svg`, `/rider/expui/toolwindows/Xcode.svg`, `/rider/expui/toolwindows/Xcode@20x20.svg`
- [ ] `/unityIcons/common/unityToolWindow.svg` (13×13); also: `/expui/unityIcons/common/unityToolWindow.svg`, `/expui/unityIcons/common/unityToolWindow@20x20.svg`
- [ ] `/unityIcons/Explorer/UnityAssets.svg`; also: `/expui/unityIcons/Explorer/UnityAssets.svg`
- [ ] `/xml/browsers/brave.svg`
- [ ] `/xml/browsers/canary.svg`
- [ ] `/xml/browsers/chrome.svg`
- [ ] `/xml/browsers/chromium.svg`
- [ ] `/xml/browsers/edge.svg`
- [ ] `/xml/browsers/explorer.svg`; sister: apps/explorer
- [ ] `/xml/browsers/firefox.svg`
- [ ] `/xml/browsers/firefoxDeveloper.svg`
- [ ] `/xml/browsers/nwjs.svg`
- [ ] `/xml/browsers/opera.svg`
- [ ] `/xml/browsers/safari.svg`
- [ ] `/xml/browsers/vivaldi.svg`
- [ ] `/xml/browsers/yandex.svg`

## D131: ReSharper: moving rings of the analysis icon

- [ ] `/resharper/SolutionAnalysis/AnimationErrors1.svg`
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

## D132: Promotion, surveys, first steps and single icons

- [ ] `/debugger/question_badge.svg` (7×9); also: `/expui/breakpoints/questionBadge.svg`
- [ ] `/diff/hiddenComment@14x14.svg` (14×14)
- [ ] `/icons/esp@16x16.svg`; same name: `/icons/esp@24x24.svg`
- [ ] `/icons/expui/gutter/descriptionFile@14x14.svg` (14×14)
- [ ] `/icons/llvm@16x16.svg`; same name: `/icons/llvm@24x24.svg`
- [ ] `/icons/mew.svg`
- [ ] `/icons/microsoft@16x16.svg`; same name: `/icons/microsoft@24x24.svg`
- [ ] `/icons/expui/mongoDB@14x14.svg` (14×14)
- [ ] `/icons/onboarding/aida/value-prop-chat.svg`
- [ ] `/icons/onboarding/aida/value-prop-commit-message.svg`
- [ ] `/icons/onboarding/aida/value-prop-suggestions.svg`
- [ ] `/icons/onboarding/aida/value-prop-transform.svg`
- [ ] `/icons/expui/promo/aiCloudFeatures.svg`
- [ ] `/icons/expui/promo/aiCloudModels.svg`
- [ ] `/icons/expui/promo/aiCloudPrivacy.svg`
- [ ] `/icons/expui/promo/aiEnterpriseLicensed.svg`
- [ ] `/icons/expui/promo/aiEnterpriseModels.svg`
- [ ] `/icons/expui/promo/aiEnterpriseOrg.svg`
- [ ] `/icons/expui/promo/aiEnterprisePrivacy.svg`
- [ ] `/icons/expui/promo/aiEnterpriseZdr.svg`
- [ ] `/icons/expui/promo/aiLocalCompletion.svg`
- [ ] `/icons/expui/promo/aiLocalDisconnected.svg`
- [ ] `/icons/expui/promo/aiLocalLicensed.svg`
- [ ] `/icons/expui/promo/aiLocalPrivacy.svg`
- [ ] `/icons/segger@16x16.svg`; same name: `/icons/segger@24x24.svg`
- [ ] `/icons/STM32@16x16.svg`; same name: `/icons/STM32@24x24.svg`
- [ ] `/expui/meetNewUi/darkTheme.svg`
- [ ] `/expui/meetNewUi/darkThemeSelected.svg`
- [ ] `/expui/meetNewUi/lightTheme.svg`
- [ ] `/expui/meetNewUi/lightThemeSelected.svg`
- [ ] `/expui/meetNewUi/systemTheme.svg`
- [ ] `/expui/meetNewUi/systemThemeSelected.svg`
- [ ] `/rider/toolwindows/toolWindowCSharpPromo.svg`; also: `/rider/expui/toolwindows/toolWindowCSharpPromo.svg`
- [ ] `/expui/survey/dissatisfied.svg` (20×20)
- [ ] `/expui/survey/neutral.svg` (20×20)
- [ ] `/expui/survey/satisfied.svg` (20×20)
- [ ] `/expui/survey/veryDissatisfied.svg` (20×20)
- [ ] `/expui/survey/verySatisfied.svg` (20×20)
- [ ] `/ultimate/ideaUltimatePromo.svg`

## D133: Icons of GitHub Actions (1 of 5)

- [ ] `/icons/action/airplay.svg` (24×24)
- [ ] `/icons/action/alert-circle.svg` (24×24)
- [ ] `/icons/action/alert-octagon.svg` (24×24)
- [ ] `/icons/action/alert-triangle.svg` (24×24)
- [ ] `/icons/action/align-center.svg` (24×24)
- [ ] `/icons/action/align-justify.svg` (24×24)
- [ ] `/icons/action/align-left.svg` (24×24)
- [ ] `/icons/action/align-right.svg` (24×24)
- [ ] `/icons/action/anchor.svg` (24×24); sister: actions/draw/anchor
- [ ] `/icons/action/aperture.svg` (24×24)
- [ ] `/icons/action/arrow-down-circle.svg` (24×24)
- [ ] `/icons/action/arrow-down-left.svg` (24×24)
- [ ] `/icons/action/arrow-left-circle.svg` (24×24)
- [ ] `/icons/action/arrow-right-circle.svg` (24×24)
- [ ] `/icons/action/arrow-up-circle.svg` (24×24)
- [ ] `/icons/action/arrow-up-left.svg` (24×24)
- [ ] `/icons/action/arrow-up-right.svg` (24×24)
- [ ] `/icons/action/at-sign.svg` (24×24)
- [ ] `/icons/action/award.svg` (24×24)
- [ ] `/icons/action/bar-chart-2.svg` (24×24)
- [ ] `/icons/action/bar-chart.svg` (24×24)
- [ ] `/icons/action/battery-charging.svg` (24×24)
- [ ] `/icons/action/bell-off.svg` (24×24)
- [ ] `/icons/action/bell.svg` (24×24)
- [ ] `/icons/action/bluetooth.svg` (24×24); sister: devices/bluetooth
- [ ] `/icons/action/book-open.svg` (24×24)
- [ ] `/icons/action/box.svg` (24×24); sister: actions/draw/box
- [ ] `/icons/action/briefcase.svg` (24×24)
- [ ] `/icons/action/camera-off.svg` (24×24); sister: status/camera/camera-off
- [ ] `/icons/action/check-circle.svg` (24×24)
- [ ] `/icons/action/check-square.svg` (24×24)
- [ ] `/icons/action/chevrons-down.svg` (24×24)
- [ ] `/icons/action/chevrons-left.svg` (24×24)
- [ ] `/icons/action/chevrons-right.svg` (24×24)
- [ ] `/icons/action/chevrons-up.svg` (24×24)
- [ ] `/icons/action/chrome.svg` (24×24)
- [ ] `/icons/action/circle.svg` (24×24)
- [ ] `/icons/action/clipboard.svg` (24×24)

## D134: Icons of GitHub Actions (2 of 5)

- [ ] `/icons/action/cloud-drizzle.svg` (24×24)
- [ ] `/icons/action/cloud-lightning.svg` (24×24)
- [ ] `/icons/action/cloud-off.svg` (24×24)
- [ ] `/icons/action/cloud-rain.svg` (24×24)
- [ ] `/icons/action/cloud-snow.svg` (24×24)
- [ ] `/icons/action/codepen.svg` (24×24)
- [ ] `/icons/action/codesandbox.svg` (24×24)
- [ ] `/icons/action/coffee.svg` (24×24)
- [ ] `/icons/action/columns.svg` (24×24)
- [ ] `/icons/action/corner-down-left.svg` (24×24)
- [ ] `/icons/action/corner-down-right.svg` (24×24)
- [ ] `/icons/action/corner-left-down.svg` (24×24)
- [ ] `/icons/action/corner-left-up.svg` (24×24)
- [ ] `/icons/action/corner-right-down.svg` (24×24)
- [ ] `/icons/action/corner-right-up.svg` (24×24)
- [ ] `/icons/action/corner-up-left.svg` (24×24)
- [ ] `/icons/action/corner-up-right.svg` (24×24)
- [ ] `/icons/action/credit-card.svg` (24×24)
- [ ] `/icons/action/crosshair.svg` (24×24)
- [ ] `/icons/action/disc.svg` (24×24)
- [ ] `/icons/action/divide-circle.svg` (24×24)
- [ ] `/icons/action/divide-square.svg` (24×24)
- [ ] `/icons/action/divide.svg` (24×24)
- [ ] `/icons/action/dollar-sign.svg` (24×24)
- [ ] `/icons/action/download-cloud.svg` (24×24)
- [ ] `/icons/action/dribbble.svg` (24×24)
- [ ] `/icons/action/droplet.svg` (24×24)
- [ ] `/icons/action/edit-2.svg` (24×24)
- [ ] `/icons/action/edit-3.svg` (24×24)
- [ ] `/icons/action/facebook.svg` (24×24)
- [ ] `/icons/action/fast-forward.svg` (24×24)
- [ ] `/icons/action/feather.svg` (24×24)
- [ ] `/icons/action/figma.svg` (24×24)
- [ ] `/icons/action/file-minus.svg` (24×24)
- [ ] `/icons/action/file-plus.svg` (24×24)
- [ ] `/icons/action/file-text.svg` (24×24)
- [ ] `/icons/action/film.svg` (24×24)
- [ ] `/icons/action/folder-minus.svg` (24×24)
- [ ] `/icons/action/folder-plus.svg` (24×24)

## D135: Icons of GitHub Actions (3 of 5)

- [ ] `/icons/action/framer.svg` (24×24)
- [ ] `/icons/action/frown.svg` (24×24)
- [ ] `/icons/action/git-branch.svg` (24×24)
- [ ] `/icons/action/git-commit.svg` (24×24)
- [ ] `/icons/action/git-merge.svg` (24×24)
- [ ] `/icons/action/git-pull-request.svg` (24×24)
- [ ] `/icons/action/github.svg` (24×24)
- [ ] `/icons/action/gitlab.svg` (24×24)
- [ ] `/icons/action/hard-drive.svg` (24×24)
- [ ] `/icons/action/hash.svg` (24×24)
- [ ] `/icons/action/headphones.svg` (24×24)
- [ ] `/icons/action/heart.svg` (24×24)
- [ ] `/icons/action/help-circle.svg` (24×24)
- [ ] `/icons/action/hexagon.svg` (24×24)
- [ ] `/icons/action/inbox.svg` (24×24)
- [ ] `/icons/action/instagram.svg` (24×24)
- [ ] `/icons/action/layers.svg` (24×24)
- [ ] `/icons/action/life-buoy.svg` (24×24)
- [ ] `/icons/action/link-2.svg` (24×24)
- [ ] `/icons/action/linkedin.svg` (24×24)
- [ ] `/icons/action/loader.svg` (24×24)
- [ ] `/icons/action/map-pin.svg` (24×24)
- [ ] `/icons/action/map.svg` (24×24)
- [ ] `/icons/action/maximize-2.svg` (24×24)
- [ ] `/icons/action/meh.svg` (24×24)
- [ ] `/icons/action/message-circle.svg` (24×24)
- [ ] `/icons/action/message-square.svg` (24×24)
- [ ] `/icons/action/mic-off.svg` (24×24)
- [ ] `/icons/action/mic.svg` (24×24)
- [ ] `/icons/action/minimize-2.svg` (24×24)
- [ ] `/icons/action/minus-circle.svg` (24×24)
- [ ] `/icons/action/minus-square.svg` (24×24)
- [ ] `/icons/action/minus.svg` (24×24)
- [ ] `/icons/action/moon.svg` (24×24)
- [ ] `/icons/action/mouse-pointer.svg` (24×24)
- [ ] `/icons/action/music.svg` (24×24)
- [ ] `/icons/action/navigation-2.svg` (24×24)
- [ ] `/icons/action/navigation.svg` (24×24); sister: actions/file/navigation

## D136: Icons of GitHub Actions (4 of 5)

- [ ] `/icons/action/octagon.svg` (24×24)
- [ ] `/icons/action/paperclip.svg` (24×24)
- [ ] `/icons/action/pause-circle.svg` (24×24)
- [ ] `/icons/action/pen-tool.svg` (24×24)
- [ ] `/icons/action/phone-call.svg` (24×24)
- [ ] `/icons/action/phone-forwarded.svg` (24×24)
- [ ] `/icons/action/phone-incoming.svg` (24×24)
- [ ] `/icons/action/phone-missed.svg` (24×24)
- [ ] `/icons/action/phone-off.svg` (24×24)
- [ ] `/icons/action/phone-outgoing.svg` (24×24)
- [ ] `/icons/action/pie-chart.svg` (24×24); sister: objects/pie-chart
- [ ] `/icons/action/play-circle.svg` (24×24)
- [ ] `/icons/action/plus-circle.svg` (24×24)
- [ ] `/icons/action/plus-square.svg` (24×24)
- [ ] `/icons/action/pocket.svg` (24×24)
- [ ] `/icons/action/printer.svg` (24×24); sister: devices/printer
- [ ] `/icons/action/radio.svg` (24×24)
- [ ] `/icons/action/refresh-ccw.svg` (24×24)
- [ ] `/icons/action/refresh-cw.svg` (24×24)
- [ ] `/icons/action/rewind.svg` (24×24)
- [ ] `/icons/action/rotate-ccw.svg` (24×24)
- [ ] `/icons/action/rotate-cw.svg` (24×24)
- [ ] `/icons/action/rss.svg` (24×24); sister: actions/pim/rss
- [ ] `/icons/action/scissors.svg` (24×24)
- [ ] `/icons/action/share-2.svg` (24×24)
- [ ] `/icons/action/shield-off.svg` (24×24)
- [ ] `/icons/action/shopping-bag.svg` (24×24)
- [ ] `/icons/action/shopping-cart.svg` (24×24)
- [ ] `/icons/action/shuffle.svg` (24×24); sister: actions/refresh/shuffle
- [ ] `/icons/action/sidebar.svg` (24×24)
- [ ] `/icons/action/skip-back.svg` (24×24)
- [ ] `/icons/action/slack.svg` (24×24)
- [ ] `/icons/action/slash.svg` (24×24)
- [ ] `/icons/action/sliders.svg` (24×24)
- [ ] `/icons/action/smartphone.svg` (24×24)
- [ ] `/icons/action/smile.svg` (24×24)
- [ ] `/icons/action/square.svg` (24×24)
- [ ] `/icons/action/stop-circle.svg` (24×24)
- [ ] `/icons/action/sun.svg` (24×24)

## D137: Icons of GitHub Actions (5 of 5)

- [ ] `/icons/action/sunrise.svg` (24×24)
- [ ] `/icons/action/sunset.svg` (24×24)
- [ ] `/icons/action/thermometer.svg` (24×24)
- [ ] `/icons/action/thumbs-down.svg` (24×24)
- [ ] `/icons/action/thumbs-up.svg` (24×24)
- [ ] `/icons/action/toggle-left.svg` (24×24)
- [ ] `/icons/action/toggle-right.svg` (24×24)
- [ ] `/icons/action/tool.svg` (24×24)
- [ ] `/icons/action/trash-2.svg` (24×24)
- [ ] `/icons/action/trash.svg` (24×24)
- [ ] `/icons/action/trello.svg` (24×24)
- [ ] `/icons/action/trending-down.svg` (24×24)
- [ ] `/icons/action/trending-up.svg` (24×24)
- [ ] `/icons/action/triangle.svg` (24×24)
- [ ] `/icons/action/truck.svg` (24×24)
- [ ] `/icons/action/twitch.svg` (24×24)
- [ ] `/icons/action/twitter.svg` (24×24)
- [ ] `/icons/action/umbrella.svg` (24×24)
- [ ] `/icons/action/underline.svg` (24×24); sister: actions/text/underline
- [ ] `/icons/action/upload-cloud.svg` (24×24)
- [ ] `/icons/action/user-check.svg` (24×24)
- [ ] `/icons/action/user-minus.svg` (24×24)
- [ ] `/icons/action/user-plus.svg` (24×24)
- [ ] `/icons/action/user-x.svg` (24×24)
- [ ] `/icons/action/video-off.svg` (24×24); sister: status/media/video-off
- [ ] `/icons/action/voicemail.svg` (24×24)
- [ ] `/icons/action/volume-1.svg` (24×24)
- [ ] `/icons/action/volume-2.svg` (24×24)
- [ ] `/icons/action/volume-x.svg` (24×24)
- [ ] `/icons/action/wifi-off.svg` (24×24)
- [ ] `/icons/action/wifi.svg` (24×24)
- [ ] `/icons/action/wind.svg` (24×24)
- [ ] `/icons/action/x-circle.svg` (24×24)
- [ ] `/icons/action/x-octagon.svg` (24×24)
- [ ] `/icons/action/x-square.svg` (24×24)
- [ ] `/icons/action/x.svg` (24×24)
- [ ] `/icons/action/youtube.svg` (24×24)
- [ ] `/icons/action/zap-off.svg` (24×24)
- [ ] `/icons/action/zap.svg` (24×24)

## D138: Internal tools of the IDE developers

- [ ] `/com/intellij/internal/inspector/icons/buttonGroup.svg`
- [ ] `/com/intellij/internal/inspector/icons/comboBox.svg`
- [ ] `/com/intellij/internal/inspector/icons/compose.svg`
- [ ] `/com/intellij/internal/inspector/icons/editorPane.svg`
- [ ] `/com/intellij/internal/inspector/icons/formattedTextField.svg`
- [ ] `/com/intellij/internal/inspector/icons/label.svg`
- [ ] `/com/intellij/internal/inspector/icons/panel.svg`
- [ ] `/com/intellij/internal/inspector/icons/passwordField.svg`
- [ ] `/com/intellij/internal/inspector/icons/scrollbar.svg`
- [ ] `/com/intellij/internal/inspector/icons/scrollPane.svg`
- [ ] `/com/intellij/internal/inspector/icons/splitPane.svg`
- [ ] `/com/intellij/internal/inspector/icons/tabbedPane.svg`
- [ ] `/com/intellij/internal/inspector/icons/textPane.svg`
- [ ] `/com/intellij/internal/inspector/icons/toolbarSeparator.svg`

## D139: Godot engine node types (1 of 18)

- [ ] `/icons/godot_editor/2D.svg`
- [ ] `/icons/godot_editor/3D.svg`
- [ ] `/icons/godot_editor/AABB.svg` (16×12)
- [ ] `/icons/godot_editor/AcceptDialog.svg`
- [ ] `/icons/godot_editor/ActionCopy.svg`
- [ ] `/icons/godot_editor/ActionCut.svg`
- [ ] `/icons/godot_editor/ActionPaste.svg`
- [ ] `/icons/godot_editor/AddSplit.svg`
- [ ] `/icons/godot_editor/Anchor.svg`; sister: actions/draw/anchor
- [ ] `/icons/godot_editor/AnimatableBody2D.svg`
- [ ] `/icons/godot_editor/AnimatableBody3D.svg`
- [ ] `/icons/godot_editor/AnimatedSprite2D.svg`
- [ ] `/icons/godot_editor/AnimatedSprite3D.svg`
- [ ] `/icons/godot_editor/AnimatedTexture.svg`
- [ ] `/icons/godot_editor/Animation.svg`; also: `/icons/godot_editor/MainMovieWrite.svg`
- [ ] `/icons/godot_editor/AnimationFilter.svg`
- [ ] `/icons/godot_editor/AnimationLibrary.svg`
- [ ] `/icons/godot_editor/AnimationMixer.svg`
- [ ] `/icons/godot_editor/AnimationPlayer.svg`
- [ ] `/icons/godot_editor/AnimationTrackGroup.svg`
- [ ] `/icons/godot_editor/AnimationTree.svg`
- [ ] `/icons/godot_editor/Area2D.svg`
- [ ] `/icons/godot_editor/Area3D.svg`
- [ ] `/icons/godot_editor/ArrayMesh.svg`
- [ ] `/icons/godot_editor/ArrayOccluder3D.svg`
- [ ] `/icons/godot_editor/AspectRatioContainer.svg`
- [ ] `/icons/godot_editor/AssetLib.svg`
- [ ] `/icons/godot_editor/AtlasTexture.svg`
- [ ] `/icons/godot_editor/AudioBusBypass.svg`
- [ ] `/icons/godot_editor/AudioBusLayout.svg`
- [ ] `/icons/godot_editor/AudioBusMute.svg`
- [ ] `/icons/godot_editor/AudioBusSolo.svg`
- [ ] `/icons/godot_editor/AudioListener2D.svg`
- [ ] `/icons/godot_editor/AudioListener3D.svg`
- [ ] `/icons/godot_editor/AudioStream.svg`
- [ ] `/icons/godot_editor/AudioStreamGenerator.svg`
- [ ] `/icons/godot_editor/AudioStreamMicrophone.svg`
- [ ] `/icons/godot_editor/AudioStreamMP3.svg`; also: `/icons/godot_editor/AudioStreamWAV.svg`, `/icons/godot_editor/AudioStreamOggVorbis.svg`
- [ ] `/icons/godot_editor/AudioStreamPlayer.svg`
- [ ] `/icons/godot_editor/AudioStreamPlayer2D.svg`
- [ ] `/icons/godot_editor/AudioStreamPlayer3D.svg`
- [ ] `/icons/godot_editor/AudioStreamPolyphonic.svg`
- [ ] `/icons/godot_editor/AudioStreamRandomizer.svg`
- [ ] `/icons/godot_editor/AudioStreamSample.svg`

## D140: Godot engine node types (2 of 18)

- [ ] `/icons/godot_editor/AutoEnd.svg`
- [ ] `/icons/godot_editor/AutoEndBackwards.svg`
- [ ] `/icons/godot_editor/AutoKey.svg`
- [ ] `/icons/godot_editor/AutoPlay.svg`
- [ ] `/icons/godot_editor/AutoPlayBackwards.svg`
- [ ] `/icons/godot_editor/AutoTriangle.svg`
- [ ] `/icons/godot_editor/BackBufferCopy.svg`
- [ ] `/icons/godot_editor/Bake.svg`
- [ ] `/icons/godot_editor/BaseButton.svg`
- [ ] `/icons/godot_editor/Basis.svg` (16×12)
- [ ] `/icons/godot_editor/BezierHandlesBalanced.svg`
- [ ] `/icons/godot_editor/BezierHandlesFree.svg`
- [ ] `/icons/godot_editor/BezierHandlesLinear.svg`
- [ ] `/icons/godot_editor/BezierHandlesMirror.svg`
- [ ] `/icons/godot_editor/BitMap.svg`
- [ ] `/icons/godot_editor/Blend.svg`
- [ ] `/icons/godot_editor/Bone.svg`
- [ ] `/icons/godot_editor/Bone2D.svg`
- [ ] `/icons/godot_editor/BoneAttachment3D.svg`
- [ ] `/icons/godot_editor/BoneMapperHandle.svg` (12×12)
- [ ] `/icons/godot_editor/BoneMapperHandleCircle.svg` (12×12)
- [ ] `/icons/godot_editor/BoneMapperHandleSelected.svg` (12×12)
- [ ] `/icons/godot_editor/BoneTrack.svg`
- [ ] `/icons/godot_editor/bool.svg`
- [ ] `/icons/godot_editor/BoxContainer.svg`
- [ ] `/icons/godot_editor/BoxMesh.svg`
- [ ] `/icons/godot_editor/BoxOccluder3D.svg`
- [ ] `/icons/godot_editor/BoxShape3D.svg`
- [ ] `/icons/godot_editor/ButtonGroup.svg`
- [ ] `/icons/godot_editor/Callable.svg`
- [ ] `/icons/godot_editor/Camera2D.svg`
- [ ] `/icons/godot_editor/Camera3D.svg`
- [ ] `/icons/godot_editor/CameraAttributes.svg`
- [ ] `/icons/godot_editor/CameraAttributesPhysical.svg`
- [ ] `/icons/godot_editor/CameraAttributesPractical.svg`
- [ ] `/icons/godot_editor/CameraEffects.svg`
- [ ] `/icons/godot_editor/CameraTexture.svg`
- [ ] `/icons/godot_editor/CanvasGroup.svg`
- [ ] `/icons/godot_editor/CanvasItem.svg`
- [ ] `/icons/godot_editor/CanvasItemMaterial.svg`
- [ ] `/icons/godot_editor/CanvasItemShader.svg`
- [ ] `/icons/godot_editor/CanvasItemShaderGraph.svg`
- [ ] `/icons/godot_editor/CanvasLayer.svg`
- [ ] `/icons/godot_editor/CanvasModulate.svg`
- [ ] `/icons/godot_editor/CanvasTexture.svg`

## D141: Godot engine node types (3 of 18)

- [ ] `/icons/godot_editor/CapsuleMesh.svg`
- [ ] `/icons/godot_editor/CapsuleShape2D.svg`
- [ ] `/icons/godot_editor/CapsuleShape3D.svg`
- [ ] `/icons/godot_editor/CenterContainer.svg`
- [ ] `/icons/godot_editor/CenterView.svg`
- [ ] `/icons/godot_editor/CharacterBody2D.svg`
- [ ] `/icons/godot_editor/CharacterBody3D.svg`
- [ ] `/icons/godot_editor/CheckButton.svg`
- [ ] `/icons/godot_editor/CircleShape2D.svg`
- [ ] `/icons/godot_editor/ClassList.svg`
- [ ] `/icons/godot_editor/ClippedCamera3D.svg`
- [ ] `/icons/godot_editor/CodeEdit.svg`
- [ ] `/icons/godot_editor/CodeFoldDownArrow.svg` (12×12)
- [ ] `/icons/godot_editor/CodeFoldedRightArrow.svg` (12×12)
- [ ] `/icons/godot_editor/CodeHighlighter.svg`
- [ ] `/icons/godot_editor/CodeRegionFoldDownArrow.svg` (12×12)
- [ ] `/icons/godot_editor/CodeRegionFoldedRightArrow.svg` (12×12)
- [ ] `/icons/godot_editor/CollisionPolygon2D.svg`
- [ ] `/icons/godot_editor/CollisionPolygon3D.svg`
- [ ] `/icons/godot_editor/CollisionShape2D.svg`
- [ ] `/icons/godot_editor/CollisionShape3D.svg`
- [ ] `/icons/godot_editor/Color.svg` (16×12)
- [ ] `/icons/godot_editor/ColorPick.svg`
- [ ] `/icons/godot_editor/ColorPickerBarArrow.svg` (16×20)
- [ ] `/icons/godot_editor/ColorPickerButton.svg`
- [ ] `/icons/godot_editor/ColorRamp.svg`
- [ ] `/icons/godot_editor/ColorRect.svg`
- [ ] `/icons/godot_editor/ColorTrackVu.svg` (16×24)
- [ ] `/icons/godot_editor/CombineLines.svg`
- [ ] `/icons/godot_editor/CompressedTexture2D.svg`
- [ ] `/icons/godot_editor/CompressedTexture3D.svg`
- [ ] `/icons/godot_editor/ConcavePolygonShape2D.svg`
- [ ] `/icons/godot_editor/ConcavePolygonShape3D.svg`
- [ ] `/icons/godot_editor/ConeTwistJoint3D.svg`
- [ ] `/icons/godot_editor/ConfirmationDialog.svg`
- [ ] `/icons/godot_editor/Container.svg`
- [ ] `/icons/godot_editor/ContainerLayout.svg`
- [ ] `/icons/godot_editor/Control.svg`
- [ ] `/icons/godot_editor/ControlAlignBottomCenter.svg`; also: `/icons/godot_editor/ControlAlignCenterBottom.svg`
- [ ] `/icons/godot_editor/ControlAlignBottomLeft.svg`
- [ ] `/icons/godot_editor/ControlAlignBottomRight.svg`
- [ ] `/icons/godot_editor/ControlAlignBottomWide.svg`
- [ ] `/icons/godot_editor/ControlAlignCenter.svg`
- [ ] `/icons/godot_editor/ControlAlignCenterLeft.svg`; also: `/icons/godot_editor/ControlAlignLeftCenter.svg`

## D142: Godot engine node types (4 of 18)

- [ ] `/icons/godot_editor/ControlAlignCenterRight.svg`; also: `/icons/godot_editor/ControlAlignRightCenter.svg`
- [ ] `/icons/godot_editor/ControlAlignCenterTop.svg`; also: `/icons/godot_editor/ControlAlignTopCenter.svg`
- [ ] `/icons/godot_editor/ControlAlignFullRect.svg`
- [ ] `/icons/godot_editor/ControlAlignLeftWide.svg`
- [ ] `/icons/godot_editor/ControlAlignRightWide.svg`
- [ ] `/icons/godot_editor/ControlAlignTopLeft.svg`
- [ ] `/icons/godot_editor/ControlAlignTopRight.svg`
- [ ] `/icons/godot_editor/ControlAlignTopWide.svg`
- [ ] `/icons/godot_editor/ControlAlignVCenterWide.svg`
- [ ] `/icons/godot_editor/ControlAlignWide.svg`
- [ ] `/icons/godot_editor/ControlHcenterWide.svg`; also: `/icons/godot_editor/ControlAlignHCenterWide.svg`
- [ ] `/icons/godot_editor/ControlLayout.svg`
- [ ] `/icons/godot_editor/ControlVcenterWide.svg`
- [ ] `/icons/godot_editor/ConvexPolygonShape2D.svg`
- [ ] `/icons/godot_editor/ConvexPolygonShape3D.svg`
- [ ] `/icons/godot_editor/CopyNodePath.svg`
- [ ] `/icons/godot_editor/CPUParticles2D.svg`
- [ ] `/icons/godot_editor/CPUParticles3D.svg`
- [ ] `/icons/godot_editor/CreateNewSceneFrom.svg`
- [ ] `/icons/godot_editor/CryptoKey.svg`
- [ ] `/icons/godot_editor/Cubemap.svg`
- [ ] `/icons/godot_editor/CubemapArray.svg`
- [ ] `/icons/godot_editor/Curve.svg`
- [ ] `/icons/godot_editor/Curve2D.svg`
- [ ] `/icons/godot_editor/Curve3D.svg`
- [ ] `/icons/godot_editor/CurveClose.svg`
- [ ] `/icons/godot_editor/CurveConstant.svg` (12×12)
- [ ] `/icons/godot_editor/CurveCreate.svg`
- [ ] `/icons/godot_editor/CurveCurve.svg`
- [ ] `/icons/godot_editor/CurveDelete.svg`
- [ ] `/icons/godot_editor/CurveEdit.svg`
- [ ] `/icons/godot_editor/CurveIn.svg` (12×12)
- [ ] `/icons/godot_editor/CurveInOut.svg` (12×12)
- [ ] `/icons/godot_editor/CurveLinear.svg` (12×12)
- [ ] `/icons/godot_editor/CurveOut.svg` (12×12)
- [ ] `/icons/godot_editor/CurveOutIn.svg` (12×12)
- [ ] `/icons/godot_editor/CurveTexture.svg`
- [ ] `/icons/godot_editor/CurveXYZTexture.svg`
- [ ] `/icons/godot_editor/CylinderMesh.svg`
- [ ] `/icons/godot_editor/CylinderShape3D.svg`
- [ ] `/icons/godot_editor/DampedSpringJoint2D.svg`
- [ ] `/icons/godot_editor/DebugContinue.svg`
- [ ] `/icons/godot_editor/DebugNext.svg`
- [ ] `/icons/godot_editor/DebugSkipBreakpointsOff.svg` (17×17)
- [ ] `/icons/godot_editor/DebugSkipBreakpointsOn.svg` (17×17)

## D143: Godot engine node types (5 of 18)

- [ ] `/icons/godot_editor/DebugStep.svg`
- [ ] `/icons/godot_editor/Decal.svg`
- [ ] `/icons/godot_editor/DeleteSplit.svg`
- [ ] `/icons/godot_editor/DirAccess.svg`
- [ ] `/icons/godot_editor/DirectionalLight2D.svg`
- [ ] `/icons/godot_editor/DirectionalLight3D.svg`
- [ ] `/icons/godot_editor/DistractionFree.svg`
- [ ] `/icons/godot_editor/EditAddRemove.svg`
- [ ] `/icons/godot_editor/EditBezier.svg`
- [ ] `/icons/godot_editor/EditInternal.svg`
- [ ] `/icons/godot_editor/EditKey.svg`
- [ ] `/icons/godot_editor/Editor3DHandle.svg`
- [ ] `/icons/godot_editor/EditorBoneHandle.svg` (8×8)
- [ ] `/icons/godot_editor/EditorControlAnchor.svg`
- [ ] `/icons/godot_editor/EditorCurveHandle.svg`
- [ ] `/icons/godot_editor/EditorHandle.svg` (10×10)
- [ ] `/icons/godot_editor/EditorHandleAdd.svg` (10×10)
- [ ] `/icons/godot_editor/EditorHandleDisabled.svg` (10×10)
- [ ] `/icons/godot_editor/EditorInternalHandle.svg` (10×10)
- [ ] `/icons/godot_editor/EditorPathSharpHandle.svg`
- [ ] `/icons/godot_editor/EditorPathSmoothHandle.svg`
- [ ] `/icons/godot_editor/EditorPivot.svg`
- [ ] `/icons/godot_editor/EditorPlugin.svg`
- [ ] `/icons/godot_editor/EditorPosition.svg`
- [ ] `/icons/godot_editor/EditorPositionPrevious.svg`
- [ ] `/icons/godot_editor/EditorPositionUnselected.svg`
- [ ] `/icons/godot_editor/EditPivot.svg`
- [ ] `/icons/godot_editor/EditResource.svg` (8×8)
- [ ] `/icons/godot_editor/Eraser.svg`
- [ ] `/icons/godot_editor/ExpandBottomDock.svg`
- [ ] `/icons/godot_editor/FileAccess.svg`
- [ ] `/icons/godot_editor/FileBroken.svg`
- [ ] `/icons/godot_editor/FileDead.svg`
- [ ] `/icons/godot_editor/FileDialog.svg`; also: `/icons/godot_editor/EditorFileDialog.svg`
- [ ] `/icons/godot_editor/FileList.svg`; also: `/icons/godot_editor/AnimationTrackList.svg`
- [ ] `/icons/godot_editor/Filesystem.svg`
- [ ] `/icons/godot_editor/FileThumbnail.svg`
- [ ] `/icons/godot_editor/FileTree.svg`
- [ ] `/icons/godot_editor/FixedMaterial.svg`
- [ ] `/icons/godot_editor/FixedSpatialMaterial.svg`
- [ ] `/icons/godot_editor/float.svg`
- [ ] `/icons/godot_editor/FlowContainer.svg`
- [ ] `/icons/godot_editor/FogMaterial.svg`
- [ ] `/icons/godot_editor/FogVolume.svg`
- [ ] `/icons/godot_editor/FontData.svg`

## D144: Godot engine node types (6 of 18)

- [ ] `/icons/godot_editor/FontItem.svg`
- [ ] `/icons/godot_editor/FontVariation.svg`
- [ ] `/icons/godot_editor/Forward-sq.svg` (8×8)
- [ ] `/icons/godot_editor/Generic6DOFJoint3D.svg`
- [ ] `/icons/godot_editor/GeometryInstance3D.svg`
- [ ] `/icons/godot_editor/Godot.svg`
- [ ] `/icons/godot_editor/GodotFile.svg` (13×16)
- [ ] `/icons/godot_editor/GodotMonochrome.svg`
- [ ] `/icons/godot_editor/GPUParticles2D.svg`
- [ ] `/icons/godot_editor/GPUParticles3D.svg`
- [ ] `/icons/godot_editor/GPUParticlesAttractorBox.svg`
- [ ] `/icons/godot_editor/GPUParticlesAttractorBox3D.svg`
- [ ] `/icons/godot_editor/GPUParticlesAttractorSphere.svg`
- [ ] `/icons/godot_editor/GPUParticlesAttractorSphere3D.svg`
- [ ] `/icons/godot_editor/GPUParticlesAttractorVectorField.svg`
- [ ] `/icons/godot_editor/GPUParticlesAttractorVectorField3D.svg`
- [ ] `/icons/godot_editor/GPUParticlesCollisionBox.svg`
- [ ] `/icons/godot_editor/GPUParticlesCollisionBox3D.svg`
- [ ] `/icons/godot_editor/GPUParticlesCollisionHeightField.svg`; also: `/icons/godot_editor/GPUParticlesCollisionHeightField3D.svg`
- [ ] `/icons/godot_editor/GPUParticlesCollisionSDF.svg`
- [ ] `/icons/godot_editor/GPUParticlesCollisionSDF3D.svg`
- [ ] `/icons/godot_editor/GPUParticlesCollisionSphere.svg`
- [ ] `/icons/godot_editor/GPUParticlesCollisionSphere3D.svg`
- [ ] `/icons/godot_editor/Gradient.svg`
- [ ] `/icons/godot_editor/GradientTexture.svg`
- [ ] `/icons/godot_editor/GradientTexture1D.svg`
- [ ] `/icons/godot_editor/GradientTexture2D.svg`
- [ ] `/icons/godot_editor/GraphEdit.svg`
- [ ] `/icons/godot_editor/GraphElement.svg`
- [ ] `/icons/godot_editor/GraphNode.svg`
- [ ] `/icons/godot_editor/GridContainer.svg`
- [ ] `/icons/godot_editor/GridMinimap.svg`
- [ ] `/icons/godot_editor/GridToggle.svg`
- [ ] `/icons/godot_editor/GrooveJoint2D.svg`
- [ ] `/icons/godot_editor/GroupViewport.svg`
- [ ] `/icons/godot_editor/GuiChecked.svg`
- [ ] `/icons/godot_editor/GuiCheckedDisabled.svg`
- [ ] `/icons/godot_editor/GuiClose.svg`
- [ ] `/icons/godot_editor/GuiCloseCustomizable.svg`
- [ ] `/icons/godot_editor/GuiDropdown.svg` (14×14)
- [ ] `/icons/godot_editor/GuiEllipsis.svg` (14×8)
- [ ] `/icons/godot_editor/GuiGraphNodePort.svg` (24×24)
- [ ] `/icons/godot_editor/GuiHTick.svg` (4×16)
- [ ] `/icons/godot_editor/GuiIndeterminate.svg`

## D145: Godot engine node types (7 of 18)

- [ ] `/icons/godot_editor/GuiIndeterminateDisabled.svg`
- [ ] `/icons/godot_editor/GuiMiniCheckerboard.svg`
- [ ] `/icons/godot_editor/GuiOptionArrow.svg` (12×12)
- [ ] `/icons/godot_editor/GuiProgressBar.svg`
- [ ] `/icons/godot_editor/GuiProgressFill.svg`
- [ ] `/icons/godot_editor/GuiRadioChecked.svg`
- [ ] `/icons/godot_editor/GuiRadioCheckedDisabled.svg`
- [ ] `/icons/godot_editor/GuiRadioUnchecked.svg`
- [ ] `/icons/godot_editor/GuiRadioUncheckedDisabled.svg`
- [ ] `/icons/godot_editor/GuiResizer.svg`
- [ ] `/icons/godot_editor/GuiResizerMirrored.svg`
- [ ] `/icons/godot_editor/GuiResizerTopLeft.svg`
- [ ] `/icons/godot_editor/GuiScrollArrowLeft.svg`
- [ ] `/icons/godot_editor/GuiScrollArrowLeftHl.svg`
- [ ] `/icons/godot_editor/GuiScrollArrowRight.svg`
- [ ] `/icons/godot_editor/GuiScrollArrowRightHl.svg`
- [ ] `/icons/godot_editor/GuiScrollBg.svg` (12×12)
- [ ] `/icons/godot_editor/GuiScrollGrabber.svg` (12×12)
- [ ] `/icons/godot_editor/GuiScrollGrabberHl.svg` (12×12)
- [ ] `/icons/godot_editor/GuiScrollGrabberPressed.svg` (12×12)
- [ ] `/icons/godot_editor/GuiSliderGrabber.svg`
- [ ] `/icons/godot_editor/GuiSliderGrabberHl.svg`
- [ ] `/icons/godot_editor/GuiSpace.svg` (8×8)
- [ ] `/icons/godot_editor/GuiSpinboxUpdown.svg`
- [ ] `/icons/godot_editor/GuiSpinboxUpdownDisabled.svg`
- [ ] `/icons/godot_editor/GuiTab.svg` (8×8)
- [ ] `/icons/godot_editor/GuiTabMenu.svg`
- [ ] `/icons/godot_editor/GuiTabMenuHl.svg`
- [ ] `/icons/godot_editor/GuiTabMirrored.svg` (8×8)
- [ ] `/icons/godot_editor/GuiTreeArrowDown.svg` (12×12)
- [ ] `/icons/godot_editor/GuiTreeArrowLeft.svg` (12×12)
- [ ] `/icons/godot_editor/GuiTreeArrowRight.svg` (12×12)
- [ ] `/icons/godot_editor/GuiTreeArrowUp.svg` (12×12)
- [ ] `/icons/godot_editor/GuiTreeUpdown.svg`
- [ ] `/icons/godot_editor/GuiUnchecked.svg`
- [ ] `/icons/godot_editor/GuiUncheckedDisabled.svg`
- [ ] `/icons/godot_editor/GuiVisibilityHidden.svg`
- [ ] `/icons/godot_editor/GuiVisibilityHiddenDark.svg`
- [ ] `/icons/godot_editor/GuiVisibilityVisible.svg`
- [ ] `/icons/godot_editor/GuiVisibilityVisibleDark.svg`
- [ ] `/icons/godot_editor/GuiVisibilityXray.svg`
- [ ] `/icons/godot_editor/GuiVsplitBg.svg` (8×8)
- [ ] `/icons/godot_editor/GuiVTick.svg` (16×4)
- [ ] `/icons/godot_editor/HBoxContainer.svg`
- [ ] `/icons/godot_editor/Headphones.svg`

## D146: Godot engine node types (8 of 18)

- [ ] `/icons/godot_editor/Heart.svg`
- [ ] `/icons/godot_editor/HeightMapShape3D.svg`
- [ ] `/icons/godot_editor/HelpSearch.svg`
- [ ] `/icons/godot_editor/HFlowContainer.svg`
- [ ] `/icons/godot_editor/HingeJoint3D.svg`
- [ ] `/icons/godot_editor/HScrollBar.svg`
- [ ] `/icons/godot_editor/HSeparator.svg`
- [ ] `/icons/godot_editor/Hsize.svg`
- [ ] `/icons/godot_editor/HSlider.svg`
- [ ] `/icons/godot_editor/HSplitContainer.svg`
- [ ] `/icons/godot_editor/HTTPRequest.svg`
- [ ] `/icons/godot_editor/ImageTexture.svg`
- [ ] `/icons/godot_editor/ImageTexture3D.svg`
- [ ] `/icons/godot_editor/ImmediateGeometry3D.svg`
- [ ] `/icons/godot_editor/ImmediateMesh.svg`
- [ ] `/icons/godot_editor/ImportCheck.svg`
- [ ] `/icons/godot_editor/ImporterMeshInstance3D.svg`
- [ ] `/icons/godot_editor/ImportFail.svg`; also: `/icons/godot_editor/MissingNode.svg`, `/icons/godot_editor/MissingResource.svg`
- [ ] `/icons/godot_editor/InformationSign.svg`
- [ ] `/icons/godot_editor/InputEventAction.svg`
- [ ] `/icons/godot_editor/InputEventJoypadButton.svg`
- [ ] `/icons/godot_editor/InputEventJoypadMotion.svg`
- [ ] `/icons/godot_editor/InputEventKey.svg`
- [ ] `/icons/godot_editor/InputEventMagnifyGesture.svg`
- [ ] `/icons/godot_editor/InputEventMIDI.svg`
- [ ] `/icons/godot_editor/InputEventMouseButton.svg`
- [ ] `/icons/godot_editor/InputEventMouseMotion.svg`
- [ ] `/icons/godot_editor/InputEventPanGesture.svg`
- [ ] `/icons/godot_editor/InputEventScreenDrag.svg`
- [ ] `/icons/godot_editor/InputEventScreenTouch.svg`
- [ ] `/icons/godot_editor/InputEventShortcut.svg`
- [ ] `/icons/godot_editor/InsertAfter.svg`
- [ ] `/icons/godot_editor/InsertBefore.svg`
- [ ] `/icons/godot_editor/InstanceOptions.svg`
- [ ] `/icons/godot_editor/int.svg` (16×12)
- [ ] `/icons/godot_editor/InterpCubic.svg` (16×8)
- [ ] `/icons/godot_editor/InterpCubicAngle.svg` (16×8)
- [ ] `/icons/godot_editor/InterpLinear.svg` (16×8)
- [ ] `/icons/godot_editor/InterpLinearAngle.svg` (16×8)
- [ ] `/icons/godot_editor/InterpRaw.svg` (16×8)
- [ ] `/icons/godot_editor/InterpWrapClamp.svg` (16×8)
- [ ] `/icons/godot_editor/InterpWrapLoop.svg` (16×8)
- [ ] `/icons/godot_editor/InverseKinematics.svg`
- [ ] `/icons/godot_editor/IOSDeviceWired.svg`

## D147: Godot engine node types (9 of 18)

- [ ] `/icons/godot_editor/IOSDeviceWireless.svg`
- [ ] `/icons/godot_editor/IOSSimulator.svg`
- [ ] `/icons/godot_editor/ItemList.svg`
- [ ] `/icons/godot_editor/JoyAxis.svg`
- [ ] `/icons/godot_editor/JoyButton.svg`
- [ ] `/icons/godot_editor/Joypad.svg`
- [ ] `/icons/godot_editor/KeyAnimation.svg` (10×10)
- [ ] `/icons/godot_editor/KeyAudio.svg` (10×10)
- [ ] `/icons/godot_editor/KeyBezier.svg` (10×10)
- [ ] `/icons/godot_editor/KeyBezierHandle.svg` (8×8)
- [ ] `/icons/godot_editor/KeyBezierPoint.svg` (8×8)
- [ ] `/icons/godot_editor/KeyBezierSelected.svg` (8×8)
- [ ] `/icons/godot_editor/KeyBlendShape.svg` (10×10)
- [ ] `/icons/godot_editor/KeyboardError.svg`
- [ ] `/icons/godot_editor/KeyboardLabel.svg`
- [ ] `/icons/godot_editor/KeyboardPhysical.svg`
- [ ] `/icons/godot_editor/KeyCall.svg` (10×10)
- [ ] `/icons/godot_editor/KeyEasedSelected.svg` (10×10)
- [ ] `/icons/godot_editor/KeyHover.svg` (8×8)
- [ ] `/icons/godot_editor/KeyInvalid.svg` (8×8)
- [ ] `/icons/godot_editor/KeyNext.svg`
- [ ] `/icons/godot_editor/KeyPosition.svg`
- [ ] `/icons/godot_editor/KeyRotation.svg`
- [ ] `/icons/godot_editor/KeyScale.svg`
- [ ] `/icons/godot_editor/KeySelected.svg` (10×10)
- [ ] `/icons/godot_editor/KeyTrackBlendShape.svg` (10×10)
- [ ] `/icons/godot_editor/KeyTrackPosition.svg` (10×10)
- [ ] `/icons/godot_editor/KeyTrackRotation.svg` (10×10)
- [ ] `/icons/godot_editor/KeyTrackScale.svg` (10×10)
- [ ] `/icons/godot_editor/KeyValue.svg` (10×10)
- [ ] `/icons/godot_editor/KeyValueEased.svg` (10×10)
- [ ] `/icons/godot_editor/KeyXform.svg` (10×10)
- [ ] `/icons/godot_editor/KeyXPosition.svg` (10×10)
- [ ] `/icons/godot_editor/KeyXRotation.svg` (10×10)
- [ ] `/icons/godot_editor/KeyXScale.svg` (10×10)
- [ ] `/icons/godot_editor/Label.svg`
- [ ] `/icons/godot_editor/Label3D.svg`
- [ ] `/icons/godot_editor/LabelSettings.svg`
- [ ] `/icons/godot_editor/LightmapGI.svg`
- [ ] `/icons/godot_editor/LightmapGIData.svg`
- [ ] `/icons/godot_editor/LightmapProbe.svg`
- [ ] `/icons/godot_editor/LightOccluder2D.svg`
- [ ] `/icons/godot_editor/Line2D.svg`
- [ ] `/icons/godot_editor/LineEdit.svg`
- [ ] `/icons/godot_editor/LineShape2D.svg`

## D148: Godot engine node types (10 of 18)

- [ ] `/icons/godot_editor/LinkButton.svg`
- [ ] `/icons/godot_editor/Listener3D.svg`
- [ ] `/icons/godot_editor/ListSelect.svg`
- [ ] `/icons/godot_editor/Load.svg`
- [ ] `/icons/godot_editor/LockViewport.svg`
- [ ] `/icons/godot_editor/LoopInterpolation.svg`
- [ ] `/icons/godot_editor/MainPlay.svg`; also: `/icons/godot_editor/TextEditorPlay.svg`
- [ ] `/icons/godot_editor/MakeFloating.svg`
- [ ] `/icons/godot_editor/MarginContainer.svg`
- [ ] `/icons/godot_editor/Marker2D.svg`
- [ ] `/icons/godot_editor/Marker3D.svg`
- [ ] `/icons/godot_editor/MaterialPreviewCube.svg`
- [ ] `/icons/godot_editor/MaterialPreviewCubeOff.svg`
- [ ] `/icons/godot_editor/MaterialPreviewLight1.svg`
- [ ] `/icons/godot_editor/MaterialPreviewLight1Off.svg`
- [ ] `/icons/godot_editor/MaterialPreviewLight2.svg`
- [ ] `/icons/godot_editor/MaterialPreviewLight2Off.svg`
- [ ] `/icons/godot_editor/MaterialPreviewSphere.svg`
- [ ] `/icons/godot_editor/MaterialPreviewSphereOff.svg`
- [ ] `/icons/godot_editor/MemberAnnotation.svg`
- [ ] `/icons/godot_editor/MemberConstant.svg`
- [ ] `/icons/godot_editor/MemberMethod.svg`
- [ ] `/icons/godot_editor/MemberProperty.svg`
- [ ] `/icons/godot_editor/MemberSignal.svg`
- [ ] `/icons/godot_editor/MemberTheme.svg`
- [ ] `/icons/godot_editor/MenuBar.svg`
- [ ] `/icons/godot_editor/MenuButton.svg`
- [ ] `/icons/godot_editor/Mesh.svg`
- [ ] `/icons/godot_editor/MeshInstance2D.svg`
- [ ] `/icons/godot_editor/MeshInstance3D.svg`
- [ ] `/icons/godot_editor/MeshItem.svg`
- [ ] `/icons/godot_editor/MeshLibrary.svg`
- [ ] `/icons/godot_editor/MeshTexture.svg`
- [ ] `/icons/godot_editor/MethodOverride.svg`
- [ ] `/icons/godot_editor/MethodOverrideAndSlot.svg`
- [ ] `/icons/godot_editor/MiniObject.svg` (16×12)
- [ ] `/icons/godot_editor/MirrorX.svg`
- [ ] `/icons/godot_editor/MirrorY.svg`
- [ ] `/icons/godot_editor/MoveLeft.svg`
- [ ] `/icons/godot_editor/MovePoint.svg`
- [ ] `/icons/godot_editor/MoveRight.svg`
- [ ] `/icons/godot_editor/MultiEdit.svg`
- [ ] `/icons/godot_editor/MultiMesh.svg`
- [ ] `/icons/godot_editor/MultiMeshInstance2D.svg`
- [ ] `/icons/godot_editor/MultiMeshInstance3D.svg`

## D149: Godot engine node types (11 of 18)

- [ ] `/icons/godot_editor/MultiplayerSpawner.svg`
- [ ] `/icons/godot_editor/MultiplayerSynchronizer.svg`
- [ ] `/icons/godot_editor/Navigation2D.svg`
- [ ] `/icons/godot_editor/Navigation3D.svg`
- [ ] `/icons/godot_editor/NavigationAgent2D.svg`
- [ ] `/icons/godot_editor/NavigationAgent3D.svg`
- [ ] `/icons/godot_editor/NavigationLink2D.svg`
- [ ] `/icons/godot_editor/NavigationLink3D.svg`
- [ ] `/icons/godot_editor/NavigationMesh.svg`
- [ ] `/icons/godot_editor/NavigationObstacle2D.svg`
- [ ] `/icons/godot_editor/NavigationObstacle3D.svg`
- [ ] `/icons/godot_editor/NavigationPolygon.svg`
- [ ] `/icons/godot_editor/NavigationRegion2D.svg`
- [ ] `/icons/godot_editor/NavigationRegion3D.svg`
- [ ] `/icons/godot_editor/NewKey.svg`
- [ ] `/icons/godot_editor/NewRoot.svg`
- [ ] `/icons/godot_editor/Nil.svg` (16×12)
- [ ] `/icons/godot_editor/NinePatchRect.svg`
- [ ] `/icons/godot_editor/Node2D.svg`
- [ ] `/icons/godot_editor/Node3D.svg`
- [ ] `/icons/godot_editor/NodeDisabled.svg`
- [ ] `/icons/godot_editor/NodeInfo.svg`
- [ ] `/icons/godot_editor/NodePath.svg` (16×12)
- [ ] `/icons/godot_editor/NodeWarning.svg`
- [ ] `/icons/godot_editor/NodeWarnings2.svg`
- [ ] `/icons/godot_editor/NodeWarnings3.svg`
- [ ] `/icons/godot_editor/NodeWarnings4Plus.svg`
- [ ] `/icons/godot_editor/Notification.svg`
- [ ] `/icons/godot_editor/NotificationDisabled.svg`; sister: actions/notification/notification-disabled
- [ ] `/icons/godot_editor/ObjectDisabled.svg`
- [ ] `/icons/godot_editor/Occluder3D.svg`
- [ ] `/icons/godot_editor/OccluderInstance3D.svg`
- [ ] `/icons/godot_editor/OccluderPolygon2D.svg`
- [ ] `/icons/godot_editor/OmniLight3D.svg`
- [ ] `/icons/godot_editor/OneWayTile.svg`
- [ ] `/icons/godot_editor/Onion.svg`
- [ ] `/icons/godot_editor/OptionButton.svg`
- [ ] `/icons/godot_editor/ORMMaterial3D.svg`
- [ ] `/icons/godot_editor/OverbrightIndicator.svg`
- [ ] `/icons/godot_editor/Override.svg`
- [ ] `/icons/godot_editor/PackedByteArray.svg` (16×12)
- [ ] `/icons/godot_editor/PackedColorArray.svg` (16×12)
- [ ] `/icons/godot_editor/PackedDataContainer.svg`
- [ ] `/icons/godot_editor/PackedFloat32Array.svg` (16×12); also: `/icons/godot_editor/PackedFloat64Array.svg`

## D150: Godot engine node types (12 of 18)

- [ ] `/icons/godot_editor/PackedInt32Array.svg` (16×12); also: `/icons/godot_editor/PackedInt64Array.svg`
- [ ] `/icons/godot_editor/PackedScene.svg`
- [ ] `/icons/godot_editor/PackedStringArray.svg` (16×12)
- [ ] `/icons/godot_editor/PackedVector2Array.svg` (16×12)
- [ ] `/icons/godot_editor/PackedVector3Array.svg` (16×12)
- [ ] `/icons/godot_editor/PageFirst.svg` (12×12)
- [ ] `/icons/godot_editor/PageLast.svg` (12×12)
- [ ] `/icons/godot_editor/PageNext.svg` (12×12)
- [ ] `/icons/godot_editor/PagePrevious.svg` (12×12)
- [ ] `/icons/godot_editor/Paint.svg`
- [ ] `/icons/godot_editor/Panel.svg`
- [ ] `/icons/godot_editor/PanelContainer.svg`
- [ ] `/icons/godot_editor/Panels1.svg`
- [ ] `/icons/godot_editor/Panels2.svg`
- [ ] `/icons/godot_editor/Panels2Alt.svg`
- [ ] `/icons/godot_editor/Panels3.svg`
- [ ] `/icons/godot_editor/Panels3Alt.svg`
- [ ] `/icons/godot_editor/Panels4.svg`
- [ ] `/icons/godot_editor/PanoramaSkyMaterial.svg`
- [ ] `/icons/godot_editor/ParallaxBackground.svg`
- [ ] `/icons/godot_editor/ParallaxLayer.svg`
- [ ] `/icons/godot_editor/ParticleProcessMaterial.svg`
- [ ] `/icons/godot_editor/ParticlesMaterial.svg`
- [ ] `/icons/godot_editor/Path2D.svg`
- [ ] `/icons/godot_editor/Path3D.svg`
- [ ] `/icons/godot_editor/PathFollow2D.svg`
- [ ] `/icons/godot_editor/PathFollow3D.svg`
- [ ] `/icons/godot_editor/PhysicalBone2D.svg`
- [ ] `/icons/godot_editor/PhysicalBone3D.svg`
- [ ] `/icons/godot_editor/PhysicalSkyMaterial.svg`
- [ ] `/icons/godot_editor/PickerCursor.svg`
- [ ] `/icons/godot_editor/PickerShapeCircle.svg`
- [ ] `/icons/godot_editor/PickerShapeRectangle.svg`
- [ ] `/icons/godot_editor/PickerShapeRectangleWheel.svg`
- [ ] `/icons/godot_editor/PingPongLoop.svg`
- [ ] `/icons/godot_editor/PinJoint2D.svg`
- [ ] `/icons/godot_editor/PinJoint3D.svg`
- [ ] `/icons/godot_editor/PlaceholderMaterial.svg`
- [ ] `/icons/godot_editor/PlaceholderMesh.svg`
- [ ] `/icons/godot_editor/PlaceholderTexture2D.svg`
- [ ] `/icons/godot_editor/PlaceholderTexture3D.svg`
- [ ] `/icons/godot_editor/Plane.svg` (16×12)
- [ ] `/icons/godot_editor/PlaneMesh.svg`
- [ ] `/icons/godot_editor/PlayBackwards.svg`
- [ ] `/icons/godot_editor/PlayCustom.svg`

## D151: Godot engine node types (13 of 18)

- [ ] `/icons/godot_editor/PlayRemote.svg`
- [ ] `/icons/godot_editor/PlayScene.svg`
- [ ] `/icons/godot_editor/PlayStart.svg`
- [ ] `/icons/godot_editor/PlayStartBackwards.svg`
- [ ] `/icons/godot_editor/PlayTravel.svg`
- [ ] `/icons/godot_editor/PluginScript.svg`
- [ ] `/icons/godot_editor/PointLight2D.svg`
- [ ] `/icons/godot_editor/PointMesh.svg`
- [ ] `/icons/godot_editor/Polygon2D.svg`
- [ ] `/icons/godot_editor/PolygonOccluder3D.svg`
- [ ] `/icons/godot_editor/PolygonPathFinder.svg`
- [ ] `/icons/godot_editor/Popup.svg`
- [ ] `/icons/godot_editor/PopupMenu.svg`
- [ ] `/icons/godot_editor/PopupPanel.svg`
- [ ] `/icons/godot_editor/PortableCompressedTexture2D.svg`
- [ ] `/icons/godot_editor/Portal.svg`
- [ ] `/icons/godot_editor/Position2D.svg`
- [ ] `/icons/godot_editor/Position3D.svg`
- [ ] `/icons/godot_editor/PreviewSun.svg`
- [ ] `/icons/godot_editor/PrismMesh.svg`
- [ ] `/icons/godot_editor/ProceduralSkyMaterial.svg`
- [ ] `/icons/godot_editor/ProximityGroup3D.svg`
- [ ] `/icons/godot_editor/ProxyTexture.svg`
- [ ] `/icons/godot_editor/Quad.svg`
- [ ] `/icons/godot_editor/QuadMesh.svg`
- [ ] `/icons/godot_editor/QuadOccluder3D.svg`
- [ ] `/icons/godot_editor/Quaternion.svg` (16×12)
- [ ] `/icons/godot_editor/RandomNumberGenerator.svg`
- [ ] `/icons/godot_editor/Range.svg`
- [ ] `/icons/godot_editor/RangeSliderLeft.svg` (12×16)
- [ ] `/icons/godot_editor/RangeSliderRight.svg` (12×16)
- [ ] `/icons/godot_editor/RayCast2D.svg`
- [ ] `/icons/godot_editor/RayCast3D.svg`
- [ ] `/icons/godot_editor/Rayito.svg`
- [ ] `/icons/godot_editor/RayShape2D.svg`
- [ ] `/icons/godot_editor/RayShape3D.svg`
- [ ] `/icons/godot_editor/Rect2.svg` (16×12)
- [ ] `/icons/godot_editor/Rect2i.svg` (16×12)
- [ ] `/icons/godot_editor/RectangleShape2D.svg`
- [ ] `/icons/godot_editor/ReferenceRect.svg`
- [ ] `/icons/godot_editor/ReflectionProbe.svg`
- [ ] `/icons/godot_editor/RegionEdit.svg`
- [ ] `/icons/godot_editor/ReloadSmall.svg` (14×14)
- [ ] `/icons/godot_editor/RemoteTransform2D.svg`

## D152: Godot engine node types (14 of 18)

- [ ] `/icons/godot_editor/RemoteTransform3D.svg`
- [ ] `/icons/godot_editor/RemoveInternal.svg`
- [ ] `/icons/godot_editor/Reparent.svg`
- [ ] `/icons/godot_editor/ReparentToNewNode.svg`
- [ ] `/icons/godot_editor/ResourcePreloader.svg`
- [ ] `/icons/godot_editor/ReverseGradient.svg`
- [ ] `/icons/godot_editor/RibbonTrailMesh.svg`
- [ ] `/icons/godot_editor/RichTextEffect.svg`
- [ ] `/icons/godot_editor/RichTextLabel.svg`
- [ ] `/icons/godot_editor/RID.svg` (16×12)
- [ ] `/icons/godot_editor/RigidBody2D.svg`
- [ ] `/icons/godot_editor/RigidBody3D.svg`
- [ ] `/icons/godot_editor/Room.svg`
- [ ] `/icons/godot_editor/RoomBounds.svg`
- [ ] `/icons/godot_editor/RootMotionView.svg`
- [ ] `/icons/godot_editor/Rotate0.svg`
- [ ] `/icons/godot_editor/Rotate180.svg`
- [ ] `/icons/godot_editor/Rotate270.svg`
- [ ] `/icons/godot_editor/Rotate90.svg`
- [ ] `/icons/godot_editor/Ruler.svg`
- [ ] `/icons/godot_editor/SampleLibrary.svg`
- [ ] `/icons/godot_editor/SceneUniqueName.svg`
- [ ] `/icons/godot_editor/ScriptCreate.svg`
- [ ] `/icons/godot_editor/ScriptCreateDialog.svg`
- [ ] `/icons/godot_editor/ScriptExtend.svg`
- [ ] `/icons/godot_editor/ScriptRemove.svg`
- [ ] `/icons/godot_editor/ScrollContainer.svg`
- [ ] `/icons/godot_editor/SegmentShape2D.svg`
- [ ] `/icons/godot_editor/SeparationRayShape2D.svg`
- [ ] `/icons/godot_editor/SeparationRayShape3D.svg`
- [ ] `/icons/godot_editor/ShaderGlobalsOverride.svg`
- [ ] `/icons/godot_editor/ShaderInclude.svg`
- [ ] `/icons/godot_editor/ShaderMaterial.svg`
- [ ] `/icons/godot_editor/ShapeCast2D.svg`
- [ ] `/icons/godot_editor/ShapeCast3D.svg`
- [ ] `/icons/godot_editor/ShowInFileSystem.svg`
- [ ] `/icons/godot_editor/Signal.svg`
- [ ] `/icons/godot_editor/Signals.svg`
- [ ] `/icons/godot_editor/SignalsAndGroups.svg`
- [ ] `/icons/godot_editor/Skeleton2D.svg`
- [ ] `/icons/godot_editor/Skeleton3D.svg`
- [ ] `/icons/godot_editor/SkeletonIK3D.svg`
- [ ] `/icons/godot_editor/Sky.svg`
- [ ] `/icons/godot_editor/SliderJoint3D.svg`
- [ ] `/icons/godot_editor/SnapDisable.svg`

## D153: Godot engine node types (15 of 18)

- [ ] `/icons/godot_editor/SnapGrid.svg`
- [ ] `/icons/godot_editor/SoftBody3D.svg`
- [ ] `/icons/godot_editor/SphereMesh.svg`
- [ ] `/icons/godot_editor/SphereOccluder3D.svg`
- [ ] `/icons/godot_editor/SphereShape3D.svg`
- [ ] `/icons/godot_editor/SpinBox.svg`
- [ ] `/icons/godot_editor/SplitContainer.svg`
- [ ] `/icons/godot_editor/SpotLight3D.svg`
- [ ] `/icons/godot_editor/SpringArm3D.svg`
- [ ] `/icons/godot_editor/Sprite2D.svg`
- [ ] `/icons/godot_editor/Sprite3D.svg`
- [ ] `/icons/godot_editor/SpriteFrames.svg`
- [ ] `/icons/godot_editor/SpriteSheet.svg`
- [ ] `/icons/godot_editor/StandardMaterial3D.svg`
- [ ] `/icons/godot_editor/StaticBody2D.svg`
- [ ] `/icons/godot_editor/StaticBody3D.svg`
- [ ] `/icons/godot_editor/StatusError.svg`
- [ ] `/icons/godot_editor/StatusWarning.svg`
- [ ] `/icons/godot_editor/StreamTexture.svg`
- [ ] `/icons/godot_editor/StringName.svg` (16×12)
- [ ] `/icons/godot_editor/StyleBoxEmpty.svg`
- [ ] `/icons/godot_editor/StyleBoxFlat.svg`
- [ ] `/icons/godot_editor/StyleBoxGrid.svg`
- [ ] `/icons/godot_editor/StyleBoxGridInvisible.svg`
- [ ] `/icons/godot_editor/StyleBoxGridVisible.svg`
- [ ] `/icons/godot_editor/StyleBoxLine.svg`
- [ ] `/icons/godot_editor/StyleBoxTexture.svg`
- [ ] `/icons/godot_editor/SubViewport.svg`
- [ ] `/icons/godot_editor/SubViewportContainer.svg`
- [ ] `/icons/godot_editor/SyntaxHighlighter.svg`
- [ ] `/icons/godot_editor/SystemFont.svg`
- [ ] `/icons/godot_editor/TabBar.svg`
- [ ] `/icons/godot_editor/TabContainer.svg`
- [ ] `/icons/godot_editor/Tabs.svg`
- [ ] `/icons/godot_editor/TerrainMatchCorners.svg`
- [ ] `/icons/godot_editor/TerrainMatchCornersAndSides.svg`
- [ ] `/icons/godot_editor/TerrainMatchSides.svg`
- [ ] `/icons/godot_editor/TestCube.svg`
- [ ] `/icons/godot_editor/TextEdit.svg`
- [ ] `/icons/godot_editor/TextMesh.svg`
- [ ] `/icons/godot_editor/Texture2D.svg`
- [ ] `/icons/godot_editor/Texture2DArray.svg`
- [ ] `/icons/godot_editor/Texture3D.svg`
- [ ] `/icons/godot_editor/TextureArray.svg`
- [ ] `/icons/godot_editor/TextureButton.svg`

## D154: Godot engine node types (16 of 18)

- [ ] `/icons/godot_editor/TextureProgressBar.svg`
- [ ] `/icons/godot_editor/TextureRect.svg`
- [ ] `/icons/godot_editor/Theme.svg`
- [ ] `/icons/godot_editor/ThemeDeselectAll.svg`
- [ ] `/icons/godot_editor/ThemeRemoveAllItems.svg`
- [ ] `/icons/godot_editor/ThemeRemoveCustomItems.svg`
- [ ] `/icons/godot_editor/ThemeSelectAll.svg`
- [ ] `/icons/godot_editor/ThemeSelectFull.svg`
- [ ] `/icons/godot_editor/TileChecked.svg`
- [ ] `/icons/godot_editor/TileMap.svg`
- [ ] `/icons/godot_editor/TileMapHighlightSelected.svg`
- [ ] `/icons/godot_editor/TileSelection.svg` (5×5)
- [ ] `/icons/godot_editor/TileSet.svg`
- [ ] `/icons/godot_editor/TileUnchecked.svg`
- [ ] `/icons/godot_editor/TimelineIndicator.svg`
- [ ] `/icons/godot_editor/ToolAddNode.svg`
- [ ] `/icons/godot_editor/ToolBoneSelect.svg`
- [ ] `/icons/godot_editor/ToolConnect.svg`
- [ ] `/icons/godot_editor/ToolMove.svg`
- [ ] `/icons/godot_editor/ToolPan.svg`
- [ ] `/icons/godot_editor/ToolRotate.svg`
- [ ] `/icons/godot_editor/ToolScale.svg`
- [ ] `/icons/godot_editor/ToolSelect.svg`
- [ ] `/icons/godot_editor/ToolTriangle.svg`
- [ ] `/icons/godot_editor/TorusMesh.svg`
- [ ] `/icons/godot_editor/TouchScreenButton.svg`
- [ ] `/icons/godot_editor/TrackAddKey.svg` (8×8)
- [ ] `/icons/godot_editor/TrackAddKeyHl.svg` (8×8)
- [ ] `/icons/godot_editor/TrackCapture.svg` (16×8)
- [ ] `/icons/godot_editor/TrackColor.svg` (10×10)
- [ ] `/icons/godot_editor/TrackContinuous.svg` (16×8)
- [ ] `/icons/godot_editor/TrackDiscrete.svg` (16×8)
- [ ] `/icons/godot_editor/TrackTrigger.svg` (16×8)
- [ ] `/icons/godot_editor/Transform2D.svg` (16×12)
- [ ] `/icons/godot_editor/Transform3D.svg` (16×12)
- [ ] `/icons/godot_editor/TransitionEnd.svg`
- [ ] `/icons/godot_editor/TransitionEndAuto.svg`
- [ ] `/icons/godot_editor/TransitionEndAutoBig.svg` (20×20)
- [ ] `/icons/godot_editor/TransitionEndBig.svg` (20×20)
- [ ] `/icons/godot_editor/TransitionImmediate.svg`
- [ ] `/icons/godot_editor/TransitionImmediateAuto.svg`
- [ ] `/icons/godot_editor/TransitionImmediateAutoBig.svg` (20×20)
- [ ] `/icons/godot_editor/TransitionImmediateBig.svg` (20×20)
- [ ] `/icons/godot_editor/TransitionSync.svg`

## D155: Godot engine node types (17 of 18)

- [ ] `/icons/godot_editor/TransitionSyncAuto.svg`
- [ ] `/icons/godot_editor/TransitionSyncAutoBig.svg` (20×20)
- [ ] `/icons/godot_editor/TransitionSyncBig.svg` (20×20)
- [ ] `/icons/godot_editor/Translation.svg`
- [ ] `/icons/godot_editor/Transpose.svg`
- [ ] `/icons/godot_editor/TripleBar.svg`
- [ ] `/icons/godot_editor/TubeTrailMesh.svg`
- [ ] `/icons/godot_editor/Tween.svg`
- [ ] `/icons/godot_editor/uint.svg` (16×12)
- [ ] `/icons/godot_editor/Unbone.svg`
- [ ] `/icons/godot_editor/UndoRedo.svg`
- [ ] `/icons/godot_editor/Ungroup.svg`
- [ ] `/icons/godot_editor/Unlinked.svg`
- [ ] `/icons/godot_editor/UseBlendDisable.svg`
- [ ] `/icons/godot_editor/UseBlendEnable.svg`
- [ ] `/icons/godot_editor/Uv.svg`
- [ ] `/icons/godot_editor/Variant.svg` (16×12)
- [ ] `/icons/godot_editor/VBoxContainer.svg`
- [ ] `/icons/godot_editor/VcsBranches.svg`
- [ ] `/icons/godot_editor/Vector2.svg` (16×12)
- [ ] `/icons/godot_editor/Vector2i.svg` (16×12)
- [ ] `/icons/godot_editor/Vector3.svg` (16×12)
- [ ] `/icons/godot_editor/Vector3i.svg` (16×12)
- [ ] `/icons/godot_editor/Vector4.svg` (16×12)
- [ ] `/icons/godot_editor/Vector4i.svg` (16×12)
- [ ] `/icons/godot_editor/VehicleBody3D.svg`
- [ ] `/icons/godot_editor/VehicleWheel3D.svg`
- [ ] `/icons/godot_editor/VFlowContainer.svg`
- [ ] `/icons/godot_editor/VideoPlayer.svg`
- [ ] `/icons/godot_editor/VideoStream.svg`
- [ ] `/icons/godot_editor/VideoStreamPlayer.svg`
- [ ] `/icons/godot_editor/VideoStreamTheora.svg`
- [ ] `/icons/godot_editor/Viewport.svg`
- [ ] `/icons/godot_editor/ViewportSpeed.svg`
- [ ] `/icons/godot_editor/ViewportTexture.svg`
- [ ] `/icons/godot_editor/ViewportZoom.svg`
- [ ] `/icons/godot_editor/VisibleOnScreenEnabler2D.svg`
- [ ] `/icons/godot_editor/VisibleOnScreenEnabler3D.svg`
- [ ] `/icons/godot_editor/VisibleOnScreenNotifier2D.svg`
- [ ] `/icons/godot_editor/VisibleOnScreenNotifier3D.svg`
- [ ] `/icons/godot_editor/VisualInstance3D.svg`
- [ ] `/icons/godot_editor/VisualShader.svg`
- [ ] `/icons/godot_editor/VisualShaderNodeBooleanUniform.svg`
- [ ] `/icons/godot_editor/VisualShaderNodeColorConstant.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeColorOp.svg` (14×14)

## D156: Godot engine node types (18 of 18)

- [ ] `/icons/godot_editor/VisualShaderNodeColorUniform.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeComment.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeCubemap.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeCubemapUniform.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeCurveTexture.svg` (14×14); also: `/icons/godot_editor/VisualShaderNodeCurveXYZTexture.svg`
- [ ] `/icons/godot_editor/VisualShaderNodeExpression.svg`
- [ ] `/icons/godot_editor/VisualShaderNodeGlobalExpression.svg`
- [ ] `/icons/godot_editor/VisualShaderNodeInput.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeIntFunc.svg` (14×14); also: `/icons/godot_editor/VisualShaderNodeFloatFunc.svg`
- [ ] `/icons/godot_editor/VisualShaderNodeIntOp.svg` (14×14); also: `/icons/godot_editor/VisualShaderNodeFloatOp.svg`
- [ ] `/icons/godot_editor/VisualShaderNodeIntUniform.svg` (14×14); also: `/icons/godot_editor/VisualShaderNodeFloatUniform.svg`
- [ ] `/icons/godot_editor/VisualShaderNodeTextureUniform.svg` (14×14); also: `/icons/godot_editor/VisualShaderGraphTextureUniform.svg`, `/icons/godot_editor/VisualShaderNodeTexture3DUniform.svg`, `/icons/godot_editor/VisualShaderNodeTexture2DArrayUniform.svg`, `/icons/godot_editor/VisualShaderNodeTextureUniformTriplanar.svg`
- [ ] `/icons/godot_editor/VisualShaderNodeTransformCompose.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeTransformDecompose.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeTransformUniform.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeTransformVecMult.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeVec3Uniform.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeVectorCompose.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeVectorDecompose.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeVectorDistance.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeVectorFunc.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderNodeVectorLen.svg` (14×14)
- [ ] `/icons/godot_editor/VisualShaderPort.svg` (10×10)
- [ ] `/icons/godot_editor/VoxelGI.svg`
- [ ] `/icons/godot_editor/VoxelGIData.svg`
- [ ] `/icons/godot_editor/VScrollBar.svg`
- [ ] `/icons/godot_editor/VSeparator.svg`
- [ ] `/icons/godot_editor/VSlider.svg`
- [ ] `/icons/godot_editor/VSplitContainer.svg`
- [ ] `/icons/godot_editor/World2D.svg`
- [ ] `/icons/godot_editor/World3D.svg`
- [ ] `/icons/godot_editor/WorldBoundaryShape2D.svg`
- [ ] `/icons/godot_editor/WorldBoundaryShape3D.svg`
- [ ] `/icons/godot_editor/WorldEnvironment.svg`
- [ ] `/icons/godot_editor/WorldMarginShape3D.svg`
- [ ] `/icons/godot_editor/X509Certificate.svg`
- [ ] `/icons/godot_editor/XRAnchor3D.svg`
- [ ] `/icons/godot_editor/XRCamera3D.svg`
- [ ] `/icons/godot_editor/XRController3D.svg`
- [ ] `/icons/godot_editor/XROrigin3D.svg`
- [ ] `/icons/godot_editor/YSort.svg`
- [ ] `/icons/godot_editor/Zoom.svg`
- [ ] `/icons/godot_editor/ZoomLess.svg`
- [ ] `/icons/godot_editor/ZoomMore.svg`
- [ ] `/icons/godot_editor/ZoomReset.svg`

## A15: Known twins (1 of 2)

- [ ] `actions/code/brackets` <- `/icons/expui/mongoField@14x14.svg`
- [ ] `actions/code/class-add` <- `/icons/expui/gutter/introduction@14x14.svg`
- [ ] `actions/code/class-bean` <- `/icons/expui/gutter/springJavaBean@14x14.svg`
- [ ] `actions/code/code-context-key` <- `/icons/expui/mongoFieldGoldKey@14x14.svg`
- [ ] `actions/code/event` <- `/icons/cdi/newui/event@14x14.svg`
- [ ] `actions/code/function-intercepted` <- `/icons/cdi/newui/interceptors@14x14.svg`
- [ ] `actions/code/function-pause` <- `/org/jetbrains/kotlin/idea/icons/expui/suspendCall@14x14.svg`
- [ ] `actions/code/method-abstract` <- `/icons/expui/gutter/abstractAdvice@14x14.svg`
- [ ] `actions/code/module` <- `/icons/skills@32x32.svg`, `/icons/skills/skills@32x32.svg`
- [ ] `actions/code/module-java` <- `/icons/javaee/newui/javaeeAppModule@14x14.svg`
- [ ] `actions/code/module-web` <- `/icons/web/newui/webModule@14x14.svg`
- [ ] `actions/code/variable` <- `/icons/newui/standardBasic@14x14.svg`, `/icons/newui/attributeBasic@14x14.svg`, `/icons/javaee/newui/persistenceAttribute@14x14.svg`
- [ ] `actions/code/variable-key` <- `/icons/javaee/newui/persistenceIdRelationship@14x14.svg`
- [ ] `actions/code/variable-key` <- `/icons/newui/attributeId@14x14.svg`, `/icons/javaee/newui/persistenceId@14x14.svg`
- [ ] `actions/code/variable-link` <- `/icons/newui/relationship@14x14.svg`, `/icons/javaee/newui/persistenceRelationship@14x14.svg`
- [ ] `actions/database/relation-many-to-many` <- `/icons/newui/relations/manyToMany@14x14.svg`
- [ ] `actions/database/relation-many-to-one` <- `/icons/newui/relations/manyToOne@14x14.svg`
- [ ] `actions/database/relation-one-to-many` <- `/icons/newui/relations/toMany@12x12.svg`, `/icons/newui/relations/oneToMany@14x14.svg`
- [ ] `actions/database/relation-one-to-one` <- `/icons/newui/relations/toOne@12x12.svg`, `/icons/newui/relations/oneToOne@14x14.svg`
- [ ] `actions/edit/filter` <- `/icons/newui/selectorGutter@14x14.svg`
- [ ] `actions/edit/reset` <- `/expui/diff/revert@14x14.svg`
- [ ] `actions/file/document-swap` <- `/icons/expui/assocFile@14x14.svg`
- [ ] `actions/layout/checkbox` <- `/expui/diff/gutterCheckBoxSelected@14x14.svg`
- [ ] `actions/layout/checkbox-empty` <- `/expui/diff/gutterCheckBox@14x14.svg`
- [ ] `actions/layout/checkbox-partial` <- `/expui/diff/gutterCheckBoxIndeterminate@14x14.svg`
- [ ] `actions/navigation/arrows-in-out` <- `/icons/expui/gutterMultiArrows@14x14.svg`
- [ ] `actions/navigation/down-left` <- `/expui/diff/arrowLeftDown@14x14.svg`
- [ ] `actions/navigation/down-left` <- `/icons/new/changesUpdate@12x12.svg`
- [ ] `actions/navigation/down-right` <- `/expui/diff/arrowRightDown@14x14.svg`
- [ ] `actions/navigation/move-back` <- `/expui/diff/arrow@14x14.svg`
- [ ] `actions/navigation/move-forward` <- `/expui/diff/arrowRight@14x14.svg`
- [ ] `actions/navigation/up-right` <- `/icons/new/changesPush@12x12.svg`
- [ ] `actions/network/connected` <- `/icons/expui/acpAgents.svg`
- [ ] `actions/player/speaker` <- `/icons/cdi/newui/publisher@14x14.svg`
- [ ] `actions/player/speaker` <- `/icons/expui/gutter/publisher@14x14.svg`
- [ ] `actions/refresh/refresh-arrows` <- `/icons/newui/helmUpdateGutter@14x14.svg`
- [ ] `actions/run/run-scheduled` <- `/icons/cdi/newui/scheduledEventRun@14x14.svg`
- [ ] `actions/symbols/remove` <- `/expui/diff/remove@14x14.svg`
- [ ] `actions/tag/tag` <- `/icons/newui/labelsGutter@14x14.svg`
- [ ] `apps/notepad` <- `/icons/org.jetbrains.plugins.notebooks.jupyter/jupyterProject@32x32.svg`

## A16: Known twins (2 of 2)

- [ ] `devices/cpu` <- `/icons/cdi/newui/showCacheable@14x14.svg`
- [ ] `devices/cpu` <- `/icons/expui/gutter/showCacheable@14x14.svg`
- [ ] `devices/dram` <- `/icons/embedded@16x16.svg`
- [ ] `emblems/base-class` <- `/icons/newui/mappedSuperclass@14x14.svg`, `/icons/javaee/newui/persistenceMappedSuperclass@14x14.svg`
- [ ] `emblems/key-mark` <- `/expui/codeWithMe/cwmIconModificator@14x14.svg`
- [ ] `emblems/plugin-mark` <- `/icons/javaee/newui/embeddedAttributeOverlay@14x14.svg`
- [ ] `mime/schema` <- `/icons/expui/gutter/springDiagrams@14x14.svg`
- [ ] `mime/xml-bean` <- `/icons/expui/gutter/springConfig@14x14.svg`
- [ ] `objects/clock` <- `/icons/cdi/newui/scheduledEvent@14x14.svg`
- [ ] `objects/coffee-bean` <- `/icons/cdi/newui/bean@14x14.svg`
- [ ] `objects/coffee-bean` <- `/icons/expui/gutter/springBean@14x14.svg`
- [ ] `objects/coffee-bean-check` <- `/resources/icons/expui/gutter/beanValidator@14x14.svg`
- [ ] `objects/coffee-bean-down` <- `/icons/expui/gutter/parentBeanGutter@14x14.svg`
- [ ] `objects/coffee-bean-factory` <- `/icons/cdi/newui/beanFactory@14x14.svg`
- [ ] `objects/coffee-bean-factory` <- `/icons/expui/gutter/factoryMethodBean@14x14.svg`
- [ ] `objects/coffee-bean-function` <- `/icons/cdi/newui/beanMethod@14x14.svg`
- [ ] `objects/coffee-bean-function` <- `/icons/expui/gutter/springBeanMethod@14x14.svg`
- [ ] `objects/coffee-bean-gear` <- `/icons/cdi/newui/beanInfrastructure@14x14.svg`
- [ ] `objects/coffee-bean-gear` <- `/icons/expui/gutter/infrastructureBean@14x14.svg`
- [ ] `objects/coffee-bean-globe` <- `/icons/cdi/newui/cdi@14x14.svg`
- [ ] `objects/coffee-bean-globe` <- `/icons/expui/gutter/requestMapping@14x14.svg`
- [ ] `objects/coffee-bean-globe` <- `/icons/web/newui/requestMapping@14x14.svg`
- [ ] `objects/coffee-bean-headphones` <- `/icons/cdi/newui/listener@14x14.svg`
- [ ] `objects/coffee-bean-headphones` <- `/icons/expui/gutter/listener@14x14.svg`
- [ ] `objects/coffee-bean-left` <- `/icons/cdi/newui/showAutowiredCandidates@14x14.svg`
- [ ] `objects/coffee-bean-left` <- `/icons/expui/gutter/showAutowiredCandidates@14x14.svg`
- [ ] `objects/coffee-bean-right` <- `/icons/cdi/newui/showAutowiredDependencies@14x14.svg`
- [ ] `objects/coffee-bean-right` <- `/icons/expui/gutter/showAutowiredDependencies@14x14.svg`
- [ ] `objects/coffee-bean-search` <- `/icons/cdi/newui/configurationScan@14x14.svg`
- [ ] `objects/coffee-bean-search` <- `/icons/expui/gutter/springScan@14x14.svg`
- [ ] `objects/coffee-bean-transfer` <- `/icons/cdi/newui/deployments@14x14.svg`
- [ ] `objects/coffee-bean-variable` <- `/icons/cdi/newui/beanProperty@14x14.svg`
- [ ] `objects/coffee-bean-variable` <- `/icons/expui/gutter/springProperty@14x14.svg`
- [ ] `objects/database-class` <- `/icons/javaee/newui/jpaFacet@14x14.svg`
- [ ] `objects/database-class` <- `/icons/newui/embeddable@14x14.svg`, `/icons/javaee/newui/persistenceEmbeddable@14x14.svg`
- [ ] `objects/database-class` <- `/icons/relations/embedded@12x12.svg`, `/icons/newui/relations/embedded@14x14.svg`
- [ ] `objects/database-table` <- `/icons/javaee/newui/persistenceEntity@14x14.svg`
- [ ] `objects/wand` <- `/expui/diff/magicResolve@14x14.svg`
- [ ] `objects/wand` <- `/icons/previous/aiAssistant@28x28.svg`
- [ ] `places/mail-folder-inbox` <- `/icons/newui/gutter/messageQueueReceiver@14x14.svg`

## A17: Same name, to be checked (1 of 5)

- [ ] `actions/alignment/align-horizontal-left` <- `/icons/godot_editor/String.svg` **[check]** or: actions/text/format-text-blockquote
- [ ] `actions/alignment/distribute-horizontal` <- `/icons/ci/space.svg` **[check]**
- [ ] `actions/clock/history` <- `/icons/godot_editor/History.svg` **[check]**
- [ ] `actions/code/array` <- `/com/intellij/internal/inspector/icons/list.svg` **[check]** or: emblems/list-mark
- [ ] `actions/code/array` <- `/icons/action/list.svg` **[check]** or: emblems/list-mark
- [ ] `actions/code/array` <- `/icons/godot_editor/Array.svg` **[check]**
- [ ] `actions/code/brackets` <- `/icons/godot_editor/Node.svg` **[check]**
- [ ] `actions/code/brackets` <- `/icons/godot_editor/Object.svg` **[check]**
- [ ] `actions/code/code-typedef` <- `/icons/action/type.svg` **[check]** or: actions/code/class
- [ ] `actions/code/enum` <- `/icons/godot_editor/Enum.svg` **[check]**
- [ ] `actions/code/package` <- `/icons/action/package.svg` **[check]** or: emblems/package-mark
- [ ] `actions/code/text-box` <- `/com/intellij/internal/inspector/icons/textField.svg` **[check]**
- [ ] `actions/code/watch` <- `/icons/action/watch.svg` **[check]** or: emblems/watch-mark
- [ ] `actions/comment/comment-add` <- `/diff/addComment@14x14.svg` **[check]**
- [ ] `actions/debug/breakpoint` <- `/icons/godot_editor/Breakpoint.svg` **[check]**
- [ ] `actions/debug/bug` <- `/icons/godot_editor/Debug.svg` **[check]** or: emblems/bug-mark
- [ ] `actions/debug/bug` <- `/icons/godot_editor/Issue.svg` **[check]** or: objects/explosion
- [ ] `actions/draw/color-picker` <- `/icons/godot_editor/ColorPicker.svg` **[check]**
- [ ] `actions/draw/draw-line` <- `/icons/godot_editor/Line.svg` **[check]**
- [ ] `actions/draw/draw-rectangle` <- `/icons/godot_editor/Rectangle.svg` **[check]**
- [ ] `actions/draw/grid` <- `/icons/action/grid.svg` **[check]**
- [ ] `actions/draw/grid` <- `/icons/godot_editor/Grid.svg` **[check]**
- [ ] `actions/draw/grid` <- `/icons/godot_editor/GridLayout.svg` **[check]**
- [ ] `actions/edit/copy` <- `/icons/action/copy.svg` **[check]**
- [ ] `actions/edit/delete` <- `/icons/action/delete.svg` **[check]**
- [ ] `actions/edit/edit` <- `/icons/action/edit.svg` **[check]** or: emblems/pencil-mark
- [ ] `actions/edit/edit` <- `/icons/godot_editor/Edit.svg` **[check]** or: emblems/pencil-mark
- [ ] `actions/edit/filter` <- `/icons/action/filter.svg` **[check]**
- [ ] `actions/edit/insert-link` <- `/icons/action/link.svg` **[check]** or: actions/navigation/pan-end, actions/network/chain
- [ ] `actions/edit/rename` <- `/icons/godot_editor/Rename.svg` **[check]**
- [ ] `actions/edit/search` <- `/icons/action/search.svg` **[check]** or: emblems/search-mark
- [ ] `actions/edit/search` <- `/icons/godot_editor/Search.svg` **[check]** or: emblems/search-mark
- [ ] `actions/favourites/favourites` <- `/icons/action/bookmark.svg` **[check]** or: emblems/book-mark
- [ ] `actions/favourites/favourites` <- `/icons/action/star.svg` **[check]** or: emblems/star-mark
- [ ] `actions/favourites/favourites` <- `/icons/godot_editor/Favorites.svg` **[check]**
- [ ] `actions/favourites/rating-off` <- `/icons/godot_editor/NonFavorite.svg` **[check]**
- [ ] `actions/file/diff` <- `/icons/expui/gutter/diff@14x14.svg` **[check]**
- [ ] `actions/file/document-multiple` <- `/icons/godot_editor/Duplicate.svg` **[check]** or: actions/window/window-duplicate
- [ ] `actions/finance/percent` <- `/icons/action/percent.svg` **[check]**
- [ ] `actions/flag/flag-blue` <- `/icons/action/flag.svg` **[check]**
- [ ] `actions/folder/folder-move` <- `/icons/action/move.svg` **[check]**
- [ ] `actions/folder/folder-share` <- `/icons/action/share.svg` **[check]** or: emblems/shared-mark
- [ ] `actions/im/chat` <- `/icons/agents-core/logo.svg` **[check]**
- [ ] `actions/im/chat` <- `/icons/com.python.community.impl.huggingFace/logo.svg` **[check]**
- [ ] `actions/im/chat` <- `/icons/com/intellij/python/hatch/expui/logo.svg`, `/images/intellij/python/hatch/common/expui/logo.svg` **[check]**
- [ ] `actions/im/chat` <- `/icons/logo.svg`, `/icons/com/intellij/python/sdk/ui/expui/logo.svg` **[check]**
- [ ] `actions/im/chat` <- `/ultimate/pycharmPromo.svg`, `/icons/com/jetbrains/pythonCore/python/pycharm.svg`, `/icons/com/intellij/python/pyproject/expui/logo.svg` **[check]**
- [ ] `actions/layout/button` <- `/com/intellij/internal/inspector/icons/button.svg` **[check]**
- [ ] `actions/layout/button` <- `/icons/godot_editor/Button.svg` **[check]**
- [ ] `actions/layout/checkbox` <- `/com/intellij/ide/ui/laf/icons/darcula/checkBox.svg` **[check]**
- [ ] `actions/layout/checkbox` <- `/com/intellij/ide/ui/laf/icons/intellij/checkBox.svg` **[check]**

## A18: Same name, to be checked (2 of 5)

- [ ] `actions/layout/checkbox` <- `/com/intellij/internal/inspector/icons/checkBox.svg` **[check]**
- [ ] `actions/layout/checkbox` <- `/icons/godot_editor/CheckBox.svg` **[check]**
- [ ] `actions/layout/checkbox` <- `/themes/expUI/icons/dark/checkBox.svg` **[check]**
- [ ] `actions/layout/radio-button` <- `/com/intellij/internal/inspector/icons/radioButton.svg` **[check]**
- [ ] `actions/mail/mail-send` <- `/icons/action/send.svg` **[check]**
- [ ] `actions/menu/dropdown` <- `/com/intellij/internal/inspector/icons/spinner.svg` **[check]** or: status/process/process-working-1
- [ ] `actions/menu/menu-more` <- `/icons/action/menu.svg` **[check]**
- [ ] `actions/menu/menu-more` <- `/icons/action/more-horizontal.svg` **[check]**
- [ ] `actions/menu/menu-more` <- `/icons/action/more-vertical.svg` **[check]**
- [ ] `actions/menu/separator` <- `/com/intellij/internal/inspector/icons/separator.svg` **[check]**
- [ ] `actions/navigation/collapse` <- `/expui/windows/collapse.svg` **[check]**
- [ ] `actions/navigation/collapse` <- `/icons/action/arrow-up.svg` **[check]** or: actions/navigation/move-up
- [ ] `actions/navigation/collapse` <- `/icons/action/chevron-up.svg` **[check]**
- [ ] `actions/navigation/collapse` <- `/icons/godot_editor/ArrowUp.svg` **[check]** or: actions/navigation/move-up
- [ ] `actions/navigation/collapse` <- `/icons/godot_editor/Collapse.svg` **[check]**
- [ ] `actions/navigation/collapse` <- `/icons/godot_editor/CollapseTree.svg` **[check]**
- [ ] `actions/navigation/down-right` <- `/icons/action/arrow-down-right.svg` **[check]**
- [ ] `actions/navigation/enter` <- `/icons/action/log-in.svg` **[check]**
- [ ] `actions/navigation/exit` <- `/expui/windows/close.svg` **[check]**
- [ ] `actions/navigation/exit` <- `/icons/godot_editor/Close.svg` **[check]**
- [ ] `actions/navigation/exit` <- `/linux/theme/gnome/close.svg` **[check]**
- [ ] `actions/navigation/exit` <- `/linux/theme/gnome/closeHover.svg` **[check]**
- [ ] `actions/navigation/exit` <- `/linux/theme/kde/close.svg`, `/linux/theme/kde/closeInactive.svg` **[check]**
- [ ] `actions/navigation/exit` <- `/linux/theme/kde/closeHover.svg` **[check]**
- [ ] `actions/navigation/exit` <- `/windows/closeHover.svg` **[check]**
- [ ] `actions/navigation/exit` <- `/windows/closeSmall.svg`, `/expui/windows/closeSmall.svg` **[check]**
- [ ] `actions/navigation/expand` <- `/icons/action/arrow-down.svg` **[check]** or: actions/navigation/move-down
- [ ] `actions/navigation/expand` <- `/icons/action/chevron-down.svg` **[check]**
- [ ] `actions/navigation/expand` <- `/icons/godot_editor/ArrowDown.svg` **[check]** or: actions/navigation/move-down
- [ ] `actions/navigation/expand-all` <- `/icons/godot_editor/ExpandTree.svg` **[check]**
- [ ] `actions/navigation/external-link` <- `/icons/action/external-link.svg` **[check]**
- [ ] `actions/navigation/external-link` <- `/icons/godot_editor/ExternalLink.svg` **[check]**
- [ ] `actions/navigation/move-back` <- `/icons/action/arrow-left.svg` **[check]** or: actions/navigation/pan-start
- [ ] `actions/navigation/move-back` <- `/icons/godot_editor/ArrowLeft.svg` **[check]** or: actions/navigation/pan-start
- [ ] `actions/navigation/move-back` <- `/icons/godot_editor/Back.svg` **[check]**
- [ ] `actions/navigation/move-down` <- `/icons/godot_editor/MoveDown.svg` **[check]**
- [ ] `actions/navigation/move-forward` <- `/icons/action/arrow-right.svg` **[check]** or: actions/navigation/pan-end, emblems/arrow-right-mark
- [ ] `actions/navigation/move-forward` <- `/icons/godot_editor/ArrowRight.svg` **[check]** or: actions/navigation/pan-end, emblems/arrow-right-mark
- [ ] `actions/navigation/move-forward` <- `/icons/godot_editor/Forward.svg` **[check]**
- [ ] `actions/navigation/move-up` <- `/icons/godot_editor/MoveUp.svg` **[check]**
- [ ] `actions/navigation/pan-end` <- `/icons/action/chevron-right.svg` **[check]**
- [ ] `actions/navigation/pan-start` <- `/icons/action/chevron-left.svg` **[check]**
- [ ] `actions/network/download` <- `/icons/action/download.svg` **[check]**
- [ ] `actions/network/download` <- `/linux/theme/gnome/restore.svg` **[check]**
- [ ] `actions/network/download` <- `/linux/theme/kde/restore.svg`, `/linux/theme/kde/restoreInactive.svg` **[check]**
- [ ] `actions/network/download` <- `/windows/restore.svg`, `/expui/windows/restore.svg`, `/icons/expUI/light/restore.svg` **[check]**
- [ ] `actions/network/upload` <- `/icons/action/upload.svg` **[check]**
- [ ] `actions/object/object-group` <- `/icons/godot_editor/Group.svg` **[check]** or: emblems/group-mark
- [ ] `actions/player/pause` <- `/icons/action/pause.svg` **[check]**
- [ ] `actions/player/pause` <- `/icons/godot_editor/Pause.svg` **[check]**
- [ ] `actions/player/repeat` <- `/icons/action/repeat.svg` **[check]**

## A19: Same name, to be checked (3 of 5)

- [ ] `actions/player/repeat` <- `/icons/godot_editor/Loop.svg` **[check]**
- [ ] `actions/player/skip-forward` <- `/icons/action/skip-forward.svg` **[check]**
- [ ] `actions/player/speaker` <- `/icons/action/speaker.svg` **[check]**
- [ ] `actions/player/start` <- `/icons/action/play.svg` **[check]**
- [ ] `actions/player/start` <- `/icons/godot_editor/Play.svg` **[check]**
- [ ] `actions/player/stop` <- `/icons/godot_editor/Stop.svg` **[check]** or: emblems/stop-mark
- [ ] `actions/save/save` <- `/icons/action/save.svg` **[check]** or: actions/save/save-all, emblems/save-mark
- [ ] `actions/save/save` <- `/icons/godot_editor/Save.svg` **[check]** or: actions/save/save-all, emblems/save-mark
- [ ] `actions/security/lock` <- `/icons/action/lock.svg` **[check]** or: emblems/private-modifier
- [ ] `actions/security/lock` <- `/icons/godot_editor/Lock.svg` **[check]** or: emblems/private-modifier
- [ ] `actions/security/unlock` <- `/icons/action/unlock.svg` **[check]**
- [ ] `actions/security/unlock` <- `/icons/godot_editor/Unlock.svg` **[check]**
- [ ] `actions/selection/cursor` <- `/cursor/Cursor_20.svg` **[check]**
- [ ] `actions/selection/cursor` <- `/icons/agentSetup/clients/cursor.svg` **[check]**
- [ ] `actions/selection/cursor` <- `/icons/cursor.svg` **[check]**
- [ ] `actions/snap/snap` <- `/icons/godot_editor/Snap.svg` **[check]**
- [ ] `actions/sort/sort` <- `/icons/godot_editor/Sort.svg` **[check]**
- [ ] `actions/symbols/add` <- `/icons/godot_editor/Add.svg` **[check]** or: emblems/add-mark-top
- [ ] `actions/symbols/cancel` <- `/icons/godot_editor/Clear.svg` **[check]**
- [ ] `actions/symbols/error` <- `/icons/godot_editor/Error.svg` **[check]**
- [ ] `actions/symbols/error-warning` <- `/icons/godot_editor/ErrorWarning.svg` **[check]**
- [ ] `actions/symbols/eye` <- `/icons/action/eye.svg` **[check]**
- [ ] `actions/symbols/eye-off` <- `/icons/action/eye-off.svg` **[check]**
- [ ] `actions/symbols/help` <- `/icons/godot_editor/Help.svg` **[check]**
- [ ] `actions/symbols/help` <- `/windows/help.svg`, `/expui/windows/help.svg`, `/windows/helpButton.svg` **[check]**
- [ ] `actions/symbols/information` <- `/icons/action/info.svg` **[check]** or: actions/symbols/help
- [ ] `actions/symbols/information` <- `/icons/godot_editor/Info.svg` **[check]** or: actions/symbols/help
- [ ] `actions/symbols/new-mark` <- `/icons/godot_editor/New.svg` **[check]**
- [ ] `actions/symbols/question` <- `/com/intellij/internal/inspector/icons/unknown.svg` **[check]** or: mime/unknown-file
- [ ] `actions/symbols/remove` <- `/icons/godot_editor/Remove.svg` **[check]** or: actions/symbols/remove-inline, actions/edit/delete
- [ ] `actions/symbols/warning` <- `/icons/godot_editor/Warning.svg` **[check]**
- [ ] `actions/system/shutdown` <- `/icons/action/power.svg` **[check]**
- [ ] `actions/system/system-log-out` <- `/icons/action/log-out.svg` **[check]**
- [ ] `actions/table/table` <- `/com/intellij/internal/inspector/icons/table.svg` **[check]** or: emblems/table-mark
- [ ] `actions/table/table` <- `/icons/action/table.svg` **[check]** or: emblems/table-mark
- [ ] `actions/table/table-projection` <- `/icons/godot_editor/Projection.svg` **[check]**
- [ ] `actions/text/bold` <- `/icons/action/bold.svg` **[check]**
- [ ] `actions/text/font-size` <- `/icons/godot_editor/FontSize.svg` **[check]**
- [ ] `actions/text/format-justify-fill` <- `/icons/godot_editor/MultiLine.svg` **[check]**
- [ ] `actions/text/italic` <- `/icons/action/italic.svg` **[check]**
- [ ] `actions/text/match-case` <- `/icons/godot_editor/MatchCase.svg` **[check]**
- [ ] `actions/tools/configure` <- `/icons/action/settings.svg` **[check]**
- [ ] `actions/tools/pin` <- `/icons/godot_editor/Pin.svg`, `/icons/godot_editor/PinPressed.svg` **[check]** or: actions/tools/pin-off
- [ ] `actions/transform/rotate-left` <- `/icons/godot_editor/Reload.svg`, `/icons/godot_editor/RotateLeft.svg` **[check]**
- [ ] `actions/transform/rotate-right` <- `/icons/godot_editor/RotateRight.svg` **[check]**
- [ ] `actions/transform/transform-crop` <- `/icons/action/crop.svg` **[check]**
- [ ] `actions/user/user` <- `/icons/action/user.svg` **[check]**
- [ ] `actions/user/users` <- `/icons/action/users.svg` **[check]**
- [ ] `actions/view/view-syntax` <- `/icons/action/code.svg` **[check]** or: emblems/code-mark
- [ ] `actions/window/view-groups` <- `/icons/godot_editor/Groups.svg` **[check]**
- [ ] `actions/window/view-list-tree` <- `/com/intellij/internal/inspector/icons/tree.svg` **[check]**

## A20: Same name, to be checked (4 of 5)

- [ ] `actions/window/view-list-tree` <- `/icons/godot_editor/Tree.svg` **[check]**
- [ ] `actions/window/view-restore` <- `/icons/action/minimize.svg` **[check]**
- [ ] `actions/window/view-restore` <- `/linux/theme/gnome/minimize.svg` **[check]**
- [ ] `actions/window/view-restore` <- `/linux/theme/gnome/minimizeHover.svg` **[check]**
- [ ] `actions/window/view-restore` <- `/linux/theme/kde/minimize.svg`, `/linux/theme/kde/minimizeInactive.svg` **[check]**
- [ ] `actions/window/view-restore` <- `/linux/theme/kde/minimizeHover.svg` **[check]**
- [ ] `actions/window/view-restore` <- `/windows/minimize.svg`, `/expui/windows/minimize.svg`, `/icons/expUI/light/minimize.svg` **[check]**
- [ ] `actions/window/window` <- `/icons/action/activity.svg` **[check]**
- [ ] `actions/window/window` <- `/icons/godot_editor/Window.svg` **[check]**
- [ ] `actions/window/window-maximize` <- `/icons/action/maximize.svg` **[check]**
- [ ] `actions/window/window-maximize` <- `/linux/theme/gnome/maximize.svg` **[check]**
- [ ] `actions/window/window-maximize` <- `/linux/theme/gnome/maximizeHover.svg` **[check]**
- [ ] `actions/window/window-maximize` <- `/linux/theme/kde/maximize.svg`, `/linux/theme/kde/maximizeInactive.svg` **[check]**
- [ ] `actions/window/window-maximize` <- `/linux/theme/kde/maximizeHover.svg` **[check]**
- [ ] `actions/window/window-maximize` <- `/windows/maximize.svg`, `/expui/windows/maximize.svg`, `/icons/expUI/light/maximize.svg` **[check]**
- [ ] `actions/zoom/zoom-in` <- `/icons/action/zoom-in.svg` **[check]**
- [ ] `actions/zoom/zoom-out` <- `/icons/action/zoom-out.svg` **[check]**
- [ ] `apps/console` <- `/icons/action/command.svg` **[check]**
- [ ] `apps/console` <- `/icons/action/terminal.svg` **[check]**
- [ ] `apps/visual-studio` <- `/visualStudio/VisualStudio_20.svg` **[check]**
- [ ] `devices/battery` <- `/icons/action/battery.svg` **[check]**
- [ ] `devices/camera-photo` <- `/icons/action/camera.svg` **[check]**
- [ ] `devices/camera-video` <- `/icons/action/video.svg` **[check]**
- [ ] `devices/cellphone-cloud` <- `/icons/action/phone.svg` **[check]** or: actions/call/call-start
- [ ] `devices/cpu` <- `/icons/action/cpu.svg` **[check]**
- [ ] `devices/hard-disk` <- `/icons/action/volume.svg` **[check]**
- [ ] `devices/keyboard` <- `/icons/godot_editor/Keyboard.svg` **[check]**
- [ ] `devices/monitor` <- `/icons/action/monitor.svg` **[check]**
- [ ] `devices/mouse` <- `/icons/godot_editor/Mouse.svg` **[check]**
- [ ] `devices/phone-apple-iphone` <- `/rider/runConfigurations/xamarinApple.svg`, `/rider/expui/runConfigurations/xamarinApple.svg` **[check]**
- [ ] `devices/server` <- `/icons/action/server.svg` **[check]**
- [ ] `devices/tablet` <- `/icons/action/tablet.svg` **[check]**
- [ ] `devices/video-television-cloud` <- `/icons/action/tv.svg` **[check]**
- [ ] `emblems/add-mark` <- `/icons/action/plus.svg` **[check]**
- [ ] `emblems/approved-mark` <- `/icons/action/check.svg` **[check]**
- [ ] `emblems/checkmark` <- `/com/intellij/ide/ui/laf/icons/darcula/checkmark.svg` **[check]**
- [ ] `emblems/checkmark` <- `/icons/godot_editor/StatusSuccess.svg` **[check]**
- [ ] `emblems/key-mark` <- `/icons/action/key.svg` **[check]** or: objects/key
- [ ] `emblems/key-mark` <- `/icons/godot_editor/Key.svg` **[check]** or: objects/key
- [ ] `emblems/shortcut` <- `/icons/godot_editor/Shortcut.svg` **[check]**
- [ ] `emblems/transfer-mark` <- `/icons/flowjs/Flow16.svg` **[check]** or: actions/window/view-list-icons
- [ ] `mime/archive` <- `/icons/action/archive.svg` **[check]**
- [ ] `mime/config-file` <- `/icons/expui/gutter/properties@14x14.svg` **[check]** or: preferences/preferences, actions/tools/configure
- [ ] `mime/document-placeholder` <- `/icons/godot_editor/Slot.svg` **[check]**
- [ ] `mime/file` <- `/icons/action/file.svg` **[check]**
- [ ] `mime/file` <- `/icons/godot_editor/File.svg` **[check]**
- [ ] `mime/font-file` <- `/icons/godot_editor/Font.svg` **[check]**
- [ ] `mime/font-file` <- `/icons/godot_editor/FontFile.svg` **[check]**
- [ ] `mime/go` <- `/ideIcons/GO_20.svg` **[check]**
- [ ] `mime/image-file` <- `/icons/action/image.svg` **[check]** or: actions/view/preview
- [ ] `mime/image-file` <- `/icons/godot_editor/Environment.svg`, `/icons/godot_editor/PreviewEnvironment.svg` **[check]**

## A21: Same name, to be checked (5 of 5)

- [ ] `mime/image-file` <- `/icons/godot_editor/Image.svg` **[check]** or: actions/view/preview
- [ ] `mime/js-source-file` <- `/icons/logos/jsx_16.svg`, `/org/jetbrains/kotlin/idea/icons/wizard/react.svg` **[check]**
- [ ] `mime/js-source-file` <- `/modifiers/js.svg` **[check]**
- [ ] `mime/kotlin` <- `/com/intellij/internal/inspector/icons/kotlin.svg` **[check]**
- [ ] `mime/kotlin` <- `/modifiers/kotlin.svg`, `/icons/kotlinLayer.svg` **[check]**
- [ ] `mime/schema` <- `/icons/action/layout.svg` **[check]**
- [ ] `mime/text-file` <- `/icons/godot_editor/TextFile.svg` **[check]**
- [ ] `mime/xml` <- `/icons/action/tag.svg` **[check]** or: actions/tag/tag
- [ ] `network/cloud` <- `/icons/action/cloud.svg` **[check]** or: emblems/cloud-mark
- [ ] `network/cloud` <- `/icons/ci/azure.svg` **[check]**
- [ ] `network/cloud` <- `/providers/azure.svg` **[check]**
- [ ] `network/globe` <- `/icons/action/globe.svg` **[check]**
- [ ] `network/pair-wireless` <- `/icons/action/cast.svg` **[check]**
- [ ] `objects/book` <- `/icons/action/book.svg` **[check]**
- [ ] `objects/bucket` <- `/icons/godot_editor/Bucket.svg` **[check]**
- [ ] `objects/calendar` <- `/icons/action/calendar.svg` **[check]**
- [ ] `objects/clock` <- `/icons/action/clock.svg` **[check]** or: emblems/clock-mark
- [ ] `objects/clock` <- `/icons/godot_editor/Time.svg` **[check]**
- [ ] `objects/clock` <- `/icons/godot_editor/Timer.svg` **[check]**
- [ ] `objects/coffee-bean-check` <- `/icons/expui/gutter/autowiredLiveBean@14x14.svg` **[check]**
- [ ] `objects/coffee-bean-check` <- `/icons/expui/gutter/liveBean@14x14.svg` **[check]**
- [ ] `objects/compass` <- `/icons/action/compass.svg` **[check]**
- [ ] `objects/cube` <- `/icons/godot_editor/Instance.svg` **[check]**
- [ ] `objects/database` <- `/icons/action/database.svg` **[check]**
- [ ] `objects/database-class` <- `/icons/embedded@24x24.svg` **[check]** or: actions/file/document-nested
- [ ] `objects/gift` <- `/icons/action/gift.svg` **[check]**
- [ ] `objects/mail` <- `/icons/action/mail.svg` **[check]**
- [ ] `objects/plugin` <- `/icons/expui/gutter/plugin@14x14.svg` **[check]**
- [ ] `objects/scope` <- `/icons/action/target.svg` **[check]**
- [ ] `objects/script` <- `/icons/godot_editor/Script.svg` **[check]**
- [ ] `objects/shader` <- `/icons/godot_editor/Shader.svg` **[check]**
- [ ] `objects/slider` <- `/com/intellij/internal/inspector/icons/slider.svg` **[check]**
- [ ] `objects/snowflake` <- `/providers/snowflake.svg` **[check]**
- [ ] `objects/speedometer` <- `/icons/godot_editor/Performance.svg` **[check]**
- [ ] `objects/tools` <- `/icons/godot_editor/Tools.svg` **[check]**
- [ ] `objects/tools` <- `/nodes/toolbox.svg` **[check]**
- [ ] `objects/wand` <- `/com/intellij/internal/inspector/icons/toolbar.svg` **[check]** or: actions/window/window-toolbar
- [ ] `places/folder` <- `/icons/action/folder.svg` **[check]**
- [ ] `places/folder` <- `/icons/godot_editor/Folder.svg` **[check]**
- [ ] `places/home` <- `/icons/action/home.svg` **[check]** or: actions/code/interface-home
- [ ] `preferences/dictionary` <- `/icons/godot_editor/Dictionary.svg` **[check]**
- [ ] `status/process/process-working-1` <- `/com/intellij/internal/inspector/icons/progressbar.svg` **[check]** or: objects/progress-bar
- [ ] `status/process/process-working-1` <- `/icons/godot_editor/ProgressBar.svg` **[check]** or: objects/progress-bar
- [ ] `status/security/shield` <- `/icons/action/shield.svg` **[check]**
- [ ] `status/task/task-process-1` <- `/icons/godot_editor/Progress1.svg` **[check]**
- [ ] `status/task/task-process-1` <- `/icons/godot_editor/Progress2.svg` **[check]**
- [ ] `status/task/task-process-2` <- `/icons/godot_editor/Progress3.svg` **[check]**
- [ ] `status/task/task-process-2` <- `/icons/godot_editor/Progress4.svg` **[check]**
- [ ] `status/task/task-process-2` <- `/icons/godot_editor/Progress5.svg` **[check]**
- [ ] `status/task/task-process-3` <- `/icons/godot_editor/Progress6.svg` **[check]**
- [ ] `status/task/task-process-3` <- `/icons/godot_editor/Progress7.svg` **[check]**
- [ ] `status/task/task-process-3` <- `/icons/godot_editor/Progress8.svg` **[check]**
