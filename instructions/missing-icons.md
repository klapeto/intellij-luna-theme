# Icon work list

> Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

Work list for the clean slate: the old icons were removed, and every icon now comes
from KDE-plasma-luna, first those the theme had, then the missing ones. Made by
`python3 instructions/icon-batches.py build` on 2026-12-27, which compares
the icons inside the installed IDEs with the old and the current `luna.theme.json`. It does not update itself.

IDEs compared: JetBrains Rider 2026.3.2, CLion 2026.3.2, WebStorm 2026.2.0.1, IntelliJ IDEA 2025.2, GoLand 2024.3.5.

| Batches | Icons | Designs to make in the sister | IDE paths |
|---|---|---|---|
| **R**: the theme had it, the sister has the picture | 283 | 0 | 1564 |
| **N**: the theme had it, the sister doesn't have it yet | 278 | 278 | 710 |
| **D**: new picture for missing IDE icons | 3341 | 3341 | 5373 |
| **A**: only mappings, to be checked | 0 | 0 | 674 |

Already done: 0. The number of D designs is an upper limit: many lines can
share a picture with another line or with an existing icon.

## How to use it

- Ask for a batch by its ID, for example "do D03". Follow [batch-icons.md](batch-icons.md).
- Do the **R** batches first, then **N**, then **D** and **A**. In R and N the most used
  folders come first; in D first what every IDE shows, then single languages and
  products. Skip those of IDEs you don't use.
- An **R** or **N** line is an icon the theme had: `image` <- the IDE paths that used it.
  Save the new image under that name. `refs` shows the old one, from commit 51e9832.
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

No IDE path used these 24 old images, so no batch makes them again:

- actions/code/class-pink
- actions/code/constructor-pink
- actions/code/method
- actions/layout/fragments
- actions/layout/horizontal-chain
- actions/layout/image-button
- actions/layout/multi-text-box
- actions/save/save
- actions/symbols/help-semi
- actions/virtual-machine/virtual-machines-running
- actions/window/user-code-window
- actions/window/window-inspect-code
- actions/window/window-left-bottom
- actions/window/window-left-top
- actions/window/window-top-right
- apps/editor
- apps/terminal
- devices/monitor
- devices/server-running
- emblems/protected-mark
- objects/assembly-analyze
- objects/database-plain
- objects/project/csharp-project-window
- places/assembly-folder-open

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
| Pictures larger than 24 px (illustrations and large logos) | 319 |
| Blank icons | 41 |

Dark versions (`_dark.svg`) are not counted. 423 paths in the theme are in none of these
IDEs, for example those of Android Studio or older versions; they do no harm.

## Batches

| Batch | Contents | Icons | IDE paths |
|---|---|---|---|
| R01 (done) | Bring from the sister: mime, code | 35 | 252 |
| R02 (done) | Bring from the sister: code, symbols | 35 | 259 |
| R03 (done) | Bring from the sister: objects, places, edit | 36 | 257 |
| R04 (done) | Bring from the sister: edit, apps, file, emblems, navigation | 35 | 165 |
| R05 (done) | Bring from the sister: navigation, devices, folder, player, test, window | 35 | 205 |
| R06 (done) | Bring from the sister: window, refresh, network, tools, favourites, text, user, run, step, vcs, build, security, objects/chart | 36 | 251 |
| R07 (done) | Bring from the sister: tag, clock, draw, zoom, localization, selection, sort, objects/project, im, table, database, system, preferences, call, layout, save, tab, status/notification, menu, virtual-machine, mime, objects, navigation, devices | 35 | 119 |
| R08 | Bring from the sister: devices, folder, window, favourites, network, draw, system, preferences, layout, tab, menu, alignment, map, shop, transform, video, view, status/audio | 36 | 56 |
| N01 | Design in the sister: code, mime | 34 | 96 |
| N02 | Design in the sister: mime, navigation, run, places | 35 | 119 |
| N03 | Design in the sister: places, debug, objects, window, objects/project | 35 | 98 |
| N04 | Design in the sister: objects/project, symbols, test, group, file | 35 | 100 |
| N05 | Design in the sister: file, table, database, profile, apps, build, layout | 34 | 87 |
| N06 | Design in the sister: layout, virtual-machine, player, text, edit, tools, emblems, view, folder, layers, step | 35 | 93 |
| N07 | Design in the sister: step, draw, system, menu, misc, save, devices, zoom, code, mime, navigation, run, objects, window, test, file, profile, apps, build, layout | 35 | 65 |
| N08 | Design in the sister: layout, layers, step, draw, system, devices, im, map, network, video | 35 | 52 |
| D01 | Editor, actions and general controls (1 of 3) | 39 | 65 |
| D02 | Editor, actions and general controls (2 of 3) | 39 | 57 |
| D03 | Editor, actions and general controls (3 of 3) | 40 | 68 |
| D04 | Tool windows, notifications and status (1 of 2) | 40 | 53 |
| D05 | Tool windows, notifications and status (2 of 2) | 40 | 80 |
| D06 | Gutter, hierarchy and code symbols (1 of 4) | 37 | 71 |
| D07 | Gutter, hierarchy and code symbols (2 of 4) | 37 | 45 |
| D08 | Gutter, hierarchy and code symbols (3 of 4) | 37 | 72 |
| D09 | Gutter, hierarchy and code symbols (4 of 4) | 37 | 75 |
| D10 | Run, debug, test and profile (1 of 2) | 45 | 83 |
| D11 | Run, debug, test and profile (2 of 2) | 45 | 84 |
| D12 | Version control, diff and review (1 of 2) | 44 | 61 |
| D13 | Version control, diff and review (2 of 2) | 44 | 53 |
| D14 | File types and languages (1 of 2) | 24 | 43 |
| D15 | File types and languages (2 of 2) | 25 | 56 |
| D16 | Code With Me | 36 | 63 |
| D17 | Databases (1 of 4) | 39 | 75 |
| D18 | Databases (2 of 4) | 40 | 62 |
| D19 | Databases (3 of 4) | 40 | 75 |
| D20 | Databases (4 of 4) | 40 | 74 |
| D21 | Terminal, web, markup and built-in tools (1 of 5) | 37 | 54 |
| D22 | Terminal, web, markup and built-in tools (2 of 5) | 38 | 63 |
| D23 | Terminal, web, markup and built-in tools (3 of 5) | 37 | 49 |
| D24 | Terminal, web, markup and built-in tools (4 of 5) | 38 | 55 |
| D25 | Terminal, web, markup and built-in tools (5 of 5) | 38 | 49 |
| D26 | AI Assistant and Air (1 of 5) | 37 | 42 |
| D27 | AI Assistant and Air (2 of 5) | 37 | 45 |
| D28 | AI Assistant and Air (3 of 5) | 38 | 48 |
| D29 | AI Assistant and Air (4 of 5) | 37 | 46 |
| D30 | AI Assistant and Air (5 of 5) | 38 | 48 |
| D31 | Rider (1 of 5) | 41 | 104 |
| D32 | Rider (2 of 5) | 42 | 67 |
| D33 | Rider (3 of 5) | 41 | 67 |
| D34 | Rider (4 of 5) | 42 | 85 |
| D35 | Rider (5 of 5) | 42 | 85 |
| D36 | ReSharper: symbols, projects and files (1 of 7) | 40 | 70 |
| D37 | ReSharper: symbols, projects and files (2 of 7) | 40 | 64 |
| D38 | ReSharper: symbols, projects and files (3 of 7) | 40 | 54 |
| D39 | ReSharper: symbols, projects and files (4 of 7) | 41 | 66 |
| D40 | ReSharper: symbols, projects and files (5 of 7) | 40 | 67 |
| D41 | ReSharper: symbols, projects and files (6 of 7) | 40 | 76 |
| D42 | ReSharper: symbols, projects and files (7 of 7) | 41 | 76 |
| D43 | ReSharper: common, inspections and services (1 of 10) | 42 | 60 |
| D44 | ReSharper: common, inspections and services (2 of 10) | 43 | 58 |
| D45 | ReSharper: common, inspections and services (3 of 10) | 42 | 50 |
| D46 | ReSharper: common, inspections and services (4 of 10) | 43 | 59 |
| D47 | ReSharper: common, inspections and services (5 of 10) | 43 | 67 |
| D48 | ReSharper: common, inspections and services (6 of 10) | 42 | 60 |
| D49 | ReSharper: common, inspections and services (7 of 10) | 43 | 84 |
| D50 | ReSharper: common, inspections and services (8 of 10) | 42 | 80 |
| D51 | ReSharper: common, inspections and services (9 of 10) | 43 | 102 |
| D52 | ReSharper: common, inspections and services (10 of 10) | 43 | 87 |
| D53 | Docker, Kubernetes and cloud (1 of 2) | 41 | 74 |
| D54 | Docker, Kubernetes and cloud (2 of 2) | 42 | 56 |
| D55 | C, C++ and embedded (1 of 3) | 30 | 54 |
| D56 | C, C++ and embedded (2 of 3) | 30 | 45 |
| D57 | C, C++ and embedded (3 of 3) | 31 | 75 |
| D58 | JavaScript, TypeScript and Node.js (1 of 3) | 30 | 38 |
| D59 | JavaScript, TypeScript and Node.js (2 of 3) | 30 | 44 |
| D60 | JavaScript, TypeScript and Node.js (3 of 3) | 31 | 34 |
| D61 | Python and notebooks (1 of 2) | 36 | 51 |
| D62 | Python and notebooks (2 of 2) | 36 | 58 |
| D63 | Go, Rust, Kotlin, Groovy and other languages (1 of 2) | 39 | 69 |
| D64 | Go, Rust, Kotlin, Groovy and other languages (2 of 2) | 39 | 68 |
| D65 | Java and build tools (1 of 3) | 40 | 91 |
| D66 | Java and build tools (2 of 3) | 40 | 87 |
| D67 | Java and build tools (3 of 3) | 41 | 98 |
| D68 | Spring | 21 | 35 |
| D69 | JPA (1 of 2) | 24 | 48 |
| D70 | JPA (2 of 2) | 25 | 54 |
| D71 | Unity, Godot and game development | 39 | 74 |
| D72 | dotMemory, dotTrace and dotCover (1 of 10) | 40 | 54 |
| D73 | dotMemory, dotTrace and dotCover (2 of 10) | 41 | 55 |
| D74 | dotMemory, dotTrace and dotCover (3 of 10) | 41 | 53 |
| D75 | dotMemory, dotTrace and dotCover (4 of 10) | 40 | 41 |
| D76 | dotMemory, dotTrace and dotCover (5 of 10) | 41 | 49 |
| D77 | dotMemory, dotTrace and dotCover (6 of 10) | 41 | 45 |
| D78 | dotMemory, dotTrace and dotCover (7 of 10) | 40 | 75 |
| D79 | dotMemory, dotTrace and dotCover (8 of 10) | 41 | 47 |
| D80 | dotMemory, dotTrace and dotCover (9 of 10) | 41 | 43 |
| D81 | dotMemory, dotTrace and dotCover (10 of 10) | 41 | 47 |
| D82 | ReSharper: options, Visual Studio and product UI (1 of 5) | 36 | 46 |
| D83 | ReSharper: options, Visual Studio and product UI (2 of 5) | 37 | 53 |
| D84 | ReSharper: options, Visual Studio and product UI (3 of 5) | 36 | 39 |
| D85 | ReSharper: options, Visual Studio and product UI (4 of 5) | 37 | 39 |
| D86 | ReSharper: options, Visual Studio and product UI (5 of 5) | 37 | 44 |
| D87 | Other platform icons (1 of 2) | 23 | 40 |
| D88 | Other platform icons (2 of 2) | 24 | 48 |
| A01 | Known twins (1 of 1) | 0 | 132 |
| A02 | Same name, to be checked (1 of 6) | 0 | 112 |
| A03 | Same name, to be checked (2 of 6) | 0 | 75 |
| A04 | Same name, to be checked (3 of 6) | 0 | 86 |
| A05 | Same name, to be checked (4 of 6) | 0 | 78 |
| A06 | Same name, to be checked (5 of 6) | 0 | 87 |
| A07 | Same name, to be checked (6 of 6) | 0 | 104 |

## R01: Bring from the sister: mime, code

- [x] `mime/archive` <- `/expui/vcs/shelve.svg`, `/fileTypes/archive.svg`, `/vcs/Shelve.svg`; sister: mime/archive **[no 16]**
- [x] `mime/c` <- `/icons/fileTypes/c.svg`, `/icons/expui/fileTypes/c.svg`; new: `/expui/fileTypes/c.svg`; sister: mime/c-source-file
- [x] `mime/certificate` <- `/resharper/ProjectModel/Certificate.svg`; sister: mime/certificate **[no 16]**
- [x] `mime/config-file` <- `/fileTypes/css.svg`, `/fileTypes/yaml.svg`, `/icons/toml-file.svg`, `/fileTypes/config.svg`, `/icons/newui/toml.svg`, `/nodes/editorconfig.svg`, `/fileTypes/properties.svg`, `/expui/fileTypes/editorConfig.svg`, `/resharper/ProjectModel/Manifest.svg`, `/fileTypes/editorConfig.svg`; new: `/expui/fileTypes/css.svg`, `/expui/fileTypes/yaml.svg`, `/images/intellij/python/community/impl/conda/common/expui/yaml.svg`, `/expui/fileTypes/toml.svg`, `/expui/fileTypes/config.svg`, `/resharper/expui/ProjectModel/Manifest.svg`; sister: mime/config-file
- [x] `mime/core-dump` <- `/actions/dump.svg`, `/icons/coreDumpDebug.svg`, `/icons/expui/coreDumpDebug.svg`, `/expui/debugger/dbPrimitive.svg`, `/resharper/ExternalSources/Blob.svg`, `/rider/runConfigurations/coreDumpOpen.svg`, `/debugger/dbPrimitive.svg`, `/icons/disassemblerToolWindow.svg`, `/icons/disassemblerToolWindow@20x20.svg`, `/icons/expui/disassemblerToolWindow.svg`, `/rider/toolWindows/toolWindowILViewer.svg`, `/icons/expui/disassemblerToolWindow@20x20.svg`, `/rider/expui/toolWindows/toolWindowILViewer.svg`, `/rider/toolWindows/toolWindowILViewer@20x20.svg`, `/rider/expui/toolWindows/toolWindowILViewer@20x20.svg`; new: `/expui/run/dumpThreads.svg`, `/rider/expui/runConfigurations/coreDumpOpen.svg`; sister: mime/binary
- [x] `mime/csharp` <- `/fileTypes/Csharp.svg`, `/expui/fileTypes/Csharp.svg`, `/resharper/PsiCSharp/Csharp.svg`, `/resharper/LiveTemplatesCSharp/ScopeCS.svg`, `/resharper/expui/LiveTemplatesCSharp/ScopeCS.svg`, `/rider/actions/csharpInteractive.svg`; new: `/resharper/expui/PsiCSharp/Csharp.svg`; sister: mime/cs-source-file
- [x] `mime/document` <- `/nodes/template.svg`, `/gutter/javadocRead.svg`, `/icons/MarkdownPlugin.svg`, `/icons/dockerRegistry.svg`, `/expui/fileTypes/markdown.svg`, `/resharper/Common/Document.svg`, `/icons/expui/dockerRegistry.svg`, `/expui/toolwindows/documentation.svg`, `/fileTypes/markdown.svg`, `/studio/icons/shell/tool-windows/logcat.svg`, `/studio/icons/shell/tool-windows/logcat@20x20.svg`; new: `/expui/nodes/template.svg`, `/icons/expui/markdown.svg`, `/expui/gutter/javadocRead.svg`; sister: mime/document
- [x] `mime/file` <- `/fileTypes/custom.svg`, `/fileTypes/unknown.svg`, `/fileTypes/any_type.svg`, `/expui/fileTypes/groovy.svg`, `/resharper/ExternalSources/File.svg`, `/fileTypes/groovy.svg`; new: `/icons/groovy/groovyFile.svg`, `/icons/groovy/groovy_16x16.svg`, `/icons/groovy/newui/groovy.svg`, `/icons/groovy/groovy_outsideSources.svg`, `/expui/fileTypes/unknown.svg`, `/expui/fileTypes/anyType.svg`; sister: mime/file
- [x] `mime/h` <- `/icons/fileTypes/h.svg`, `/icons/expui/fileTypes/h.svg`, `/rider/fileTypes/cppHeader.svg`, `/resharper/PsiSymbols/CppHeader.svg`, `/rider/expui/fileTypes/cppHeader.svg`; new: `/expui/fileTypes/h.svg`, `/icons/cppLanguages/cppHeader.svg`, `/icons/cppLanguages/expui/cppHeader.svg`, `/resharper/expui/PsiSymbols/CppHeader.svg`; sister: mime/header-file
- [x] `mime/html` <- `/fileTypes/html.svg`, `/fileTypes/xhtml.svg`, `/com/intellij/ws/rest/client/icons/expui/httpRequestsFiletype.svg`, `/icons/httpRequestsFiletype.svg`, `/icons/expui/httpRequestsFiletype.svg`, `/com/intellij/ws/rest/client/icons/httpRequestsFiletype.svg`; new: `/expui/fileTypes/html.svg`, `/expui/fileTypes/xhtml.svg`, `/com/intellij/ws/rest/client/icons/http_requests_filetype.svg`; sister: mime/html
- [x] `mime/image-file` <- `/fileTypes/image.svg`, `/resharper/LiveTemplatesResx/Resx.svg`, `/resharper/expui/LiveTemplatesResx/Resx.svg`, `/org/intellij/images/icons/ImagesFileType.svg`; new: `/expui/fileTypes/image.svg`; sister: mime/image
- [x] `mime/iso-file` <- `/icons/expui/imagesList.svg`, `/icons/expui/singleImage.svg`, `/icons/imagesList.svg`, `/icons/singleImage.svg`; new: `/icons/workloads.svg`, `/icons/ImagesList_2.svg`, `/icons/newui/workloads.svg`, `/icons/SingleImage.svg`; sister: mime/iso-file
- [x] `mime/json` <- `/fileTypes/json.svg`, `/resharper/ServicesNavigation/UsageMethodParameterDeclaration.svg`, `/resharper/expui/ServicesNavigation/UsageMethodParameterDeclaration.svg`; new: `/expui/fileTypes/json.svg`, `/expui/fileTypes/sourceMap.svg`; sister: mime/json
- [x] `mime/library` <- `/nodes/ppJar.svg`, `/expui/nodes/library.svg`, `/nodes/library.svg`; sister: mime/library
- [x] `mime/list-file` <- `/actions/report.svg`, `/vcs/changelist.svg`, `/actions/listFiles.svg`, `/expui/actions/report.svg`, `/toolwindows/toolWindowTodo.svg`, `/resharper/Xamarin/PlistFile.svg`, `/resharper/expui/Xamarin/PlistFile.svg`, `/resharper/ServicesNavigation/UsagePropertyTypeDeclaration.svg`, `/resharper/expui/ServicesNavigation/UsagePropertyTypeDeclaration.svg`; new: `/icons/showLogs.svg`, `/icons/changelog.svg`, `/expui/vcs/changelist.svg`, `/icons/newui/showLogs.svg`, `/icons/newui/changelog.svg`, `/expui/toolwindows/todo.svg`, `/expui/toolwindows/todo@20x20.svg`; sister: actions/file/list
- [x] `mime/makefile` <- `/icons/makefile.svg`, `/icons/gradleFile.svg`, `/icons/makefileToolWindow.svg`, `/icons/expui/makefileToolWindow.svg`, `/icons/expui/makefileToolWindow@20x20.svg`, `/icons/makefileToolWindow@20x20.svg`; new: `/icons/expui/makefile.svg`; sister: mime/application-x-m4
- [x] `mime/razor-file` <- `/nodes/annotationtype.svg`, `/rider/fileTypes/razorCSharp.svg`, `/resharper/PsiRazorCSharp/RazorCS.svg`, `/rider/expui/fileTypes/razorCSharp.svg`, `/resharper/ServicesRazor/ScopeRazor.svg`, `/resharper/expui/PsiRazorCSharp/RazorCS.svg`, `/resharper/expui/ServicesRazor/ScopeRazor.svg`, `/org/jetbrains/kotlin/idea/icons/annotationKotlin.svg`; new: `/expui/nodes/annotation.svg`, `/rider/fileTypes/razorVBasic.svg`, `/rider/expui/fileTypes/razorVBasic.svg`, `/resharper/ServicesRazorCSharp/ScopeRazorCS.svg`, `/resharper/expui/ServicesRazorCSharp/ScopeRazorCS.svg`, `/org/jetbrains/kotlin/idea/icons/expui/annotationKotlin.svg`; sister: actions/code/annotation
- [x] `mime/resource-file` <- `/resharper/PsiResx/ResxFile.svg`; sister: mime/resource-file **[no 16]**
- [x] `mime/schema` <- `/icons/diagramAction.svg`, `/icons/expui/diagramAction.svg`, `/resharper/ServicesNavigation/UsageExtendedType.svg`, `/resharper/expui/ServicesNavigation/UsageExtendedType.svg`; sister: mime/schema
- [x] `mime/script-file` <- `/fileTypes/javaScript.svg`, `/expui/fileTypes/shell.svg`, `/icons/fileTypes/TypeScriptFile.svg`, `/icons/fileTypes/TypeScriptTest.svg`, `/icons/typescript/TypeScript_Compiler.svg`, `/icons/com/jetbrains/pythonCore/python/pythonConsoleToolWindow.svg`, `/icons/shFile.svg`, `/fileTypes/shell.svg`, `/fileTypes/TypeScriptFile.svg`; new: `/expui/fileTypes/javaScript.svg`, `/icons/JavaScript_debug_configuration.svg`, `/icons/expui/javaScriptDebugConfiguration.svg`, `/org/jetbrains/kotlin/idea/icons/wizard/js.svg`, `/org/jetbrains/kotlin/idea/icons/expui/wizard/js.svg`, `/expui/fileTypes/typeScript.svg`, `/icons/expui/fileTypes/typeScript.svg`, `/icons/expui/fileTypes/tsTest.svg`, `/icons/expui/typescript/toolWindowTypeScript.svg`, `/icons/expui/typescript/toolWindowTypeScript@20x20.svg`, `/icons/com/jetbrains/pythonCore/python/expui/pythonConsoleToolWindow.svg`, `/icons/com/jetbrains/pythonCore/python/expui/pythonConsoleToolWindow@20x20.svg`; sister: mime/script-file
- [x] `mime/settings-file` <- `/ide/configFile.svg`; new: `/expui/ide/configFile.svg`; sister: mime/config-file **[merge]** into mime/config-file
- [x] `mime/signature-file` <- `/resharper/Xamarin/EntitlementFile.svg`, `/resharper/expui/Xamarin/EntitlementFile.svg`; sister: mime/signature
- [x] `mime/symbol-file` <- `/resharper/ServicesNavigation/UsageFieldTypeDeclaration.svg`, `/resharper/expui/ServicesNavigation/UsageFieldTypeDeclaration.svg`; sister: mime/symbol-file **[no 16]**
- [x] `mime/text-file` <- `/fileTypes/text.svg`; sister: mime/text-file
- [x] `mime/unknown-file` <- `/resharper/ProjectModel/Unknown.svg`, `/resharper/UnitTesting/StatusUnknown.svg`; new: `/nodes/unknown.svg`, `/expui/nodes/unknown.svg`, `/resharper/expui/ProjectModel/Unknown.svg`, `/resharper/expui/UnitTesting/StatusUnknown.svg`; sister: network/cookie **[no 16]**
- [x] `mime/virtual-machine-file` <- `/icons/DockerFile_1.svg`; sister: mime/application-x-smb-workgroup
- [x] `mime/xml` <- `/fileTypes/xml.svg`, `/resharper/PsiXml/XmlFile.svg`, `/resharper/PsiXaml/XamlFile.svg`, `/resharper/ServicesXaml/ScopeXaml.svg`, `/resharper/expui/ServicesXaml/ScopeXaml.svg`, `/resharper/ServicesNavigation/UsageTypeArgument.svg`, `/resharper/expui/ServicesNavigation/UsageTypeArgument.svg`; new: `/fileTypes/dtd.svg`, `/expui/fileTypes/xml.svg`, `/rider/fileTypes/xml.svg`, `/rider/expui/fileTypes/xml.svg`, `/resharper/expui/PsiXml/XmlFile.svg`, `/resharper/LiveTemplatesXml/ScopeXml.svg`, `/resharper/expui/LiveTemplatesXml/ScopeXml.svg`, `/resharper/expui/PsiXaml/XamlFile.svg`, `/resharper/CommonFeaturesOptions/Xaml.svg`, `/resharper/expui/CommonFeaturesOptions/Xaml.svg`; sister: mime/xml
- [x] `actions/code/abstract-class` <- `/nodes/abstractClass.svg`; new: `/expui/nodes/classAbstract.svg`; sister: actions/code/code-abstract-class
- [x] `actions/code/anonymous-method` <- `/resharper/PsiSymbols/AnonymousMethod.svg`; new: `/resharper/expui/PsiSymbols/AnonymousMethod.svg`; sister: actions/code/anonymous-method **[no 16]**
- [x] `actions/code/brackets` <- `/ide/localScope.svg`, `/resharper/PsiSymbols/Namespace.svg`; new: `/expui/ide/localScope.svg`, `/ide/localScopeAction.svg`, `/resharper/expui/PsiSymbols/Namespace.svg`, `/resharper/DotTraceCore/FoundNamespace.svg`, `/resharper/DotCover/ToolbarFlattenNamespaces.svg`, `/resharper/expui/DotTraceCore/FoundNamespace.svg`, `/resharper/expui/DotCover/ToolbarFlattenNamespaces.svg`; sister: actions/code/code-context **[no 16]**
- [x] `actions/code/branch` <- `/vcs/branch.svg`, `/vcs/branchNode.svg`, `/toolwindows/toolWindowChanges.svg`; sister: actions/code/branch
- [x] `actions/code/class` <- `/nodes/class.svg`, `/icons/schema.svg`, `/icons/expui/schema.svg`, `/fileTypes/javaClass.svg`, `/resharper/PsiSymbols/Class.svg`, `/resharper/Services/TypeHierarchyToolWindow.svg`, `/org/jetbrains/kotlin/idea/icons/classKotlin.svg`, `/org/jetbrains/kotlin/idea/icons/expui/classKotlin.svg`, `/org/jetbrains/kotlin/idea/icons/abstractClassKotlin.svg`, `/progress/pause.svg`, `/studio/icons/shell/tool-windows/component-tree.svg`; new: `/expui/nodes/class.svg`, `/icons/newui/schema.svg`, `/resharper/expui/PsiSymbols/Class.svg`, `/resharper/DotTraceCore/FoundClass.svg`, `/resharper/expui/DotTraceCore/FoundClass.svg`, `/resharper/expui/Services/TypeHierarchyToolWindow.svg`, `/org/jetbrains/kotlin/idea/icons/expui/abstractClassKotlin.svg`; sister: actions/code/code-class
- [x] `actions/code/constant` <- `/debugger/value.svg`, `/expui/debugger/value.svg`, `/resharper/PsiSymbols/Const.svg`, `/resharper/PsiSymbols/LocalConst.svg`; new: `/icons/registers.svg`, `/icons/expui/registers.svg`, `/resharper/expui/PsiSymbols/Const.svg`, `/resharper/expui/PsiSymbols/LocalConst.svg`; sister: actions/code/constant
- [x] `actions/code/constructor` <- `/resharper/PsiSymbols/Constructor.svg`; new: `/resharper/expui/PsiSymbols/Constructor.svg`; sister: actions/code/constructor **[no 16]**
- [x] `actions/code/delegate` <- `/resharper/PsiSymbols/Delegate.svg`; new: `/resharper/expui/PsiSymbols/Delegate.svg`; sister: actions/code/delegate **[no 16]**

## R02: Bring from the sister: code, symbols

- [x] `actions/code/enum` <- `/nodes/enum.svg`, `/resharper/PsiSymbols/Enum.svg`, `/org/jetbrains/kotlin/idea/icons/enumKotlin.svg`; new: `/expui/nodes/enum.svg`, `/resharper/expui/PsiSymbols/Enum.svg`, `/org/jetbrains/kotlin/idea/icons/expui/enumKotlin.svg`; sister: actions/code/enum
- [x] `actions/code/enum-member` <- `/resharper/PsiSymbols/EnumMember.svg`; new: `/resharper/expui/PsiSymbols/EnumMember.svg`; sister: actions/code/enum-member **[no 16]**
- [x] `actions/code/event` <- `/actions/lightning.svg`, `/resharper/PsiSymbols/Event.svg`, `/expui/breakpoints/breakpointException.svg`, `/icons/chat/mode/codeGeneration.svg`, `/breakpoints/breakpointException.svg`, `/studio/icons/layout-editor/palette/request-focus.svg`; new: `/expui/actions/lightning.svg`, `/resharper/expui/PsiSymbols/Event.svg`, `/debugger/db_exception_breakpoint.svg`; sister: actions/code/event
- [x] `actions/code/extension-method` <- `/resharper/PsiSymbols/ExtensionMethod.svg`; new: `/resharper/expui/PsiSymbols/ExtensionMethod.svg`; sister: actions/code/extension-method **[no 16]**
- [x] `actions/code/function` <- `/nodes/method.svg`, `/nodes/function.svg`, `/expui/nodes/function.svg`, `/resharper/DpaCore/Closure.svg`, `/resharper/PsiSymbols/Method.svg`; new: `/expui/nodes/method.svg`, `/resharper/expui/DpaCore/Closure.svg`, `/resharper/expui/PsiSymbols/Method.svg`; sister: actions/code/code-function
- [x] `actions/code/git` <- `/expui/general/vcs.svg`, `/resharper/Common/CompositeElement.svg`, `/org/jetbrains/plugins/gitlab/gitLabToolWindow.svg`, `/vcs/vcs.svg`, `/general/vcs.svg`; new: `/unityIcons/Explorer/FolderDependencies.svg`, `/resharper/expui/Common/CompositeElement.svg`, `/expui/unityIcons/Explorer/FolderDependencies.svg`, `/org/jetbrains/plugins/gitlab/expui/gitLabToolWindow.svg`, `/org/jetbrains/plugins/gitlab/expui/gitLabToolWindow@20x20.svg`; sister: actions/code/git
- [x] `actions/code/interface` <- `/nodes/interface.svg`, `/org/jetbrains/kotlin/idea/icons/interfaceKotlin.svg`; new: `/expui/nodes/interface.svg`, `/org/jetbrains/kotlin/idea/icons/expui/interfaceKotlin.svg`; sister: actions/code/interface
- [x] `actions/code/internal` <- `/expui/toolwindows/messages.svg`, `/resharper/PsiSymbols/Internal.svg`, `/toolwindows/messages.svg`; new: `/toolwindows/toolWindowMessages.svg`, `/expui/toolwindows/messages@20x20.svg`, `/resharper/expui/PsiSymbols/Internal.svg`; sister: actions/code/internal
- [x] `actions/code/keyword` <- `/resharper/PsiSymbols/Keyword.svg`, `/resharper/DpaCore/Highlighting.svg`, `/resharper/FeaturesEnvironmentOptions/Highlighting.svg`; new: `/resharper/expui/PsiSymbols/Keyword.svg`, `/resharper/expui/DpaCore/Highlighting.svg`, `/resharper/DotCover/ToolbarToggleHighlighting.svg`, `/resharper/expui/DotCover/ToolbarToggleHighlighting.svg`, `/resharper/expui/FeaturesEnvironmentOptions/Highlighting.svg`; sister: actions/code/keyword
- [x] `actions/code/member` <- `/objectBrowser/showMembers.svg`, `/resharper/FileLayout/Member.svg`; new: `/expui/objectBrowser/showMembers.svg`; sister: actions/code/member
- [x] `actions/code/module` <- `/rider/debugger/modulesView.svg`, `/rider/templates/TemplateAspire.svg`, `/rider/expui/debugger/modulesView.svg`, `/rider/expui/templates/TemplateAspire.svg`; new: `/icons/serviceAspire.svg`, `/icons/runConfigAspire.svg`, `/icons/expui/serviceAspire.svg`, `/icons/expui/runConfigAspire.svg`, `/resharper/PsiVB/VbModule.svg`, `/resharper/expui/PsiVB/VbModule.svg`; sister: actions/code/module
- [x] `actions/code/package` <- `/nodes/package.svg`, `/expui/actions/deploy.svg`, `/icons/buildTools/npm/npm_13.svg`, `/icons/buildTools/npm/npm_16.svg`, `/resharper/ProjectModel/NuGet.svg`, `/rider/toolwindows/toolWindowNuGet.svg`, `/actions/deploy.svg`, `/rider/toolWindows/toolWindowNuGet.svg`, `/studio/icons/shell/toolbar/sdk-manager.svg`, `/rider/toolWindows/toolWindowNuGet@20x20.svg`, `/icons/com/jetbrains/python/pythonPackages.svg`; new: `/nodes/deploy.svg`, `/expui/nodes/package.svg`, `/icons/expui/fileTypes/npm.svg`, `/icons/expui/toolwindow/npm.svg`, `/icons/expui/toolwindow/npm@20x20.svg`, `/resharper/expui/ProjectModel/NuGet.svg`, `/rider/expui/toolwindows/toolWindowNuGet.svg`, `/rider/expui/toolwindows/toolWindowNuGet@20x20.svg`; sister: objects/software **[no 16]**
- [x] `actions/code/project` <- `/nodes/project.svg`, `/general/projectTab.svg`, `/toolwindows/toolWindowProject.svg`, `/resharper/ProjectModel/Project.svg`; new: `/resharper/expui/ProjectModel/Project.svg`; sister: actions/code/project
- [x] `actions/code/regex` <- `/actions/regex.svg`, `/actions/regexHovered.svg`; new: `/expui/inline/regex.svg`, `/actions/regexSelected.svg`; sister: actions/code/regex
- [x] `actions/code/solution` <- `/rider/fileTypes/solution.svg`; new: `/rider/expui/fileTypes/solution.svg`; sister: actions/code/solution **[no 16]**
- [x] `actions/code/struct` <- `/resharper/PsiSymbols/Struct.svg`, `/toolwindows/toolWindowStructure.svg`, `/studio/icons/layout-editor/palette/flow.svg`; new: `/expui/toolwindows/structure.svg`, `/expui/toolwindows/structure@20x20.svg`, `/resharper/expui/PsiSymbols/Struct.svg`; sister: actions/code/package
- [x] `actions/code/text-box` <- `/nodes/textArea.svg`, `/studio/icons/layout-editor/palette/textfield.svg`, `/studio/icons/layout-editor/palette/image-button.svg`, `/studio/icons/layout-editor/palette/date-textfield.svg`, `/studio/icons/layout-editor/palette/time-textfield.svg`, `/studio/icons/layout-editor/palette/email-textfield.svg`, `/studio/icons/layout-editor/palette/phone-textfield.svg`, `/studio/icons/layout-editor/palette/text-input-layout.svg`, `/studio/icons/layout-editor/palette/textfield-multiline.svg`, `/studio/icons/layout-editor/palette/postal-address-textfield.svg`; new: `/expui/nodes/textArea.svg`, `/com/intellij/internal/inspector/icons/textArea.svg`; sister: actions/code/text-box
- [x] `actions/code/thread` <- `/rider/debugger/SingleThread.svg`, `/rider/expui/debugger/SingleThread.svg`; sister: actions/code/thread
- [x] `actions/code/threads` <- `/debugger/threads.svg`, `/rider/debugger/tasks.svg`, `/expui/debugger/threads.svg`, `/rider/expui/debugger/tasks.svg`; sister: actions/code/threads
- [x] `actions/code/variable` <- `/nodes/parameter.svg`, `/general/inlineVariables.svg`, `/resharper/PsiSymbols/Field.svg`, `/general/inlineVariablesHover.svg`, `/resharper/PsiSymbols/Variable.svg`, `/resharper/PsiSymbols/Parameter.svg`, `/resharper/expui/PsiSymbols/Variable.svg`, `/resharper/expui/PsiSymbols/Parameter.svg`, `/org/jetbrains/kotlin/idea/icons/field_value.svg`, `/org/jetbrains/kotlin/idea/icons/objectKotlin.svg`; new: `/nodes/newParameter.svg`, `/expui/nodes/parameter.svg`, `/expui/inline/variables.svg`, `/resharper/expui/PsiSymbols/Field.svg`, `/resharper/StructuralSearch/Argument.svg`, `/resharper/expui/StructuralSearch/Argument.svg`, `/org/jetbrains/kotlin/idea/icons/expui/fieldValue.svg`, `/org/jetbrains/kotlin/idea/icons/expui/objectKotlin.svg`; sister: actions/code/code-variable **[no 16]**
- [x] `actions/code/watch` <- `/debugger/watch.svg`, `/icons/tools/read.svg`, `/expui/debugger/watch.svg`; new: `/debugger/db_watch.svg`; sister: actions/code/watch
- [x] `actions/symbols/add` <- `/general/add.svg`, `/general/inlineAdd.svg`, `/general/inlineAddHover.svg`, `/studio/icons/common/add.svg`; new: `/expui/inline/inlineAdd.svg`; sister: actions/symbols/add
- [x] `actions/symbols/cancel` <- `/icons/reject.svg`, `/actions/cancel.svg`, `/plugins/disabled.svg`, `/actions/inlineDropFrame.svg`, `/runConfigurations/showIgnored.svg`, `/icons/status-bar-ignored.svg`, `/plugins/modifierDisabled.svg`; new: `/icons/statusDisabled.svg`, `/expui/run/showIgnored.svg`, `/icons/expui/statusDisabled.svg`; sister: actions/symbols/cancel **[no 16]**
- [x] `actions/symbols/commit` <- `/actions/commit.svg`, `/toolwindows/toolWindowCommit.svg`; sister: actions/symbols/approved **[no 16]**
- [x] `actions/symbols/create` <- `/resharper/Common/Create.svg`; sister: emblems/new **[no 16]**
- [x] `actions/symbols/error` <- `/general/error.svg`, `/ide/fatalError.svg`, `/general/errorDialog.svg`, `/ide/fatalError-read.svg`, `/general/balloonError.svg`, `/plugins/modifierInvalid.svg`, `/general/inspectionsError.svg`, `/general/notificationError.svg`, `/resharper/DpaCore/DpaFails.svg`, `/resharper/Debugger/EncError.svg`, `/runConfigurations/testError.svg`, `/toolwindows/toolWindowProblems.svg`, `/resharper/expui/DpaCore/DpaFails.svg`, `/resharper/UnitTesting/StatusFailed.svg`, `/toolwindows/toolWindowProblemsEmpty.svg`, `/resharper/SolutionAnalysis/FinishedErrors.svg`, `/resharper/expui/SolutionAnalysis/FinishedErrors.svg`, `/general/showError.svg`, `/studio/icons/common/error-inline.svg`, `/toolwindows/inspectionsErrorEmpty.svg`; new: `/icons/error.svg`, `/icons/newui/error.svg`, `/expui/status/error.svg`, `/expui/run/testError.svg`, `/runConfigurations/toolbarError.svg`, `/expui/general/errorDialog.svg`, `/expui/status/errorOutline.svg`, `/toolwindows/problems.svg`, `/expui/toolwindows/problems.svg`, `/expui/toolwindows/problems@20x20.svg`, `/expui/general/inspections/inspectionsError.svg`, `/resharper/expui/UnitTesting/StatusFailed.svg`, `/resharper/UnitTesting/StatusFailedPassive.svg`, `/resharper/expui/UnitTesting/StatusFailedPassive.svg`; sister: actions/symbols/error **[no 16]**
- [x] `actions/symbols/eye` <- `/actions/show.svg`, `/general/tbHidden.svg`, `/general/inspectionsEye.svg`, `/actions/toggleVisibility.svg`, `/studio/icons/common/visibility-inline.svg`; new: `/actions/showCode.svg`, `/expui/actions/toggleVisibility.svg`, `/expui/general/inspections/inspectionsEye.svg`; sister: actions/view/view-visible **[no 16]**
- [x] `actions/symbols/help` <- `/actions/help.svg`, `/general/contextHelp.svg`, `/general/questionDialog.svg`, `/resharper/Bulb/GhostBulb.svg`, `/studio/icons/common/help.svg`; new: `/expui/general/help.svg`, `/expui/general/questionMark.svg`, `/resharper/Common/QuestionMark.svg`, `/resharper/expui/Common/QuestionMark.svg`, `/expui/general/questionDialog.svg`, `/resharper/expui/Bulb/GhostBulb.svg`; sister: actions/symbols/help **[no 16]**
- [x] `actions/symbols/information` <- `/general/balloon.svg`, `/general/showInfos.svg`, `/general/information.svg`, `/general/notificationInfo.svg`, `/general/informationDialog.svg`, `/toolwindows/notifications.svg`, `/general/balloonInformation.svg`, `/toolwindow/messages.svg`; new: `/expui/general/balloon.svg`, `/expui/status/info.svg`, `/expui/general/informationDialog.svg`, `/expui/toolwindows/notifications.svg`, `/expui/toolwindows/notifications@20x20.svg`; sister: actions/symbols/information **[no 16]**
- [x] `actions/symbols/new-mark` <- `/actions/new.svg`; sister: emblems/new **[corner]** **[no 16]**
- [x] `actions/symbols/note` <- `/general/note.svg`; sister: emblems/info **[no 16]**
- [x] `actions/symbols/question` <- `/toolbar/unknown.svg`, `/expui/toolbar/unknown.svg`, `/resharper/Common/Question.svg`, `/expui/toolbar/unknown@20x20.svg`, `/toolbar/unknown@20x20.svg`; new: `/resharper/expui/Common/Question.svg`; sister: actions/symbols/question **[no 16]**
- [x] `actions/symbols/remove` <- `/vcs/remove.svg`, `/expui/vcs/remove.svg`, `/studio/icons/device-process-monitor/kill-process.svg`; sister: actions/edit/delete **[no 16]**
- [x] `actions/symbols/remove-inline` <- `/general/remove.svg`; new: `/toolbar/removeSlot.svg`, `/expui/general/remove.svg`, `/icons/removeDropDown.svg`, `/actions/RemoveMulticaret.svg`, `/icons/newui/removeDropDown.svg`; sister: actions/symbols/remove
- [x] `actions/symbols/warning` <- `/general/warning.svg`, `/general/showWarning.svg`, `/general/warningDialog.svg`, `/general/balloonWarning.svg`, `/general/balloonWarning12.svg`, `/resharper/Common/Warning.svg`, `/general/inspectionsWarning.svg`, `/general/notificationWarning.svg`, `/studio/icons/common/warning-inline.svg`; new: `/scope/problems.svg`, `/expui/status/warning.svg`, `/expui/status/warningOutline.svg`, `/expui/general/warningDialog.svg`, `/expui/general/inspections/inspectionsWarning.svg`; sister: actions/symbols/warning **[no 16]**

## R03: Bring from the sister: objects, places, edit

- [x] `objects/book` <- `/nodes/ppLib.svg`; sister: objects/book
- [x] `objects/chessboard` <- `/org/intellij/images/icons/expui/chessboard.svg`, `/org/intellij/images/icons/ToggleTransparencyChessboard.svg`, `/org/intellij/images/icons/chessboard.svg`; sister: actions/video/composite-track
- [x] `objects/clock` <- `/expui/fileTypes/scratch.svg`, `/resharper/UnitTesting/Time.svg`, `/rider/debugger/taskScheduled.svg`, `/resharper/expui/UnitTesting/Time.svg`, `/rider/expui/debugger/taskScheduled.svg`, `/fileTypes/scratch.svg`, `/studio/icons/layout-editor/palette/text-clock.svg`; new: `/actions/scratch.svg`; sister: objects/clock
- [x] `objects/compass` <- `/resharper/PsiFeaturesUnsorted/FuncZoneNavigate.svg`, `/studio/icons/shell/tool-windows/app-quality-insights.svg`; new: `/resharper/expui/PsiFeaturesUnsorted/FuncZoneNavigate.svg`; sister: objects/compass
- [x] `objects/database` <- `/icons/dbms.svg`, `/icons/database.svg`, `/resharper/DpaCore/Sql.svg`, `/expui/debugger/dbObject.svg`, `/icons/toolWindowDatabase.svg`, `/debugger/dbObject.svg`; new: `/icons/expui/database.svg`, `/icons/storages.svg`, `/icons/newui/storages.svg`, `/debugger/db_db_object.svg`, `/resharper/expui/DpaCore/Sql.svg`; sister: objects/database
- [x] `objects/key` <- `/icons/blueKey.svg`, `/icons/goldKey.svg`; new: `/nodes/securityRole.svg`, `/icons/expui/blueKey.svg`, `/icons/blueKeyTrigger.svg`, `/expui/nodes/securityRole.svg`, `/icons/expui/goldKey.svg`; sister: objects/key **[no 16]**
- [x] `objects/plugin` <- `/nodes/Module.svg`, `/nodes/plugin.svg`, `/nodes/pluginLogo.svg`, `/expui/nodes/module.svg`, `/plugins/pluginLogo.svg`, `/icons/devContainers.svg`, `/expui/nodes/module8x8.svg`, `/nodes/module.svg`, `/nodes/module8x8.svg`, `/icons/devContainers@64x64.svg`, `/studio/icons/shell/filetree/android-module.svg`; new: `/actions/moduleDirectory.svg`, `/expui/nodes/pluginLogo.svg`; sister: objects/plugin
- [x] `objects/script` <- `/fileTypes/manifest.svg`, `/org/jetbrains/kotlin/idea/icons/kotlin_script.svg`, `/org/jetbrains/kotlin/idea/icons/kotlin_gradle_script.svg`, `/icons/powershell_icon.svg`, `/studio/icons/shell/filetree/manifest-file.svg`; new: `/expui/fileTypes/manifest.svg`, `/org/jetbrains/kotlin/idea/icons/expui/kotlinScript.svg`, `/org/jetbrains/kotlin/idea/icons/expui/kotlinGradleScript.svg`; sister: objects/script
- [x] `objects/stopwatch` <- `/resharper/DpaCore/ToolWindowIcon.svg`, `/rider/toolwindows/toolWindowDotTrace.svg`, `/resharper/DotProfiler/ProfileTimeline.svg`, `/resharper/expui/DpaCore/ToolWindowIcon.svg`, `/resharper/expui/DotProfiler/ProfileTimeline.svg`, `/toolWindowDPA.svg`, `/toolWindowDotTrace.svg`, `/studio/icons/shell/toolbar/profiler.svg`, `/rider/toolwindows/toolWindowDotTrace@20x20.svg`, `/studio/icons/shell/toolbar/profiler-detailed.svg`, `/studio/illustrations/common/disconnect-profiler.svg`, `/studio/icons/shell/tool-windows/android-profiler.svg`, `/studio/icons/shell/toolbar/profiler-low-overhead.svg`; new: `/rider/expui/toolwindows/toolWindowDotTrace.svg`, `/rider/expui/toolwindows/toolWindowDotTrace@20x20.svg`; sister: actions/chronometer/chronometer **[no 16]**
- [x] `objects/tools` <- `/icons/toolbox.svg`, `/nodes/toolbox.svg`, `/general/externalTools.svg`, `/resharper/ProjectModel/SdkModule.svg`, `/icons/tools.svg`, `/icons/new-ui/tools.svg`, `/studio/icons/layout-editor/toolbar/android-api.svg`, `/studio/icons/layout-editor/properties/tools-attribute.svg`; new: `/expui/general/externalTools.svg`, `/toolwindows/toolWindowInternal.svg`, `/expui/toolwindows/toolWindowInternal.svg`, `/expui/toolwindows/toolWindowInternal@20x20.svg`, `/resharper/expui/ProjectModel/SdkModule.svg`; sister: objects/tools
- [x] `objects/update` <- `/ide/notification/ideUpdate.svg`, `/ide/notification/pluginUpdate.svg`, `/rider/runConfigurations/IISApplication.svg`, `/rider/expui/runConfigurations/IISApplication.svg`; new: `/expui/general/ideUpdate.svg`, `/expui/general/pluginUpdate.svg`; sister: apps/updates-2 **[no 16]**
- [x] `objects/wand` <- `/icons/air.svg`, `/icons/junie.svg`, `/icons/air@20x20.svg`, `/icons/junieGray.svg`, `/icons/claudeGray.svg`, `/icons/hub/toolbar.svg`, `/icons/aiAssistantColored.svg`, `/icons/previous/aiAssistant.svg`, `/icons/aiAssistantToolWindow.svg`, `/resharper/Common/AIMenus16Dark.svg`, `/icons/expui/previous/aiAssistant.svg`, `/icons/previous/aiAssistantColored.svg`, `/intui/icons/bot-toolwindow.svg`; new: `/icons/agentSetup/clients/air.svg`, `/resharper/Common/AIOptions16.svg`, `/icons/expui/aiAssistantToolWindow.svg`, `/icons/previous/aiAssistantToolWindow.svg`, `/icons/expui/previous/aiAssistantToolWindow.svg`, `/icons/expui/aiAssistantToolWindow@20x20.svg`, `/icons/expui/previous/aiAssistantToolWindow@20x20.svg`; sister: objects/wand
- [x] `places/desktop` <- `/nodes/desktop.svg`, `/expui/nodes/desktop.svg`; sister: places/desktop **[no 16]**
- [x] `places/document-folder` <- `/modules/sourceRoot.svg`, `/rider/fileTypes/folderDoc.svg`, `/rider/expui/fileTypes/folderDoc.svg`; sister: places/my-documents
- [x] `places/folder` <- `/nodes/folder.svg`, `/icons/objectGroup.svg`, `/expui/nodes/folder.svg`, `/expui/inline/browse.svg`, `/expui/nodes/sourceRoot.svg`, `/rider/fileTypes/folderGit.svg`, `/resharper/Ide/FolderOpened.svg`, `/resharper/ProjectModel/Folder.svg`, `/rider/expui/fileTypes/folderGit.svg`, `/resharper/ProjectModel/Directory.svg`, `/resharper/CodeCompletion/Abbreviation.svg`, `/resharper/ExternalSources/HeadersRoot.svg`, `/resharper/ProjectModel/SolutionFolder.svg`, `/resharper/AssemblyExplorer/FolderOpened.svg`, `/resharper/AssemblyExplorer/FolderReferencesOpened.svg`, `/inline/browse.svg`, `/nodes/sourceRoot.svg`, `/rider/nodes/folderSolution.svg`, `/rider/nodes/folderResources.svg`; new: `/nodes/keymapAnt.svg`, `/nodes/keymapOther.svg`, `/nodes/keymapTools.svg`, `/nodes/keymapEditor.svg`, `/nodes/keymapMainMenu.svg`, `/general/openDisk.svg`, `/general/openDiskHover.svg`, `/unityIcons/Explorer/FolderGit.svg`, `/expui/unityIcons/Explorer/FolderGit.svg`, `/resharper/expui/Ide/FolderOpened.svg`, `/resharper/expui/ProjectModel/Folder.svg`, `/resharper/expui/ProjectModel/Directory.svg`, `/rider/inspections/issueGroupFolder.svg`, `/rider/expui/inspections/issueGroupFolder.svg`, `/resharper/expui/AssemblyExplorer/FolderOpened.svg`, `/resharper/DotCover/CoverageTreeNodeSolutionFolder.svg`, `/resharper/AssemblyExplorer/FolderReferencesClosed.svg`; sister: places/folder-closed
- [x] `places/folder-android` <- `/resharper/ProjectModel/FolderAndroid.svg`, `/resharper/expui/ProjectModel/FolderAndroid.svg`; sister: places/folder-android
- [x] `places/folder-globe` <- `/resharper/ProjectModel/FolderWWWRootClosed.svg`, `/resharper/ProjectModel/FolderWWWRootOpened.svg`; new: `/resharper/expui/ProjectModel/FolderWWWRootClosed.svg`, `/resharper/expui/ProjectModel/FolderWWWRootOpened.svg`; sister: places/downloads
- [x] `places/folder-opened` <- `/icons/folders/folderOpened.svg`; sister: places/folder-opened
- [x] `places/folder-windows` <- `/resharper/ProjectModel/FolderWindows.svg`, `/resharper/expui/ProjectModel/FolderWindows.svg`; sister: places/folder-windows
- [x] `places/home` <- `/nodes/homeFolder.svg`, `/expui/nodes/homeFolder.svg`, `/studio/icons/emulator/toolbar/home.svg`; sister: places/home **[no 16]**
- [x] `places/library-folder` <- `/nodes/ppJdk.svg`, `/nodes/ppLibFolder.svg`, `/expui/nodes/libraryFolder.svg`, `/nodes/libraryFolder.svg`; new: `/expui/nodes/jdk.svg`; sister: places/library-folder **[no 16]**
- [x] `places/package-folder` <- `/resharper/AssemblyExplorer/NugetFolderClosed.svg`, `/resharper/expui/AssemblyExplorer/NugetFolderClosed.svg`; new: `/resharper/AssemblyExplorer/NugetFolderOpened.svg`, `/resharper/expui/AssemblyExplorer/NugetFolderOpened.svg`; sister: places/folder-flatpak
- [x] `places/resources-folder` <- `/modules/resourcesRoot.svg`, `/modules/testResourcesRoot.svg`, `/rider/nodes/FolderResources.svg`, `/resharper/AssemblyExplorer/FolderResourcesOpened.svg`, `/studio/icons/shell/tool-windows/visual-assets.svg`; new: `/expui/nodes/resourcesRoot.svg`, `/expui/nodes/testResourcesRoot.svg`, `/rider/expui/nodes/FolderResources.svg`, `/unityIcons/Explorer/FolderResources.svg`, `/expui/unityIcons/Explorer/FolderResources.svg`, `/resharper/AssemblyExplorer/FolderResourcesClosed.svg`; sister: places/my-pictures-2
- [x] `places/web-folder` <- `/nodes/webFolder.svg`, `/expui/nodes/webFolder.svg`; sister: places/downloads **[merge]** into places/folder-globe
- [x] `actions/edit/caret-add` <- `/actions/AddMulticaret.svg`; sister: actions/text/add-multicaret **[no 16]**
- [x] `actions/edit/clean` <- `/expui/actions/clearCash.svg`, `/resharper/AlteringFeatu/CodeCleanupOptionPage.svg`, `/resharper/expui/AlteringFeatu/CodeCleanupOptionPage.svg`, `/actions/clearCash.svg`; sister: actions/edit/clean **[no 16]**
- [x] `actions/edit/copy` <- `/actions/copy.svg`, `/expui/inline/copy.svg`, `/expui/general/copy.svg`, `/general/inlineCopy.svg`, `/general/inlineCopyHover.svg`, `/resharper/Common/Copy16x16.svg`, `/resharper/Options/CopySettings.svg`, `/inline/copy.svg`, `/general/copy.svg`; new: `/general/copyHovered.svg`, `/resharper/expui/Common/Copy16x16.svg`; sister: actions/edit/copy
- [x] `actions/edit/cut` <- `/actions/menu-cut.svg`; new: `/expui/general/cut.svg`; sister: actions/edit/cut
- [x] `actions/edit/delete` <- `/actions/gc.svg`, `/expui/general/delete.svg`, `/resharper/Common/Remove.svg`, `/rider/nuget/nugetRemove.svg`, `/general/delete.svg`, `/studio/icons/common/delete.svg`; new: `/icons/com/jetbrains/python/packaging/uninstall.svg`, `/resharper/expui/Common/Remove.svg`, `/rider/expui/nuget/nugetRemove.svg`, `/resharper/UnitTesting/DeleteTest.svg`, `/resharper/expui/UnitTesting/DeleteTest.svg`, `/resharper/LiveTemplates/DeleteLiveTemplate.svg`, `/resharper/expui/LiveTemplates/DeleteLiveTemplate.svg`; sister: places/trash-empty
- [x] `actions/edit/edit` <- `/actions/edit.svg`, `/general/inline_edit.svg`, `/resharper/Common/Edit.svg`, `/general/inline_edit_hovered.svg`; new: `/expui/inline/inlineEdit.svg`, `/resharper/expui/Common/Edit.svg`; sister: actions/draw/pencil
- [x] `actions/edit/filter` <- `/general/filter.svg`, `/expui/actions/filterdups.svg`, `/icons/sessionFiltersAndView.svg`, `/actions/filterdups.svg`, `/general/activeFilter.svg`, `/studio/icons/logcat/input/filter-history.svg`; new: `/expui/general/filter.svg`, `/toolbar/filterdups.svg`; sister: actions/edit/filter
- [x] `actions/edit/paste` <- `/actions/menu-paste.svg`; new: `/expui/general/paste.svg`; sister: actions/edit/paste
- [x] `actions/edit/redo` <- `/actions/redo.svg`, `/diff/arrowRight.svg`; new: `/expui/general/redo.svg`; sister: actions/edit/edit-redo **[no 16]**
- [x] `actions/edit/rename` <- `/actions/inlayRenameInComments.svg`; new: `/expui/codeInsight/inlayRenameInComments.svg`; sister: actions/edit/rename
- [x] `actions/edit/reset` <- `/diff/revert.svg`, `/general/reset.svg`, `/actions/rollback.svg`, `/resharper/Options/ResetLayer.svg`, `/actions/resetView.svg`; new: `/img/resetLesson.svg`, `/expui/vcs/revert.svg`, `/expui/general/reset.svg`, `/img/expui/resetLesson.svg`; sister: actions/edit/edit-reset **[no 16]**
- [x] `actions/edit/search` <- `/actions/find.svg`, `/actions/search.svg`, `/actions/replace.svg`, `/icons/tools/search.svg`, `/expui/actions/replace.svg`, `/toolwindows/toolWindowFind.svg`, `/resharper/SolutionAnalysis/FindSimilarIssues.svg`, `/studio/icons/layout-editor/palette/search-view.svg`; new: `/expui/general/search.svg`, `/expui/toolwindows/find.svg`, `/expui/general/search@20x20.svg`, `/expui/toolwindows/find@20x20.svg`, `/resharper/expui/SolutionAnalysis/FindSimilarIssues.svg`; sister: actions/edit/search **[no 16]**

## R04: Bring from the sister: edit, apps, file, emblems, navigation

- [x] `actions/edit/undo` <- `/actions/undo.svg`; new: `/expui/general/undo.svg`; sister: actions/edit/edit-undo **[no 16]**
- [x] `apps/application` <- `/fileTypes/uiForm.svg`, `/resharper/WinForms/WinForm.svg`, `/rider/designer/winforms-form.svg`, `/rider/general/genericAppIcon.svg`, `/runConfigurations/application.svg`, `/icons/expui/CMakeTargetExecutable.svg`, `/icons/CMakeTargetExecutable.svg`; new: `/expui/fileTypes/uiForm.svg`; sister: objects/window-xp
- [x] `apps/calculator` <- `/expui/run/evaluateExpression.svg`, `/run/evaluateExpression.svg`; sister: apps/calculator **[no 16]**
- [x] `apps/console` <- `/icons/ssh_16.svg`, `/icons/ssh_64.svg`, `/nodes/console.svg`, `/debugger/console.svg`, `/icons/consoleRun.svg`, `/icons/expui/console.svg`, `/icons/tools/terminal.svg`, `/icons/OpenTerminal_13x13.svg`, `/icons/ssh.svg`, `/icons/console.svg`, `/icons/fsharpConsole.png`; new: `/rider/terminal/terminal.svg`, `/icons/expui/toolwindow/terminal.svg`, `/icons/expui/toolwindow/terminal@20x20.svg`; sister: apps/console
- [x] `apps/dot-net` <- `/resharper/Common/DotNet.svg`, `/resharper/ProjectModel/DotNetCore.svg`, `/rider/components/EnvironmentDotNet.svg`, `/rider/runConfigurations/dotNetProject.svg`, `/rider/expui/components/EnvironmentDotNet.svg`; new: `/resharper/expui/ProjectModel/DotNetCore.svg`, `/rider/expui/runConfigurations/dotNetProject.svg`; sister: logos/dotnet-wordmark **[no 16]**
- [x] `apps/execute-program` <- `/rider/runConfigurations/launchSettings.svg`; new: `/rider/expui/runConfigurations/launchSettings.svg`; sister: actions/tools/run-dialog
- [x] `apps/learn` <- `/icons/skills.svg`, `/toolwindows/learn.svg`, `/expui/toolwindows/learn.svg`, `/img/featureTrainerToolWindow.svg`, `/icons/skills@32x32.svg`; new: `/actions/learn.svg`, `/icons/learn/learn.svg`, `/img/featureTrainer.svg`, `/expui/actions/learn.svg`, `/icons/expui/learn/learn.svg`, `/img/expui/toolwindow/learn.svg`, `/expui/toolwindows/learn@20x20.svg`, `/img/expui/toolwindow/learn@20x20.svg`; sister: objects/wizard **[no 16]**
- [x] `apps/remote-desktop` <- `/icons/mobile/remoteControl.svg`; sister: apps/remote-desktop **[no 16]**
- [x] `apps/services` <- `/expui/webReferences/openApi.svg`, `/toolwindows/toolWindowServices.svg`, `/webReferences/openApi.svg`; new: `/nodes/services.svg`, `/expui/nodes/services.svg`, `/expui/toolwindows/services.svg`, `/expui/toolwindows/services@20x20.svg`, `/icons/oas/openapi.svg`, `/icons/expui/openApi.svg`, `/webreferences/openapi.svg`; sister: apps/services **[no 16]**
- [x] `apps/visual-studio` <- `/toolbar/Xcode.svg`, `/icons/AzureDevOpsToolWindow.svg`, `/icons/main.svg`; new: `/icons/AzureDevOpsToolWindow@20x20.svg`; sister: apps/visual-studio **[no 16]**
- [x] `actions/file/add-file` <- `/actions/addFile.svg`, `/resharper/ServicesNavigation/UsageInstanceCreation.svg`, `/resharper/expui/ServicesNavigation/UsageInstanceCreation.svg`; new: `/expui/actions/addFile.svg`; sister: actions/file/filenew
- [x] `actions/file/add-list` <- `/actions/addList.svg`; new: `/expui/bookmarks/addBookmarksList.svg`; sister: actions/file/list-new **[no 16]**
- [x] `actions/file/diff` <- `/actions/diff.svg`; new: `/expui/vcs/diff.svg`; sister: actions/vcs/vcs-diff
- [x] `actions/file/document-analyze` <- `/resharper/PsiFeaturesUnsorted/FuncZoneAnalyze.svg`, `/resharper/expui/PsiFeaturesUnsorted/FuncZoneAnalyze.svg`; new: `/resharper/PsiFeaturesUnsorted/AnalyzeReferences.svg`, `/resharper/expui/PsiFeaturesUnsorted/AnalyzeReferences.svg`; sister: actions/file/file-search
- [x] `actions/file/document-edit` <- `/actions/editSource.svg`, `/gutter/javadocEdit.svg`, `/scope/changedFilesAll.svg`; new: `/expui/gutter/javadocEdit.svg`, `/expui/fileTypes/changedFiles.svg`; sister: actions/file/document-edit **[no 16]**
- [x] `actions/file/document-left` <- `/general/autoscrollToSource.svg`; new: `/expui/general/autoscrollToSource.svg`, `/tips/images/app.general.autoscrollToSource.svg`; sister: actions/code/scroll-to-source **[no 16]**
- [x] `actions/file/document-preview` <- `/actions/preview.svg`, `/actions/previewDetails.svg`, `/icons/expui/indentDetection.svg`, `/actions/showViewer.svg`, `/icons/indentDetection.svg`; new: `/expui/actions/preview.svg`, `/expui/general/previewVertically.svg`; sister: actions/file/document-preview
- [x] `actions/file/document-right` <- `/general/autoscrollFromSource.svg`; new: `/expui/general/autoscrollFromSource.svg`, `/tips/images/app.general.autoscrollFromSource.svg`; sister: actions/code/scroll-from-source **[no 16]**
- [x] `actions/file/edit-scheme` <- `/actions/editScheme.svg`; sister: actions/window/dialog-xml-editor
- [x] `actions/file/export` <- `/expui/general/export.svg`, `/icons/exportAsMarkdown.svg`, `/toolbarDecorator/export.svg`, `/resharper/Options/ExportLayer.svg`, `/resharper/ServicesNavigation/UsageRead.svg`, `/resharper/expui/ServicesNavigation/UsageRead.svg`, `/expui/export.svg`; new: `/resharper/expui/Options/ExportLayer.svg`; sister: actions/file/export-document
- [x] `actions/file/patch` <- `/vcs/patch.svg`, `/vcs/patch_file.svg`, `/expui/fileTypes/patch.svg`, `/fileTypes/patch.svg`; new: `/expui/vcs/patch.svg`; sister: actions/file/diff
- [x] `actions/file/print` <- `/general/print.svg`; new: `/expui/general/print.svg`; sister: devices/printer
- [x] `actions/file/store-document` <- `/icons/new/stash.svg`, `/vcs/shelveSilent.svg`; sister: actions/archive/archive-insert-directory
- [x] `emblems/abstract-modifier` <- `/resharper/PsiSymbols/ModifiersAbstract.svg`; new: `/resharper/expui/PsiSymbols/ModifiersAbstract.svg`; sister: actions/code/abstract **[corner]** **[no 16]**
- [x] `emblems/base-class` <- `/resharper/PsiSymbols/BaseClass.svg`; new: `/resharper/expui/PsiSymbols/BaseClass.svg`; sister: actions/code/base **[no 16]**
- [x] `emblems/checkmark` <- `/status/success.svg`, `/actions/checked.svg`, `/icons/markUnread.svg`, `/expui/status/success.svg`, `/general/inspectionsOK.svg`, `/actions/checked_selected.svg`, `/resharper/DpaCore/DpaSuccess.svg`, `/runConfigurations/showPassed.svg`, `/runConfigurations/testPassed.svg`, `/resharper/UnitTesting/StatusSuccess.svg`, `/resharper/SolutionAnalysis/FinishedNoErrors.svg`, `/com/intellij/ide/ui/laf/icons/intellij/checkmark.svg`, `/studio/icons/avd/status-decorator-online.svg`, `/studio/icons/shell/toolbar/apply-all-changes.svg`; new: `/img/checkmark.svg`, `/img/expui/checkmark.svg`, `/expui/run/showPassed.svg`, `/icons/newui/success.svg`, `/debugger/threadStates/idle.svg`, `/actions/setDefault.svg`, `/expui/actions/checked.svg`, `/resharper/expui/DpaCore/DpaSuccess.svg`, `/resharper/expui/UnitTesting/StatusSuccess.svg`, `/resharper/expui/SolutionAnalysis/FinishedNoErrors.svg`; sister: emblems/checkmark
- [x] `emblems/error-mark` <- `/runConfigurations/invalidConfigurationLayer.svg`, `/studio/icons/common/error-decorator.svg`; new: `/expui/runConfigurations/invalidConfigurationLayer.svg`; sister: actions/symbols/error **[corner]** **[no 16]**
- [x] `emblems/internal-mark` <- `/resharper/PsiSymbols/ModifiersInternal.svg`; new: `/resharper/expui/PsiSymbols/ModifiersInternal.svg`; sister: actions/code/internal **[corner]**
- [x] `emblems/pin-mark` <- `/nodes/finalMark.svg`; new: `/expui/nodes/finalMark.svg`, `/icons/nodes/readonlyMark.svg`, `/icons/expui/nodes/readonlyMark.svg`; sister: actions/tools/pin **[corner]** **[no 16]**
- [x] `emblems/private-modifier` <- `/resharper/PsiSymbols/ModifiersPrivate.svg`; new: `/resharper/expui/PsiSymbols/ModifiersPrivate.svg`; sister: actions/security/lock **[corner]**
- [x] `emblems/shortcut` <- `/nodes/symlink.svg`, `/expui/nodes/symlink.svg`; sister: emblems/shortcut **[corner]**
- [x] `emblems/static-mark` <- `/nodes/staticMark.svg`; new: `/expui/nodes/staticMark.svg`; sister: actions/code/static **[corner]**
- [x] `emblems/warning-mark` <- `/general/warningDecorator.svg`; sister: actions/symbols/warning **[corner]** **[no 16]**
- [x] `actions/navigation/collapse` <- `/expui/inline/collapse.svg`, `/expui/general/chevronUp.svg`, `/expui/general/chevronUpLarge.svg`, `/inline/collapse.svg`, `/general/chevronUp.svg`, `/general/chevronUpLarge.svg`; new: `/general/collapseComponent.svg`, `/general/collapseComponentHover.svg`, `/toolbar/collapse.svg`; sister: actions/navigation/collapse **[no 16]**
- [x] `actions/navigation/down-right` <- `/diff/arrowRightDown.svg`; sister: actions/navigation/down-right **[no 16]**

## R05: Bring from the sister: navigation, devices, folder, player, test, window

- [x] `actions/navigation/exit` <- `/actions/exit.svg`; new: `/expui/general/exit.svg`; sister: actions/navigation/exit **[no 16]**
- [x] `actions/navigation/expand` <- `/expui/inline/expand.svg`, `/actions/inlayDropTriangle.svg`, `/expui/general/chevronDown.svg`, `/expui/general/chevronDownLarge.svg`, `/inline/expand.svg`, `/general/chevronDown.svg`, `/general/chevronDownLarge.svg`; new: `/general/expandComponent.svg`, `/general/expandComponentHover.svg`, `/toolbar/expand.svg`; sister: actions/navigation/expand **[no 16]**
- [x] `actions/navigation/move-back` <- `/actions/back.svg`, `/expui/general/left.svg`, `/general/left.svg`, `/studio/icons/emulator/toolbar/back.svg`; new: `/chooser/left.svg`; sister: actions/navigation/go-previous
- [x] `actions/navigation/move-down` <- `/actions/moveDown.svg`, `/expui/general/down.svg`, `/actions/nextOccurence.svg`, `/resharper/Common/Down.svg`, `/general/down.svg`, `/general/nextOccurence.svg`; new: `/chooser/bottom.svg`, `/expui/general/moveDown.svg`, `/resharper/expui/Common/Down.svg`; sister: actions/navigation/go-down
- [x] `actions/navigation/move-forward` <- `/actions/forward.svg`, `/expui/general/right.svg`, `/general/right.svg`, `/icons/send_to_coding_agent.svg`; new: `/chooser/right.svg`; sister: actions/navigation/go-next
- [x] `actions/navigation/move-up` <- `/actions/moveUp.svg`, `/expui/general/up.svg`, `/resharper/Common/Up.svg`, `/actions/previousOccurence.svg`, `/general/up.svg`, `/general/previousOccurence.svg`; new: `/chooser/top.svg`, `/expui/general/moveUp.svg`, `/resharper/expui/Common/Up.svg`; sister: actions/navigation/go-up
- [x] `actions/navigation/scroll-sync` <- `/actions/synchronizeScrolling.svg`; new: `/expui/actions/synchronizeScrolling.svg`; sister: actions/window/synchronize-scrolling **[no 16]**
- [x] `devices/cellphone` <- `/rider/runConfigurations/xamarinApplePhone.svg`, `/studio/icons/device-explorer/physical-device-phone.svg`, `/studio/icons/layout-editor/toolbar/virtual-devices.svg`; new: `/rider/expui/runConfigurations/xamarinApplePhone.svg`; sister: devices/cellphone **[no 16]**
- [x] `devices/dram` <- `/actions/profileMemory.svg`, `/resharper/DpaCore/Loh.svg`, `/resharper/DpaCore/Soh.svg`, `/rider/debugger/memoryView.svg`, `/rider/expui/debugger/memoryView.svg`, `/icons/expui/customGdbRunConfiguration.svg`, `/resharper/MemoryView/ToolwindowMemoryView.svg`, `/icons/customGdbRunConfiguration.svg`; new: `/expui/actions/profileMemory.svg`, `/resharper/expui/DpaCore/Loh.svg`, `/resharper/expui/DpaCore/Soh.svg`, `/resharper/MemoryView/MemoryView.svg`, `/resharper/expui/MemoryView/MemoryView.svg`, `/icons/CustomGdbRunConfiguration.svg`, `/resharper/expui/MemoryView/ToolwindowMemoryView.svg`; sister: devices/dram **[no 16]**
- [x] `devices/hard-disk` <- `/icons/expui/volume.svg`, `/icons/volume.svg`, `/toolwindows/toolwindowFileSystem.svg`; sister: devices/hard-disk **[no 16]**
- [x] `devices/hardware` <- `/icons/dts.svg`, `/studio/icons/shell/toolbar/device-manager.svg`, `/studio/icons/shell/tool-windows/device-manager.svg`, `/studio/icons/shell/tool-windows/device-manager@20x20.svg`; sister: devices/hardware
- [x] `devices/microphone` <- `/icons/voiceInput.svg`, `/codeWithMe/cwmMicOn.svg`, `/expui/codeWithMe/cwmMicOn.svg`; sister: devices/microphone
- [x] `devices/mouse` <- `/general/mouse.svg`; sister: devices/mouse **[no 16]**
- [x] `devices/power-save` <- `/general/inspectionsPowerSaveMode.svg`; new: `/ide/powerSaveMode.svg`, `/expui/general/inspections/inspectionsPowerSaveMode.svg`; sister: preferences/preferences-system-power-management
- [x] `devices/server` <- `/scope/production.svg`, `/expui/webReferences/server.svg`, `/expui/nodes/mcpServerWidget.svg`, `/webReferences/server.svg`, `/nodes/mcpServerWidget.svg`; new: `/webreferences/server.svg`; sister: devices/server **[no 16]**
- [x] `devices/server-stopped` <- `/icons/expui/singleStoppedContainer.svg`, `/icons/singleStoppedContainer.svg`; new: `/icons/SingleStoppedContainer.svg`, `/icons/newui/singleStoppedContainer.svg`; sister: status/virtual-machine/state_shutoff **[no 16]**
- [x] `actions/folder/folder-move` <- `/resharper/Common/Move.svg`; new: `/resharper/Common/Right.svg`, `/resharper/expui/Common/Move.svg`, `/resharper/expui/Common/Right.svg`, `/resharper/DotTraceCore/DotTraceForward.svg`, `/resharper/expui/DotTraceCore/DotTraceForward.svg`; sister: actions/folder/move-file **[no 16]**
- [x] `actions/folder/folder-open` <- `/actions/menu-open.svg`, `/images/actions/menu-open.svg`; sister: actions/folder/folder-open-2
- [x] `actions/folder/folders` <- `/nodes/copyOfFolder.svg`; new: `/vcs/folders.svg`, `/expui/nodes/workspace.svg`, `/expui/nodes/copyOfFolder.svg`; sister: actions/folder/folders **[no 16]**
- [x] `actions/folder/import` <- `/expui/general/import.svg`, `/toolbarDecorator/import.svg`, `/resharper/Options/ImportLayer.svg`, `/resharper/ServicesNavigation/UsageWrite.svg`, `/resharper/expui/ServicesNavigation/UsageWrite.svg`, `/general/import.svg`, `/studio/icons/layout-editor/palette/include.svg`; new: `/resharper/expui/Options/ImportLayer.svg`; sister: actions/file/document-import
- [x] `actions/folder/new-folder` <- `/actions/newFolder.svg`, `/actions/generatedFolder.svg`, `/expui/nodes/generatedSource.svg`, `/modules/generatedSourceRoot.svg`, `/resharper/UnitTesting/NewSession.svg`, `/nodes/generatedSource.svg`; new: `/expui/actions/newFolder.svg`, `/expui/nodes/generated.svg`, `/expui/actions/generated.svg`, `/modules/generatedFolder.svg`, `/resharper/expui/UnitTesting/NewSession.svg`, `/resharper/AssemblyExplorer/AddFromNugetCache.svg`, `/resharper/expui/AssemblyExplorer/AddFromNugetCache.svg`; sister: actions/folder/folder-new
- [x] `actions/player/pause` <- `/actions/pause.svg`, `/expui/progress/pause.svg`, `/resharper/SolutionAnalysis/SolutionAnalysisPaused.svg`, `/resharper/expui/SolutionAnalysis/SolutionAnalysisPaused.svg`; new: `/expui/run/pause.svg`; sister: actions/player/pause
- [x] `actions/player/play-first` <- `/actions/play_first.svg`; new: `/icons/expui/playFirst.svg`, `/expui/actions/playFirst.svg`; sister: actions/player/skip-backwards
- [x] `actions/player/skip-forward` <- `/actions/play_last.svg`, `/studio/icons/profiler/toolbar/goto-live.svg`; new: `/icons/expui/playLast.svg`, `/expui/actions/playLast.svg`; sister: actions/player/skip-forward
- [x] `actions/player/start` <- `/actions/play_forward.svg`, `/expui/progress/resume.svg`, `/progress/resume.svg`; new: `/process/progressResume.svg`, `/process/progressResumeSmall.svg`, `/icons/expui/playForward.svg`, `/expui/actions/playForward.svg`; sister: actions/player/start
- [x] `actions/player/stop` <- `/expui/run/stop.svg`, `/actions/suspend.svg`, `/icons/stopButton.svg`, `/expui/progress/stop.svg`, `/resharper/DotProfiler/StopRecording.svg`, `/resharper/expui/DotProfiler/StopRecording.svg`, `/run/stop.svg`, `/icons/stop.svg`, `/progress/stop.svg`, `/studio/icons/avd/stop.svg`, `/studio/icons/profiler/toolbar/stop-session.svg`; new: `/icons/stopResource.svg`, `/process/stop.svg`, `/process/stopSmall.svg`, `/icons/stopGeneration.svg`; sister: actions/player/stop
- [x] `actions/test/coverage` <- `/toolwindows/documentation.svg`, `/expui/toolwindows/coverage.svg`, `/expui/toolwindows/coverage@20x20.svg`, `/resharper/DotCover/StatusBarNeutral.svg`, `/resharper/expui/DotCover/StatusBarNeutral.svg`, `/resharper/expui/DotCover/UnitTestingCover.svg`, `/toolwindows/coverage.svg`, `/toolwindows/coverage@20x20.svg`, `/resharper/UnitTestingCoverage/Cover.svg`, `/rider/toolWindows/toolWindowDotCover.svg`, `/rider/expui/toolWindows/toolWindowDotCover.svg`, `/rider/toolWindows/toolWindowDotCover@20x20.svg`, `/rider/expui/toolWindows/toolWindowDotCover@20x20.svg`; new: `/toolwindows/toolWindowCoverage.svg`, `/runConfigurations/trackCoverage.svg`, `/expui/runConfigurations/coverage.svg`, `/rider/toolwindows/toolWindowDotCover.svg`, `/rider/expui/toolwindows/toolWindowDotCover.svg`, `/rider/expui/toolwindows/toolWindowDotCover@20x20.svg`, `/resharper/DotCover/UnitTestingCover.svg`; sister: preferences/security
- [x] `actions/test/unit-test` <- `/scope/tests.svg`, `/icons/GoogleTest.svg`, `/resharper/UnitTesting/StatusAll.svg`, `/resharper/PsiSymbols/SymbolUnitTest.svg`, `/rider/toolwindows/toolWindowUnitTesting.svg`, `/resharper/UnitTesting/TestMethodToolWindow.svg`, `/rider/expui/toolwindows/toolWindowUnitTesting@20x20.svg`, `/rider/toolWindows/toolWindowUnitTesting.svg`, `/rider/toolwindows/toolWindowUnitTesting@20x20.svg`; new: `/runConfigurations/junit.svg`, `/expui/runConfigurations/junit.svg`, `/icons/expui/googleTest.svg`, `/resharper/expui/PsiSymbols/SymbolUnitTest.svg`, `/rider/expui/toolwindows/toolWindowUnitTesting.svg`, `/resharper/expui/UnitTesting/TestMethodToolWindow.svg`; sister: actions/code/unit-test
- [x] `actions/window/split-horizontally` <- `/actions/splitHorizontally.svg`; new: `/expui/general/splitHorizontally.svg`; sister: actions/window/view-right-new **[merge]** into actions/window/view-right-new
- [x] `actions/window/split-vertically` <- `/actions/splitVertically.svg`; new: `/expui/diff/sideBySide.svg`, `/expui/general/splitVertically.svg`; sister: actions/window/split-vertically
- [x] `actions/window/swap-panels` <- `/actions/changeView.svg`, `/actions/swapPanels.svg`; new: `/codeWithMe/cwmScreenOn.svg`, `/expui/actions/changeView.svg`, `/expui/codeWithMe/cwmScreenOn.svg`, `/expui/actions/swapPanels.svg`; sister: actions/window/swap-panels
- [x] `actions/window/view-list-tree` <- `/general/tree.svg`, `/expui/general/tree.svg`; sister: actions/window/view-list-tree
- [x] `actions/window/view-right-new` <- `/expui/general/previewHorizontally.svg`, `/general/previewHorizontally.svg`; new: `/actions/previewDetailsVertically.svg`; sister: actions/window/view-right-new
- [x] `actions/window/view-tree` <- `/actions/showAsTree.svg`; sister: actions/window/view-list-tree **[merge]** into actions/window/view-list-tree
- [x] `actions/window/window` <- `/actions/moveToWindow.svg`; sister: actions/window/window

## R06: Bring from the sister: window, refresh, network, tools, favourites, text, user, run, step, vcs, build, security, objects/chart

- [x] `actions/window/window-maximize` <- `/general/openInToolWindow.svg`, `/expui/actions/moveToWindow.svg`, `/expui/general/openInToolWindow.svg`, `/studio/icons/layout-editor/palette/view-switcher.svg`; sister: actions/window/window-maximize
- [x] `actions/window/window-minimize` <- `/general/hideToolWindow.svg`, `/actions/moveToBottomLeft.svg`, `/actions/moveToLeftBottom.svg`, `/expui/actions/moveToLeftBottom.svg`; new: `/expui/general/hide.svg`, `/expui/actions/moveToBottomLeft.svg`; sister: actions/window/window-minimize
- [x] `actions/refresh/refresh` <- `/actions/refresh.svg`, `/actions/forceRefresh.svg`, `/expui/general/refresh.svg`, `/general/inlineRefresh.svg`, `/toolwindows/settingSync.svg`, `/actions/buildLoadChanges.svg`, `/rider/debugger/hotReload.svg`, `/resharper/DpaCore/Refresh.svg`, `/general/inlineRefreshHover.svg`, `/expui/toolwindows/settingSync.svg`, `/rider/expui/debugger/hotReload.svg`, `/javaee/updateRunningApplication.svg`, `/expui/javaee/updateRunningApplication.svg`, `/general/refresh.svg`, `/studio/icons/layout-editor/toolbar/refresh.svg`; new: `/expui/actions/forceRefresh.svg`, `/unityIcons/actions/forceRefresh.svg`, `/expui/unityIcons/actions/forceRefresh.svg`, `/expui/unityIcons/actions/forceRefresh@20x20.svg`, `/expui/inline/refresh.svg`, `/expui/toolwindows/settingSync@20x20.svg`, `/expui/actions/buildLoadChanges.svg`, `/resharper/expui/DpaCore/Refresh.svg`; sister: actions/refresh/refresh-page
- [x] `actions/refresh/refresh-arrows` <- `/plugins/updated.svg`; sister: actions/refresh/refresh **[no 16]**
- [x] `actions/refresh/refresh-scheduled` <- `/actions/buildAutoReloadChanges.svg`; new: `/expui/actions/buildAutoReloadChanges.svg`; sister: actions/refresh/auto-reload **[no 16]**
- [x] `actions/network/connected` <- `/icons/connected.svg`, `/icons/toolWindowEndpoints.svg`; new: `/icons/endpointsAction.svg`, `/icons/expui/endpoints.svg`, `/icons/expui/endpoints@20x20.svg`; sister: network/connect-internet **[no 16]**
- [x] `actions/network/disconnect` <- `/actions/offlineMode.svg`, `/icons/killDataSourceProcess.svg`, `/icons/expui/killDataSourceProcess.svg`, `/icons/not_connected.svg`; new: `/expui/build/toggleOfflineMode.svg`; sister: network/disconnect-internet **[no 16]**
- [x] `actions/network/download` <- `/actions/download.svg`, `/plugins/downloads.svg`, `/rider/nuget/restore.svg`, `/studio/icons/layout-editor/extras/palette-download.svg`; new: `/expui/general/download.svg`, `/rider/expui/nuget/restore.svg`; sister: actions/network/edit-download
- [x] `actions/network/upload` <- `/vcs/push.svg`, `/expui/general/upload.svg`, `/icons/expui/pushImage.svg`, `/rider/actions/publish.svg`, `/rider/expui/actions/publish.svg`, `/general/upload.svg`, `/icons/pushImage.svg`; new: `/expui/vcs/push.svg`, `/expui/vcs/push@20x20.svg`, `/actions/upload.svg`, `/icons/PushImage.svg`; sister: actions/network/upload
- [x] `actions/tools/configure` <- `/general/gear.svg`, `/general/settings.svg`, `/actions/inlayGear.svg`, `/general/gearHover.svg`, `/general/gearPlain.svg`, `/ide/notification/gear.svg`, `/resharper/Options/Options.svg`, `/ide/notification/gearHover.svg`, `/resharper/Common/Behaivior.svg`, `/resharper/DpaCore/Thresholds.svg`, `/resharper/ExternalSources/Flags.svg`, `/studio/icons/gutter-icons/preview-settings.svg`, `/studio/icons/shell/tool-windows/attributes.svg`; new: `/expui/inline/inlineSettings.svg`, `/expui/codeInsight/inlaySettings.svg`, `/resharper/expui/Options/Options.svg`, `/resharper/expui/Common/Behaivior.svg`, `/resharper/expui/DpaCore/Thresholds.svg`; sister: actions/tools/configure **[no 16]**
- [x] `actions/tools/pin` <- `/general/pin_tab.svg`, `/expui/general/pin.svg`, `/expui/debugger/pinToTop/pinnedItem.svg`, `/rider/debugger/pinned_items_favorites.svg`, `/general/pin.svg`, `/debugger/pinToTop/pinnedItem.svg`; new: `/toolbar/pin.svg`, `/actions/pinTab.svg`, `/icons/pinToTop/pinnedItem.svg`; sister: actions/tools/pin **[no 16]**
- [x] `actions/favourites/favourites` <- `/nodes/bookmark.svg`, `/nodes/favorite.svg`, `/plugins/rating.svg`, `/gutter/bookmark.svg`, `/ide/feedbackRatingOn.svg`, `/expui/gutter/bookmark.svg`, `/ide/feedbackRatingFocusedOn.svg`, `/ide/feedbackRatingOnFocused.svg`, `/toolwindows/toolWindowBookmarks.svg`, `/icons/new/currentBranchFavoriteLabel.svg`, `/studio/icons/logcat/input/favorite-outline.svg`, `/studio/icons/layout-editor/palette/rating-bar.svg`; new: `/expui/bookmarks/bookmark.svg`, `/expui/nodes/star.svg`, `/expui/ide/feedbackRatingOn.svg`, `/icons/review/branchCurrent.svg`, `/icons/currentBranchFavoriteLabel.svg`, `/expui/toolwindows/bookmarks.svg`, `/expui/toolwindows/bookmarks@20x20.svg`, `/expui/ide/feedbackRatingFocusedOn.svg`; sister: actions/favourites/favourites
- [x] `actions/favourites/rating-off` <- `/ide/feedbackRating.svg`, `/ide/feedbackRatingFocused.svg`; new: `/expui/ide/feedbackRating.svg`, `/expui/ide/feedbackRatingFocused.svg`; sister: actions/favourites/unrated
- [x] `network/browser` <- `/nodes/ppWeb.svg`, `/resharper/DpaCore/Asp.svg`; new: `/expui/nodes/ppWeb.svg`, `/icons/expui/ppWeb.svg`, `/icons/newui/ppWeb.svg`, `/javaee/WebService.svg`, `/expui/javaee/webService.svg`, `/org/jetbrains/kotlin/idea/icons/wizard/ppWeb.svg`, `/org/jetbrains/kotlin/idea/icons/expui/wizard/ppWeb.svg`, `/resharper/expui/DpaCore/Asp.svg`; sister: network/browser **[no 16]**
- [x] `network/globe` <- `/general/web.svg`, `/actions/inlayGlobe.svg`, `/studio/icons/layout-editor/palette/map-view.svg`, `/studio/icons/layout-editor/toolbar/language.svg`; new: `/expui/toolwindows/web.svg`, `/toolwindows/webToolWindow.svg`, `/expui/toolwindows/web@20x20.svg`, `/expui/codeInsight/inlayGlobe.svg`, `/tips/images/app.actions.inlayGlobe.svg`; sister: network/globe-light **[no 16]**
- [x] `network/network` <- `/icons/network.svg`, `/icons/expui/network.svg`; new: `/icons/Network.svg`, `/icons/newui/network.svg`; sister: status/network/network-connected
- [x] `actions/text/add-to-dictionary` <- `/actions/addToDictionary.svg`, `/icons/newui/addToDictionary.svg`, `/resharper/AssemblyExplorer/AssemblyExplorerOpenFromGac.svg`, `/resharper/expui/AssemblyExplorer/AssemblyExplorerOpenFromGac.svg`; new: `/icons/spellcheck.svg`, `/expui/actions/addToDictionary.svg`; sister: actions/text/add-to-dictionary **[no 16]**
- [x] `actions/text/data-comment` <- `/resharper/PsiXml/XmlNode.svg`, `/resharper/PsiResx/ResxDataComment.svg`, `/resharper/PsiXaml/XamlPredefinedObjectElement.svg`; new: `/resharper/expui/PsiXml/XmlNode.svg`, `/resharper/expui/PsiXaml/XamlPredefinedObjectElement.svg`, `/resharper/expui/PsiResx/ResxDataComment.svg`; sister: actions/code/xml-node **[no 16]**
- [x] `actions/text/grammar-inspection` <- `/expui/general/inspections/inspectionsGrammar.svg`, `/general/inspections/inspectionsGrammar.svg`; new: `/icons/grammarError.svg`, `/general/inspectionsGrammar.svg`; sister: actions/text/grammar-inspection **[no 16]**
- [x] `actions/text/text-wrap` <- `/actions/toggleSoftWrap.svg`, `/expui/general/softWrap.svg`, `/general/softWrap.svg`; sister: actions/text/text-wrap
- [x] `actions/user/user` <- `/vcs/author.svg`, `/icons/agent.svg`, `/general/user.svg`, `/icons/review/defaultAvatar.svg`, `/resharper/ProjectModel/LayerSolutionPersonal.svg`, `/intui/icons/user-profile.svg`; new: `/icons/expui/user.svg`, `/icons/newui/user.svg`, `/expui/general/user.svg`, `/icons/expui/review/defaultAvatar.svg`, `/resharper/expui/ProjectModel/LayerSolutionPersonal.svg`; sister: actions/user/user **[no 16]**
- [x] `actions/user/users` <- `/codeWithMe/cwmAccess.svg`, `/codeWithMe/cwmLogoToolbar.svg`, `/resharper/ProjectModel/LayerSolutionShared.svg`; new: `/expui/codeWithMe/cwmAccess.svg`, `/expui/codeWithMe/cwmAccess@20x20.svg`, `/resharper/expui/ProjectModel/LayerSolutionShared.svg`; sister: actions/user/users **[no 16]**
- [x] `actions/run/run` <- `/actions/run_anything.svg`, `/actions/startDebugger.svg`, `/resharper/Common/Debug.svg`, `/toolwindows/toolWindowDebugger.svg`, `/resharper/RunMarkers/RunActions.svg`, `/runConfigurations/testState/run.svg`, `/resharper/UnitTesting/TestMethodRun.svg`, `/resharper/UnitTesting/TestFixtureRun.svg`, `/resharper/expui/RunMarkers/RunActions.svg`, `/resharper/expui/UnitTesting/TestMethodRun.svg`, `/gutter/run.svg`, `/icons/chat/send.svg`, `/general/startDebugger.svg`, `/icons/expui/chat/send.svg`; new: `/expui/run/debug.svg`, `/resharper/expui/Common/Debug.svg`, `/expui/toolwindows/debug.svg`, `/expui/toolwindows/debug@20x20.svg`, `/resharper/expui/UnitTesting/TestFixtureRun.svg`; sister: actions/code/run **[no 16]**
- [x] `actions/step/run-to-caret` <- `/actions/runToCursor.svg`, `/resharper/Debugger/RunToCursor.svg`; new: `/expui/run/runToCursor.svg`, `/rider/debugger/runToHere.svg`, `/rider/expui/debugger/runToHere.svg`; sister: actions/navigation/bbox-next
- [x] `actions/step/step-out` <- `/actions/stepOut.svg`; new: `/expui/run/stepOut.svg`; sister: actions/code/step-out **[no 16]**
- [x] `actions/step/step-over` <- `/actions/traceOver.svg`, `/expui/inline/newLine.svg`, `/actions/searchNewLine.svg`, `/actions/searchNewLineHover.svg`, `/inline/newLine.svg`; new: `/expui/run/stepOver.svg`; sister: actions/code/step-over
- [x] `actions/step/trace-into` <- `/actions/traceInto.svg`; new: `/expui/run/stepInto.svg`; sister: actions/code/step-into **[no 16]**
- [x] `actions/vcs/cherry-pick` <- `/icons/cherryPick.svg`; new: `/icons/new/cherryPick.svg`; sister: actions/code/cherry-pick **[no 16]**
- [x] `actions/vcs/fetch` <- `/vcs/fetch.svg`; new: `/expui/vcs/fetch.svg`, `/expui/vcs/fetch@20x20.svg`; sister: actions/code/fetch
- [x] `actions/vcs/merge` <- `/vcs/merge.svg`; new: `/expui/vcs/merge.svg`; sister: actions/code/merge-2
- [x] `actions/vcs/pull-request` <- `/org/jetbrains/plugins/github/pullRequestsToolWindow.svg`; new: `/icons/expui/pullRequests.svg`, `/org/jetbrains/plugins/github/pullRequestDraft.svg`, `/org/jetbrains/plugins/github/expui/pullRequests.svg`, `/org/jetbrains/plugins/github/expui/pullRequestDraft.svg`; sister: actions/code/pull-request
- [x] `actions/build/build` <- `/icons/gradle.svg`, `/actions/compile.svg`, `/icons/expui/gradle.svg`, `/icons/toolWindowGradle.svg`, `/icons/expui/gradle@20x20.svg`, `/rider/roslyn/RoslynStatus.svg`, `/toolwindows/toolWindowBuild.svg`, `/studio/icons/shell/tool-windows/build-variants.svg`; new: `/expui/build/build.svg`, `/expui/toolwindows/build.svg`, `/expui/toolwindows/build@20x20.svg`; sister: actions/code/build
- [x] `actions/security/lock` <- `/ide/readonly.svg`, `/resharper/Common/Lock.svg`; new: `/diff/lock.svg`, `/nodes/padlock.svg`, `/ultimate/lock.svg`, `/expui/ultimate/lock.svg`, `/expui/general/locked.svg`, `/expui/diff/disableEditing.svg`; sister: actions/security/lock
- [x] `actions/security/unlock` <- `/ide/readwrite.svg`; new: `/expui/general/unlocked.svg`; sister: actions/security/unlock
- [x] `objects/chart/line-chart` <- `/resharper/DpaCore/Monitoring.svg`, `/resharper/DpaCore/Monitoring@20x20.svg`, `/rider/toolwindows/toolWindowMonitoring.svg`; sister: actions/graphs/graph-line
- [x] `objects/chart/pie` <- `/resharper/DpaCore/MemoryAllocation.svg`, `/resharper/RiderDotMemorySvg/RiderDmIcon.svg`, `/rider/toolwindows/DotMemoryProfilingMonoTone.svg`, `/rider/expui/toolwindows/DotMemoryProfilingMonoTone.svg`, `/rider/expui/toolwindows/DotMemoryProfilingMonoTone@20x20.svg`, `/rider/toolwindows/DotMemoryProfilingMonoTone@20x20.svg`; new: `/resharper/expui/DpaCore/MemoryAllocation.svg`, `/resharper/expui/RiderDotMemorySvg/RiderDmIcon.svg`; sister: objects/pie-chart

## R07: Bring from the sister: tag, clock, draw, zoom, localization, selection, sort, objects/project, im, table, database, system, preferences, call, layout, save, tab, status/notification, menu, virtual-machine, mime, objects, navigation, devices

- [x] `actions/tag/tag` <- `/actions/annotate.svg`, `/icons/new/branchLabel.svg`, `/icons/currentBranchLabel.svg`, `/icons/new/currentBranchLabel.svg`, `/resharper/PsiResx/ResxMetadata.svg`, `/resharper/ExternalSources/MetadataTree.svg`, `/vcs/currentBranchLabel.svg`; new: `/icons/branchLabel.svg`; sister: actions/tag/tag
- [x] `actions/tag/tag-delete` <- `/actions/deleteTag.svg`, `/actions/deleteTagHover.svg`; sister: actions/tag/tag-delete **[no 16]**
- [x] `actions/clock/history` <- `/vcs/history.svg`, `/vcs/historyInline.svg`, `/expui/general/history.svg`, `/actions/searchWithHistory.svg`, `/expui/inline/searchHistory.svg`, `/general/history.svg`, `/inline/searchHistory.svg`, `/studio/icons/emulator/toolbar/snapshots.svg`; new: `/vcs/historyInlineHovered.svg`; sister: actions/clock/history
- [x] `actions/clock/recent` <- `/resharper/DotProfiler/TempStorage.svg`, `/resharper/expui/DotProfiler/TempStorage.svg`; sister: actions/file/document-recent **[no 16]**
- [x] `actions/draw/color-picker` <- `/ide/pipette.svg`, `/expui/image/colorPicker.svg`, `/resharper/DotTraceCore/UtrProfile.svg`, `/resharper/DotProfiler/ProfileSampling.svg`, `/image/colorPicker.svg`, `/resharper/Configurations/ProfileSampling.svg`; new: `/resharper/expui/DotTraceCore/UtrProfile.svg`, `/resharper/expui/DotProfiler/ProfileSampling.svg`; sister: actions/draw/color-picker
- [x] `actions/draw/grid` <- `/graph/grid.svg`, `/expui/image/grid.svg`, `/image/grid.svg`; sister: actions/draw/grid
- [x] `actions/zoom/zoom-in` <- `/graph/zoomIn.svg`, `/general/zoomIn.svg`, `/expui/image/zoomIn.svg`, `/image/zoomIn.svg`, `/general/zoomin.svg`; sister: actions/zoom/zoom-in **[no 16]**
- [x] `actions/zoom/zoom-original` <- `/graph/actualZoom.svg`, `/expui/image/actualZoom.svg`, `/image/actualZoom.svg`, `/studio/icons/common/reset-zoom.svg`; sister: actions/zoom/zoom-original **[no 16]**
- [x] `actions/zoom/zoom-out` <- `/graph/zoomOut.svg`, `/general/zoomOut.svg`, `/expui/image/zoomOut.svg`, `/image/zoomOut.svg`; sister: actions/zoom/zoom-out **[no 16]**
- [x] `actions/localization/character-set` <- `/general/language.svg`, `/expui/general/language.svg`, `/general/inspectionsTypos.svg`, `/resharper/Services118n/Localization.svg`; new: `/expui/general/inspections/inspectionsTypos.svg`, `/resharper/expui/Services118n/Localization.svg`; sister: actions/localization/character-set
- [x] `actions/selection/cursor` <- `/general/locate.svg`, `/studio/icons/layout-editor/toolbar/pan-tool.svg`; new: `/expui/general/locate.svg`; sister: actions/selection/arrow
- [x] `actions/selection/select-all` <- `/actions/selectall.svg`, `/studio/icons/layout-editor/palette/constraint-layout.svg`; new: `/expui/actions/selectAll.svg`; sister: actions/selection/select-all
- [x] `actions/selection/select-none` <- `/actions/unselectAll.svg`; new: `/actions/unselectall.svg`, `/expui/actions/unselectAll.svg`; sister: actions/selection/select-none
- [x] `actions/sort/sort` <- `/runConfigurations/sortbyDuration.svg`; new: `/expui/runConfigurations/sortByDuration.svg`; sister: actions/sort/sort
- [x] `actions/sort/sort-alphabetically` <- `/icons/IntelliSort.svg`, `/objectBrowser/sorted.svg`; new: `/icons/new/intelliSort.svg`, `/expui/objectBrowser/sortAlphabetically.svg`; sister: actions/sort/sort-2 **[no 16]**
- [x] `objects/project/cpp-project` <- `/resharper/ProjectModel/CppProject.svg`; new: `/resharper/expui/ProjectModel/CppProject.svg`; sister: mime/cpp-project-file **[no 16]**
- [x] `objects/project/database-project` <- `/resharper/ProjectModel/DatabaseProject.svg`; new: `/rider/TemplateDatabaseProject.svg`, `/rider/expui/TemplateDatabaseProject.svg`, `/resharper/expui/ProjectModel/DatabaseProject.svg`; sister: mime/database-project **[no 16]**
- [x] `actions/im/chat` <- `/icons/toolWindowChat.svg`, `/icons/expui/toolWindowChat.svg`, `/icons/chat/chatMode.svg`, `/icons/expui/chat/chatMode.svg`; new: `/icons/aiAssistant.svg`, `/icons/toolWindowChat@20x20.svg`, `/icons/expui/toolWindowChat@20x20.svg`; sister: actions/comment/comment **[no 16]**
- [x] `actions/table/table` <- `/icons/table.svg`, `/expui/nodes/dataTables.svg`, `/nodes/dataTables.svg`, `/studio/icons/layout-editor/palette/table-layout.svg`; new: `/nodes/DataTables.svg`, `/icons/expui/table.svg`; sister: actions/table/table
- [x] `actions/database/database-changes` <- `/icons/expui/databaseChanges.svg`, `/icons/databaseChanges.svg`; new: `/icons/toolwindowDatabaseChanges.svg`, `/icons/expui/databaseChanges@20x20.svg`; sister: actions/vcs/vcs-diff-cvs-cervisia
- [x] `actions/system/activities` <- `/icons/task.svg`, `/general/todoDefault.svg`, `/studio/icons/shell/filetree/activity.svg`; sister: actions/system/activities **[no 16]**
- [x] `preferences/localization` <- `/general/localizationSettings.svg`, `/general/localization.svg`; sister: preferences/localization **[no 16]**
- [x] `preferences/preferences` <- `/actions/properties.svg`; new: `/expui/actions/properties.svg`; sister: preferences/preferences **[no 16]**
- [x] `actions/call/call-start` <- `/codeWithMe/cwmEnableCall.svg`, `/expui/codeWithMe/cwmEnableCall.svg`; sister: actions/call/call-start **[no 16]**
- [x] `actions/layout/fit-content` <- `/general/fitContent.svg`; new: `/expui/image/fitContent.svg`; sister: actions/zoom/zoom-expand
- [x] `actions/save/save-all` <- `/actions/menu-saveall.svg`; new: `/expui/general/save.svg`; sister: actions/save/save-all **[no 16]**
- [x] `actions/tab/tab-new` <- `/actions/openNewTab.svg`; new: `/expui/general/openNewTab.svg`; sister: actions/tab/new-tab **[no 16]**
- [x] `status/notification/notification-new` <- `/toolwindows/notificationsNew.svg`, `/toolwindows/notificationsNewImportant.svg`; sister: actions/notification/notification-active **[no 16]**
- [x] `actions/menu/menu-more` <- `/actions/more.svg`, `/general/windowsMenu.svg`; sister: actions/menu/menu
- [x] `actions/virtual-machine/virtual-machines` <- `/icons/expui/docker.svg`, `/icons/docker.svg`, `/studio/icons/shell/tool-windows/emulator.svg`, `/studio/icons/shell/tool-windows/emulator@20x20.svg`; sister: apps/virtual-machine-manager **[no 16]**
- [x] `mime/font-file` <- `/studio/icons/shell/filetree/font-file.svg` **[other IDE]**; sister: mime/font-file-ttf
- [x] `objects/calendar` <- `/studio/icons/layout-editor/palette/calendar-view.svg` **[other IDE]**; sister: objects/calendar **[no 16]**
- [x] `actions/navigation/external-link` <- `/ide/externalLink.svg` **[other IDE]**; sister: actions/network/link
- [x] `devices/cpu` <- `/icons/chat/model/brain.svg` **[other IDE]**; sister: devices/cpu
- [x] `devices/keyboard` <- `/icons/chat/editMode.svg`, `/icons/expui/chat/editMode.svg` **[other IDE]**; sister: devices/keyboard **[no 16]**

## R08: Bring from the sister: devices, folder, window, favourites, network, draw, system, preferences, layout, tab, menu, alignment, map, shop, transform, video, view, status/audio

- [ ] `devices/peripherals` <- `/studio/icons/emulator/toolbar/hardware-input.svg` **[other IDE]**; sister: actions/window/dialog-input-devices
- [ ] `devices/virtual-cellphone` <- `/studio/icons/device-explorer/virtual-device-phone.svg` **[other IDE]**; sister: devices/virtual-cellphone **[no 16]**
- [ ] `actions/folder/folder-share` <- `/actions/share.svg` **[other IDE]**; sister: places/folder-publicshare
- [ ] `actions/window/view-right` <- `/studio/icons/layout-editor/palette/navigation-view.svg` **[other IDE]**; sister: actions/window/view-sidetree
- [ ] `actions/window/view-right-close` <- `/studio/icons/profiler/toolbar/collapse-session.svg` **[other IDE]**; sister: actions/window/view-right-close
- [ ] `actions/window/window-disabled` <- `/icons/chat/context/autoContextOff.svg` **[other IDE]**; sister: actions/window/window-blocked
- [ ] `actions/favourites/favourites-add` <- `/icons/Like.svg`, `/icons/expui/Like.svg` **[other IDE]**; sister: actions/favourites/favourites-add
- [ ] `actions/favourites/favourites-remove` <- `/icons/Dislike.svg`, `/icons/expui/Dislike.svg`, `/icons/DislikeSelected.svg`, `/icons/expui/DislikeSelected.svg` **[other IDE]**; sister: actions/favourites/favourites-remove
- [ ] `network/pair-wireless` <- `/studio/icons/avd/pair-over-wifi.svg` **[other IDE]**; sister: network/pair-wireless **[no 16]**
- [ ] `actions/draw/color-mode-invert-image` <- `/studio/icons/device-configuration/night-mode.svg` **[other IDE]**; sister: actions/draw/color-mode-invert-image
- [ ] `actions/draw/draw-path` <- `/studio/icons/layout-editor/toolbar/auto-connect.svg` **[other IDE]**; sister: actions/draw/draw-path
- [ ] `actions/system/shutdown` <- `/studio/icons/emulator/toolbar/power.svg` **[other IDE]**; sister: actions/system/system-shutdown **[no 16]**
- [ ] `preferences/sound` <- `/studio/icons/emulator/toolbar/volume-up.svg` **[other IDE]**; sister: devices/sound-h
- [ ] `actions/layout/checkbox` <- `/studio/icons/layout-editor/palette/switch.svg`, `/studio/icons/layout-editor/palette/check-box.svg` **[other IDE]**; sister: actions/gnumeric/gnumeric-object-checkbox
- [ ] `actions/layout/service-layout` <- `/studio/icons/layout-editor/palette/nav-host-fragment.svg`, `/studio/icons/layout-editor/palette/coordinator-layout.svg` **[other IDE]**; sister: apps/process-system **[no 16]**
- [ ] `actions/tab/tab` <- `/studio/icons/layout-editor/palette/tab-layout.svg` **[other IDE]**; sister: actions/tab/tab
- [ ] `actions/menu/dropdown` <- `/studio/icons/layout-editor/palette/spinner.svg` **[other IDE]**; sister: actions/menu/dropdown **[no 16]**
- [ ] `actions/alignment/align-horizontal-baseline` <- `/studio/icons/layout-editor/toolbar/barrier-horizontal.svg` **[other IDE]**; sister: actions/alignment/align-horizontal-baseline **[no 16]**
- [ ] `actions/alignment/align-horizontal-center` <- `/studio/icons/layout-editor/toolbar/center-horizontal.svg`, `/studio/icons/layout-editor/toolbar/center-horizontal-parent-constraint.svg` **[other IDE]**; sister: actions/alignment/align-horizontal-center **[no 16]**
- [ ] `actions/alignment/align-horizontal-left` <- `/studio/icons/layout-editor/toolbar/left-aligned.svg`, `/studio/icons/layout-editor/toolbar/constrain-to-start.svg`, `/studio/icons/layout-editor/toolbar/left-aligned-constraint.svg` **[other IDE]**; sister: actions/alignment/align-horizontal-left **[no 16]**
- [ ] `actions/alignment/align-horizontal-node` <- `/studio/icons/layout-editor/toolbar/pack-horizontal.svg`, `/studio/icons/layout-editor/toolbar/center-horizontal-constraint.svg` **[other IDE]**; sister: actions/alignment/align-horizontal-node **[no 16]**
- [ ] `actions/alignment/align-horizontal-right` <- `/studio/icons/layout-editor/toolbar/right-aligned.svg`, `/studio/icons/layout-editor/toolbar/constrain-to-end.svg` **[other IDE]**; sister: actions/alignment/align-horizontal-right **[no 16]**
- [ ] `actions/alignment/align-horizontal-right-out` <- `/studio/icons/layout-editor/toolbar/guideline-vertical.svg` **[other IDE]**; sister: actions/alignment/align-horizontal-right-out **[no 16]**
- [ ] `actions/alignment/align-horizontal-top-out` <- `/studio/icons/layout-editor/toolbar/guideline-horizontal.svg` **[other IDE]**; sister: actions/alignment/align-vertical-top-out **[no 16]**
- [ ] `actions/alignment/align-vertical-baseline` <- `/studio/icons/layout-editor/toolbar/barrier-vertical.svg`, `/studio/icons/layout-editor/toolbar/baseline-aligned-constraint.svg` **[other IDE]**; sister: actions/alignment/align-vertical-baseline **[no 16]**
- [ ] `actions/alignment/align-vertical-bottom` <- `/studio/icons/layout-editor/toolbar/constrain-to-bottom.svg` **[other IDE]**; sister: actions/alignment/align-vertical-bottom **[no 16]**
- [ ] `actions/alignment/align-vertical-center` <- `/studio/icons/layout-editor/toolbar/center-vertical-parent-constraint.svg` **[other IDE]**; sister: actions/alignment/align-vertical-center **[no 16]**
- [ ] `actions/alignment/align-vertical-node` <- `/studio/icons/layout-editor/toolbar/pack-vertical.svg`, `/studio/icons/layout-editor/toolbar/center-vertical-constraint.svg` **[other IDE]**; sister: actions/alignment/align-vertical-node **[no 16]**
- [ ] `actions/alignment/align-vertical-top` <- `/studio/icons/layout-editor/toolbar/constrain-to-top.svg` **[other IDE]**; sister: actions/alignment/align-vertical-top **[no 16]**
- [ ] `actions/map/coordinate` <- `/studio/icons/layout-editor/palette/constraint-set.svg`, `/studio/icons/layout-editor/toolbar/infer-constraints.svg` **[other IDE]**; sister: actions/draw/coordinate-axes **[no 16]**
- [ ] `actions/shop/cart` <- `/icons/chat/model/ruby.svg`, `/studio/icons/layout-editor/palette/ad-view.svg` **[other IDE]**; sister: actions/shop/cart
- [ ] `actions/transform/rotate-left` <- `/studio/icons/emulator/toolbar/rotate-left.svg` **[other IDE]**; sister: actions/draw/object-rotate-left
- [ ] `actions/transform/rotate-right` <- `/studio/icons/emulator/toolbar/rotate-right.svg`, `/studio/icons/layout-editor/toolbar/rotate-button.svg` **[other IDE]**; sister: actions/draw/object-rotate-right
- [ ] `actions/video/camera` <- `/studio/icons/common/screenshot.svg`, `/studio/icons/emulator/toolbar/screenshot.svg` **[other IDE]**; sister: devices/camera-photo **[no 16]**
- [ ] `actions/view/preview` <- `/icons/chat/model/image_grey.svg`, `/studio/icons/layout-editor/palette/image-view.svg`, `/studio/icons/layout-editor/palette/texture-view.svg`, `/studio/icons/layout-editor/toolbar/theme-button.svg` **[other IDE]**; sister: actions/view/preview
- [ ] `status/audio/sound-medium` <- `/studio/icons/emulator/toolbar/volume-down.svg` **[other IDE]**; sister: devices/sound-m

## N01: Design in the sister: code, mime

- [ ] `actions/code/add-interface` <- `/resharper/AssemblyExplorer/AssemblyAdd.svg`, `/resharper/expui/AssemblyExplorer/AssemblyAdd.svg`
- [ ] `actions/code/add-to-watch` <- `/debugger/addToWatch.svg`; new: `/expui/debugger/addToWatch.svg`
- [ ] `actions/code/analyze-dependency` <- `/actions/dependencyAnalyzer.svg`; new: `/expui/build/dependencyAnalyzer.svg`
- [ ] `actions/code/callee` <- `/resharper/CallHierarchy/CalledByArrow.svg`; new: `/resharper/expui/CallHierarchy/CalledByArrow.svg`
- [ ] `actions/code/caller` <- `/resharper/CallHierarchy/CalledArrow.svg`; new: `/resharper/expui/CallHierarchy/CalledArrow.svg`
- [ ] `actions/code/class-reference` <- `/resharper/ExternalSources/ClassReference.svg`
- [ ] `actions/code/configurable-project` <- `/rider/codeStyle/configurableProject.svg`, `/rider/expui/codeStyle/configurableProject.svg`
- [ ] `actions/code/destructor` <- `/resharper/PsiCSharp/CSharpDestructor.svg`, `/resharper/expui/PsiCSharp/CSharpDestructor.svg`
- [ ] `actions/code/external-function` <- `/rider/debugger/frameExternal.svg`, `/rider/expui/debugger/frameExternal.svg`
- [ ] `actions/code/function-reference` <- `/resharper/ExternalSources/MethodReference.svg`
- [ ] `actions/code/generate-code` <- `/resharper/PsiFeaturesUnsorted/FuncZoneGenerate.svg`; new: `/resharper/expui/PsiFeaturesUnsorted/FuncZoneGenerate.svg`
- [ ] `actions/code/generated-property` <- `/resharper/Ide/AutogeneratedProperty.svg`; new: `/resharper/FileLayout/AutogeneratedProperty.svg`
- [ ] `actions/code/interface-error` <- `/resharper/AssemblyExplorer/AssemblyReferenceBroken.svg`
- [ ] `actions/code/interface-implement` <- `/resharper/PsiServices/Implements.svg`; new: `/resharper/expui/PsiServices/Implements.svg`
- [ ] `actions/code/interface-implemented` <- `/resharper/PsiServices/HasImplementations.svg`; new: `/resharper/expui/PsiServices/HasImplementations.svg`
- [ ] `actions/code/interface-lollipop` <- `/resharper/PsiSymbols/Interface.svg`; new: `/resharper/expui/PsiSymbols/Interface.svg`, `/resharper/DotCover/CoverageTreeNodeInterface.svg`, `/resharper/expui/DotCover/CoverageTreeNodeInterface.svg`
- [ ] `actions/code/macro` <- `/resharper/PsiSymbols/Macro.svg`; new: `/resharper/expui/PsiSymbols/Macro.svg`
- [ ] `actions/code/number` <- `/debugger/evaluationResult.svg`, `/expui/debugger/evaluationResult.svg`, `/resharper/ExternalSources/Integer.svg`
- [ ] `actions/code/override` <- `/resharper/PsiServices/HasOverrides.svg`; new: `/resharper/expui/PsiServices/HasOverrides.svg`
- [ ] `actions/code/overrides` <- `/resharper/PsiServices/Overrides.svg`, `/resharper/PsiServices/OverridesAndImplements.svg`; new: `/resharper/expui/PsiServices/Overrides.svg`, `/resharper/expui/PsiServices/OverridesAndImplements.svg`
- [ ] `actions/code/property` <- `/resharper/PsiSymbols/Property.svg`; new: `/resharper/expui/PsiSymbols/Property.svg`
- [ ] `actions/code/read-property` <- `/actions/showReadAccess.svg`, `/expui/actions/showReadAccess.svg`; new: `/nodes/read-access.svg`
- [ ] `actions/code/rect-brackets` <- `/resharper/ExternalSources/Attrib.svg`; new: `/resharper/expui/ExternalSources/Attrib.svg`
- [ ] `actions/code/refactor` <- `/actions/reformatCode.svg`, `/resharper/PsiFeaturesUnsorted/FuncZoneRefactoring.svg`, `/studio/icons/shell/toolbar/apply-code-swap.svg`; new: `/expui/actions/reformatCode.svg`, `/icons/RefactorThis(RiderDay).svg`, `/rider/actions/refactoringBulb.svg`, `/resharper/Refactorings/RefactorThis.svg`, `/rider/expui/actions/refactoringBulb.svg`, `/resharper/expui/Refactorings/RefactorThis.svg`, `/resharper/expui/PsiFeaturesUnsorted/FuncZoneRefactoring.svg`
- [ ] `actions/code/solution-filter` <- `/rider/fileTypes/solutionFiltered.svg`, `/rider/expui/fileTypes/solutionFiltered.svg`
- [ ] `actions/code/thread-active` <- `/debugger/threadCurrent.svg`; new: `/expui/debugger/threadCurrent.svg`
- [ ] `actions/code/thread-suspended` <- `/debugger/threadSuspended.svg`
- [ ] `actions/code/variable-view` <- `/toolwindows/toolWindowVariableView.svg`, `/expui/toolwindows/toolWindowVariableView.svg`; new: `/expui/toolwindows/toolWindowVariableView@20x20.svg`
- [ ] `actions/code/watch-class` <- `/debugger/classLevelWatch.svg`; new: `/expui/debugger/classLevelWatch.svg`
- [ ] `actions/code/write-property` <- `/actions/showWriteAccess.svg`, `/expui/actions/showWriteAccess.svg`; new: `/nodes/write-access.svg`
- [ ] `mime/class-file` <- `/resharper/ServicesNavigation/UsageStaticClassMemberAccess.svg`, `/resharper/expui/ServicesNavigation/UsageStaticClassMemberAccess.svg`
- [ ] `mime/cmake-file` <- `/icons/CMake.svg`; new: `/icons/expui/CMake.svg`
- [ ] `mime/cpp` <- `/icons/fileTypes/cpp.svg`, `/rider/fileTypes/cpp.svg`, `/icons/codeAssistantStruct.svg`, `/icons/expui/fileTypes/cpp.svg`, `/rider/expui/fileTypes/cpp.svg`, `/resharper/PsiSymbols/CppSource.svg`, `/icons/expui/codeAssistantStruct.svg`; new: `/icons/nodes/struct.svg`, `/icons/expui/nodes/struct.svg`, `/expui/fileTypes/cpp.svg`, `/icons/cppLanguages/cpp.svg`, `/icons/cppLanguages/expui/cpp.svg`, `/resharper/expui/PsiSymbols/CppSource.svg`
- [ ] `mime/data-flow` <- `/expui/toolwindows/dataflow.svg`, `/toolwindows/dataflow.svg`; new: `/images/expui/transfer.svg`, `/images/transferToolWindow.svg`, `/toolwindows/toolWindowAnalyzeDataflow.svg`, `/images/expui/transfer@20x20.svg`, `/expui/toolwindows/dataflow@20x20.svg`

## N02: Design in the sister: mime, navigation, run, places

- [ ] `mime/data-schema` <- `/nodes/dataSchema.svg`; new: `/expui/nodes/dataSchema.svg`
- [ ] `mime/ignore-file` <- `/vcs/ignore_file.svg`; new: `/expui/fileTypes/ignored.svg`
- [ ] `mime/java-file` <- `/fileTypes/java.svg`; new: `/expui/fileTypes/java.svg`, `/fileTypes/javaOutsideSource.svg`
- [ ] `mime/kotlin-file` <- `/org/jetbrains/kotlin/idea/icons/kotlin_file.svg`, `/org/jetbrains/kotlin/idea/icons/expui/kotlin.svg`
- [ ] `mime/missing-file` <- `/resharper/ProjectModel/MissingFile.svg`
- [ ] `mime/properties-file` <- `/resharper/ProjectModel/ProjectPropertiesFile.svg`; new: `/resharper/expui/ProjectModel/ProjectPropertiesFile.svg`
- [ ] `mime/target-file` <- `/resharper/ProjectModel/ProjectTargetFile.svg`; new: `/resharper/expui/ProjectModel/ProjectTargetFile.svg`
- [ ] `actions/navigation/arrow-down` <- `/actions/findAndShowNextMatches.svg`, `/actions/findAndShowNextMatchesSmall.svg`
- [ ] `actions/navigation/arrow-up` <- `/actions/findAndShowPrevMatches.svg`, `/actions/findAndShowPrevMatchesSmall.svg`
- [ ] `actions/navigation/expand-left` <- `/expui/general/chevronLeft.svg`, `/general/chevronLeft.svg`
- [ ] `actions/navigation/expand-right` <- `/expui/general/chevronRight.svg`, `/general/chevronRight.svg`
- [ ] `actions/navigation/hierarchy` <- `/expui/toolwindows/hierarchy.svg`, `/resharper/Services/Subtypes.svg`, `/resharper/Services/Supertypes.svg`, `/expui/toolwindows/hierarchy@20x20.svg`, `/resharper/expui/Services/Subtypes.svg`, `/resharper/expui/Services/Supertypes.svg`, `/resharper/FeaturesEnvironment/TypeLayoutAlt.svg`, `/resharper/expui/FeaturesEnvironment/TypeLayoutAlt.svg`, `/toolwindows/hierarchy.svg`, `/toolwindows/hierarchy@20x20.svg`; new: `/toolwindows/toolWindowHierarchy.svg`
- [ ] `actions/navigation/scroll-down` <- `/expui/general/scrollDown.svg`, `/resharper/DpaCore/ScrollDown.svg`, `/runConfigurations/scroll_down.svg`, `/general/scrollDown.svg`; new: `/resharper/expui/DpaCore/ScrollDown.svg`
- [ ] `actions/navigation/scroll-middle` <- `/resharper/DpaCore/ScrollMiddle.svg`; new: `/resharper/expui/DpaCore/ScrollMiddle.svg`
- [ ] `actions/navigation/scroll-up` <- `/resharper/DpaCore/ScrollUp.svg`; new: `/resharper/expui/DpaCore/ScrollUp.svg`
- [ ] `actions/navigation/tree-collapse` <- `/actions/arrowCollapse.svg`, `/ide/notification/collapse.svg`, `/ide/notification/collapseHover.svg`, `/ide/collapse.svg`, `/ide/collapseHover.svg`
- [ ] `actions/navigation/tree-collapse-all` <- `/actions/collapseall.svg`; new: `/expui/general/collapseAll.svg`
- [ ] `actions/navigation/tree-expand` <- `/actions/arrowExpand.svg`, `/ide/notification/expand.svg`, `/ide/notification/expandHover.svg`, `/ide/expand.svg`, `/ide/expandHover.svg`
- [ ] `actions/navigation/tree-expand-all` <- `/actions/expandall.svg`; new: `/expui/general/expandAll.svg`
- [ ] `actions/run/execute` <- `/actions/execute.svg`, `/expui/gutter/run.svg`, `/toolwindows/toolWindowRun.svg`, `/studio/icons/avd/run.svg`; new: `/expui/run/run.svg`, `/debugger/executeCurrentStatement.svg`, `/expui/debugger/executeCurrentStatement.svg`, `/expui/toolwindows/run.svg`, `/expui/toolwindows/run@20x20.svg`
- [ ] `actions/run/rerun` <- `/expui/run/rerun.svg`, `/expui/run/restartDebug.svg`, `/resharper/UnitTesting/Rerun.svg`, `/resharper/DotCover/UnitTestingAppendToContinuousTestingSession.svg`, `/resharper/expui/DotCover/UnitTestingAppendToContinuousTestingSession.svg`, `/run/rerun.svg`, `/run/restartDebug.svg`; new: `/actions/rerun.svg`, `/icons/restartResourceWithoutDebugger.svg`, `/actions/restartDebugger.svg`, `/icons/restartResourceWithDebugger.svg`
- [ ] `actions/run/run-all` <- `/actions/runAll.svg`, `/expui/general/runAnything.svg`, `/runConfigurations/testState/run_run.svg`, `/general/runAnything.svg`; new: `/expui/actions/runAll.svg`, `/tips/images/app.actions.runAll.svg`, `/expui/gutter/rerun.svg`
- [ ] `actions/run/run-error` <- `/resharper/UnitTesting/RunBrokenError.svg`, `/resharper/expui/UnitTesting/RunBrokenError.svg`
- [ ] `actions/run/run-multiple` <- `/rider/runConfigurations/multiRun.svg`, `/rider/expui/runConfigurations/multiRun.svg`; new: `/runConfigurations/multiLaunch.svg`, `/expui/runConfigurations/multiLaunch.svg`
- [ ] `actions/run/run-with-coverage` <- `/general/runWithCoverage.svg`; new: `/expui/run/runWithCoverage.svg`
- [ ] `places/assembly-folder` <- `/resharper/ProjectModel/Assemblies.svg`; new: `/resharper/expui/ProjectModel/Assemblies.svg`
- [ ] `places/config-folder` <- `/nodes/configFolder.svg`
- [ ] `places/folder-apple` <- `/resharper/ProjectModel/FolderIos.svg`, `/resharper/expui/ProjectModel/FolderIos.svg`, `/resharper/ProjectModel/FolderMacCatalyst.svg`, `/resharper/expui/ProjectModel/FolderMacCatalyst.svg`
- [ ] `places/folder-excluded` <- `/modules/excludeRoot.svg`; new: `/expui/nodes/excludeRoot.svg`
- [ ] `places/folder-favourites` <- `/nodes/bookmarkGroup.svg`; new: `/expui/bookmarks/bookmarksList.svg`
- [ ] `places/framework-folder` <- `/resharper/ProjectModel/FrameworkFolder.svg`; new: `/resharper/expui/ProjectModel/FrameworkFolder.svg`
- [ ] `places/missing-folder` <- `/resharper/ProjectModel/MissingFolder.svg`; new: `/resharper/expui/ProjectModel/MissingFolder.svg`
- [ ] `places/project-folder` <- `/nodes/ideaProject.svg`, `/actions/projectDirectory.svg`, `/rider/nodes/FolderSolution.svg`, `/expui/actions/projectDirectory.svg`, `/resharper/ProjectModel/Projects.svg`, `/rider/expui/nodes/FolderSolution.svg`; new: `/expui/nodes/ideaProject.svg`, `/nodes/enterpriseProject.svg`, `/resharper/expui/ProjectModel/Projects.svg`
- [ ] `places/server-folder` <- `/icons/serverObjectsGroup.svg`; new: `/icons/serverObjGroup.svg`, `/icons/expui/serverObjectsGroup.svg`
- [ ] `places/service-folder` <- `/expui/build/taskGroup.svg`, `/build/taskGroup.svg`

## N03: Design in the sister: places, debug, objects, window, objects/project

- [ ] `places/test-folder` <- `/modules/testRoot.svg`; new: `/expui/nodes/testRoot.svg`
- [ ] `places/tools-folder` <- `/resharper/ProjectModel/SDKs.svg`; new: `/resharper/expui/ProjectModel/SDKs.svg`
- [ ] `actions/debug/attach-to-process` <- `/debugger/attachToProcess.svg`, `/expui/run/attachToProcess.svg`, `/unityIcons/actions/attachToUnityProcess.svg`, `/expui/unityIcons/actions/attachToUnityProcess.svg`, `/run/attachToProcess.svg`, `/studio/icons/shell/toolbar/attach-debugger.svg`; new: `/expui/unityIcons/actions/attachToUnityProcess@20x20.svg`
- [ ] `actions/debug/breakpoint` <- `/debugger/db_set_breakpoint.svg`, `/expui/breakpoints/breakpoint.svg`, `/breakpoints/breakpoint.svg`, `/studio/icons/layout-editor/palette/placeholder.svg`
- [ ] `actions/debug/breakpoint-disabled` <- `/debugger/db_disabled_breakpoint.svg`; new: `/expui/breakpoints/breakpointDisabled.svg`
- [ ] `actions/debug/breakpoint-verified` <- `/debugger/db_verified_breakpoint.svg`, `/rider/debugger/evaluateWithBreakpoints.svg`, `/rider/expui/debugger/evaluateWithBreakpoints.svg`; new: `/expui/breakpoints/breakpointValid.svg`
- [ ] `actions/debug/breakpoints-mute` <- `/debugger/muteBreakpoints.svg`; new: `/expui/run/muteBreakpoints.svg`
- [ ] `actions/debug/breakpoints-view` <- `/debugger/viewBreakpoints.svg`; new: `/expui/run/viewBreakpoints.svg`
- [ ] `actions/debug/detach` <- `/rider/debugger/detach.svg`; new: `/icons/expui/detach.svg`, `/rider/expui/debugger/detach.svg`
- [ ] `actions/debug/evaluate-expression` <- `/debugger/evaluateExpression.svg`
- [ ] `actions/debug/parallel-stacks` <- `/rider/debugger/parallelStacks.svg`; new: `/rider/expui/debugger/parallelStacks.svg`
- [ ] `actions/debug/set-next-statement` <- `/resharper/Debugger/SetNextStatement.svg`; new: `/resharper/expui/Debugger/SetNextStatement.svg`
- [ ] `actions/debug/show-current-frame` <- `/debugger/showCurrentFrame.svg`; new: `/expui/run/showCurrentFrame.svg`
- [ ] `actions/debug/stack-trace` <- `/rider/toolwindows/toolWindowStacktrace.svg`, `/rider/expui/toolwindows/toolWindowStacktrace.svg`; new: `/rider/expui/toolwindows/toolWindowStacktrace@20x20.svg`
- [ ] `objects/assembly` <- `/resharper/ProjectModel/Assembly.svg`, `/resharper/ProjectModel/DependentProject.svg`; new: `/resharper/expui/ProjectModel/Assembly.svg`, `/resharper/expui/ProjectModel/DependentProject.svg`
- [ ] `objects/assembly-reference` <- `/resharper/ProjectModel/AssemblyReference.svg`; new: `/resharper/expui/ProjectModel/AssemblyReference.svg`
- [ ] `objects/framework-reference` <- `/resharper/ProjectModel/FrameworkRef.svg`; new: `/resharper/expui/ProjectModel/FrameworkRef.svg`
- [ ] `objects/framework-reference-issue` <- `/resharper/ProjectModel/FrameworkRefIssue.svg`; new: `/resharper/expui/ProjectModel/FrameworkRefIssue.svg`
- [ ] `objects/framework-reference-lock` <- `/resharper/ProjectModel/FrameworkRefLock.svg`; new: `/resharper/expui/ProjectModel/FrameworkRefLock.svg`
- [ ] `objects/package-upgrade` <- `/rider/nuget/upgrade.svg`; new: `/rider/expui/nuget/upgrade.svg`, `/rider/nuget/upgradeAvailable.svg`, `/rider/expui/nuget/upgradeAvailable.svg`
- [ ] `objects/plugin-jetbrains` <- `/nodes/pluginJB.svg`; new: `/expui/nodes/pluginJB.svg`
- [ ] `objects/plugin-module` <- `/nodes/ideaModule.svg`; new: `/expui/fileTypes/ideaModule.svg`
- [ ] `objects/plugin-not-installed` <- `/nodes/pluginnotinstalled.svg`
- [ ] `objects/plugin-obsolete` <- `/nodes/pluginobsolete.svg`, `/plugins/pluginLogoDisabled.svg`; new: `/expui/nodes/pluginLogoDisabled.svg`
- [ ] `objects/plugin-restart` <- `/nodes/pluginRestart.svg`
- [ ] `objects/remove-package` <- `/expui/actions/undeploy.svg`, `/actions/undeploy.svg`; new: `/nodes/undeploy.svg`
- [ ] `actions/window/code-window` <- `/actions/showImportStatements.svg`, `/expui/actions/showImportStatements.svg`
- [ ] `actions/window/object-explorer` <- `/rider/toolwindows/toolWindowAssemblyExplorer.svg`, `/rider/expui/toolwindows/toolWindowAssemblyExplorer.svg`, `/rider/expui/toolwindows/toolWindowAssemblyExplorer@20x20.svg`, `/rider/toolwindows/toolWindowAssemblyExplorer@20x20.svg`
- [ ] `actions/window/restore-layout` <- `/debugger/restoreLayout.svg`; new: `/graph/layout.svg`, `/general/layout.svg`, `/icons/erDiagram.svg`, `/expui/general/layout.svg`, `/expui/general/related.svg`, `/icons/newui/erDiagram.svg`, `/expui/graph/graphLayout.svg`, `/rider/toolwindows/toolwindowProjectDiagram.svg`, `/resharper/Diagramming/DiagramProjectDependency.svg`, `/rider/expui/toolwindows/toolwindowProjectDiagram.svg`, `/resharper/expui/Diagramming/DiagramProjectDependency.svg`, `/rider/expui/toolwindows/toolwindowProjectDiagram@20x20.svg`
- [ ] `actions/window/window-bottom-right` <- `/actions/moveToBottomRight.svg`, `/expui/actions/moveToBottomRight.svg`
- [ ] `actions/window/window-right-bottom` <- `/actions/moveToRightBottom.svg`, `/expui/actions/moveToRightBottom.svg`
- [ ] `actions/window/window-right-top` <- `/actions/moveToRightTop.svg`, `/expui/actions/moveToRightTop.svg`
- [ ] `actions/window/window-top-left` <- `/actions/moveToLeftTop.svg`, `/expui/actions/moveToLeftTop.svg`
- [ ] `objects/project/add-project` <- `/resharper/AssemblyExplorer/WorkspaceLoad.svg`, `/resharper/expui/AssemblyExplorer/WorkspaceLoad.svg`
- [ ] `objects/project/android-project` <- `/rider/runConfigurations/xamarinAndroid.svg`, `/rider/expui/runConfigurations/xamarinAndroid.svg`, `/studio/icons/shell/filetree/android-project.svg`

## N04: Design in the sister: objects/project, symbols, test, group, file

- [ ] `objects/project/csharp-project` <- `/resharper/ProjectModel/CsharpProj.svg`, `/resharper/ProjectModel/CsharpProject.svg`, `/resharper/ProjectModel/CsharpCoreProject.svg`, `/resharper/ProjectModel/DotNetCoreProject.svg`; new: `/resharper/expui/ProjectModel/CsharpProj.svg`, `/resharper/expui/ProjectModel/CsharpProject.svg`, `/resharper/expui/ProjectModel/CsharpCoreProject.svg`, `/resharper/expui/ProjectModel/DotNetCoreProject.svg`
- [ ] `objects/project/project-in-progress` <- `/resharper/ProjectModel/ProjectInProgress.svg`; new: `/resharper/expui/ProjectModel/ProjectInProgress.svg`
- [ ] `objects/project/project-properties` <- `/resharper/ProjectModel/ProjectProperties.svg`; new: `/resharper/expui/ProjectModel/ProjectProperties.svg`
- [ ] `objects/project/project-shared` <- `/resharper/ProjectModel/SharedProject.svg`; new: `/rider/templates/TemplateSharedProject.svg`, `/resharper/expui/ProjectModel/SharedProject.svg`, `/rider/expui/templates/TemplateSharedProject.svg`
- [ ] `objects/project/project-structure` <- `/general/projectStructure.svg`; new: `/expui/general/projectStructure.svg`
- [ ] `objects/project/project-target` <- `/resharper/ProjectModel/ProjectTarget.svg`; new: `/resharper/expui/ProjectModel/ProjectTarget.svg`
- [ ] `objects/project/project-unloaded` <- `/resharper/ProjectModel/UnloadedProject.svg`; new: `/resharper/expui/ProjectModel/UnloadedProject.svg`
- [ ] `actions/symbols/checkout` <- `/actions/checkOut.svg`; new: `/vcs/clone.svg`, `/expui/vcs/update.svg`, `/expui/vcs/update@20x20.svg`
- [ ] `actions/symbols/close` <- `/actions/close.svg`, `/actions/closeDarkGrey.svg`, `/ide/notification/close.svg`; new: `/expui/general/closeSmall.svg`
- [ ] `actions/symbols/close-hover` <- `/actions/closeHovered.svg`, `/ide/notification/closeHover.svg`; new: `/expui/general/closeSmallHovered.svg`
- [ ] `actions/symbols/error-empty` <- `/general/inspectionsErrorEmpty.svg`; new: `/expui/general/inspections/inspectionsErrorEmpty.svg`
- [ ] `actions/symbols/error-warning` <- `/general/inspectionsMixed.svg`; new: `/expui/general/inspections/inspectionsMixed.svg`
- [ ] `actions/symbols/help-disabled` <- `/resharper/Bulb/DisableBulb.svg`; new: `/resharper/expui/Bulb/DisableBulb.svg`
- [ ] `actions/symbols/help-suggestion` <- `/resharper/Bulb/YellowBulb.svg`; new: `/resharper/expui/Bulb/YellowBulb.svg`
- [ ] `actions/symbols/ok-empty` <- `/general/inspectionsOKEmpty.svg`; new: `/expui/general/inspections/inspectionsOKEmpty.svg`
- [ ] `actions/symbols/warning-empty` <- `/general/inspectionsWarningEmpty.svg`; new: `/expui/general/inspections/inspectionsWarningEmpty.svg`
- [ ] `actions/test/cover-all` <- `/resharper/DotCover/UnitTestingCoverAll.svg`, `/resharper/expui/DotCover/UnitTestingCoverAll.svg`, `/resharper/UnitTestingCoverage/CoverAll.svg`
- [ ] `actions/test/unit-test-fixture` <- `/resharper/UnitTesting/TestFixture.svg`, `/resharper/UnitTesting/TestFixtureToolWindow.svg`, `/resharper/PsiSymbols/SymbolUintTestSet.svg`; new: `/resharper/expui/UnitTesting/TestFixtureToolWindow.svg`
- [ ] `actions/test/unit-test-on` <- `/rider/actions/solutionAnalysisOn.svg`, `/rider/expui/actions/solutionAnalysisOn.svg`
- [ ] `actions/test/unit-test-rerun` <- `/rider/unitTesting/reRun.svg`
- [ ] `actions/test/unit-test-run` <- `/resharper/UnitTesting/RunTest.svg`; new: `/resharper/RunMarkers/RunThis.svg`, `/resharper/expui/RunMarkers/RunThis.svg`, `/resharper/expui/UnitTesting/RunTest.svg`
- [ ] `actions/test/unit-test-run-all` <- `/resharper/UnitTesting/RunAll.svg`; new: `/resharper/expui/UnitTesting/RunAll.svg`
- [ ] `actions/test/unit-test-run-failed` <- `/rider/unitTesting/RunFailedTests.svg`, `/runConfigurations/rerunFailedTests.svg`, `/resharper/UnitTesting/RunFailedTests.svg`; new: `/expui/run/restartFailedTests.svg`, `/rider/expui/unitTesting/RunFailedTests.svg`
- [ ] `actions/test/unit-test-stop` <- `/resharper/UnitTesting/StopTest.svg`; new: `/rider/schemaComparison/stop.svg`, `/rider/expui/schemaComparison/stop.svg`, `/resharper/expui/UnitTesting/StopTest.svg`
- [ ] `actions/group/group` <- `/actions/groupBy.svg`, `/nodes/moduleGroup.svg`, `/expui/general/groups.svg`, `/resharper/FileLayout/Group.svg`, `/resharper/expui/FileLayout/Group.svg`, `/general/groups.svg`, `/studio/icons/common/group.svg`, `/studio/icons/layout-editor/palette/group.svg`; new: `/expui/nodes/moduleGroup.svg`
- [ ] `actions/group/group-by-class` <- `/actions/GroupByClass.svg`; new: `/expui/actions/groupByClass.svg`
- [ ] `actions/group/group-by-file` <- `/actions/GroupByFile.svg`; new: `/expui/actions/groupByFile.svg`
- [ ] `actions/group/group-by-method` <- `/actions/groupByMethod.svg`; new: `/expui/actions/groupByMethod.svg`
- [ ] `actions/group/group-by-module` <- `/actions/GroupByModule.svg`, `/actions/GroupByModuleGroup.svg`; new: `/expui/actions/groupByModule.svg`, `/expui/actions/groupByModuleGroup.svg`
- [ ] `actions/group/group-by-package` <- `/actions/GroupByPackage.svg`; new: `/expui/actions/groupByPackage.svg`
- [ ] `actions/group/group-by-prefix` <- `/actions/GroupByPrefix.svg`
- [ ] `actions/group/group-by-test` <- `/actions/groupByTestProduction.svg`; new: `/expui/actions/groupByTestProduction.svg`
- [ ] `actions/file/diff-clipboard` <- `/actions/diffWithClipboard.svg`; new: `/expui/actions/diffWithClipboard.svg`
- [ ] `actions/file/diff-diagram` <- `/actions/diagramDiff.svg`; new: `/expui/actions/diagramDiff.svg`
- [ ] `actions/file/document-selection` <- `/actions/inSelection.svg`; new: `/expui/actions/inSelection.svg`

## N05: Design in the sister: file, table, database, profile, apps, build, layout

- [ ] `actions/file/documents` <- `/actions/intentionBulb.svg`, `/actions/intentionBulbGrey.svg`; new: `/expui/codeInsight/intentionBulb.svg`, `/expui/codeInsight/intentionBulbGrey.svg`
- [ ] `actions/file/list-changes` <- `/actions/listChanges.svg`; new: `/expui/vcs/changes.svg`
- [ ] `actions/file/list-undo` <- `/actions/dynamicUsages.svg`, `/resharper/Common/Inline.svg`; new: `/resharper/expui/Common/Inline.svg`
- [ ] `actions/file/pull-file` <- `/icons/expui/pullImage.svg`, `/icons/pullImage.svg`; new: `/icons/PullImage.svg`
- [ ] `actions/table/column` <- `/icons/column.svg`, `/icons/expui/columnDot.svg`, `/icons/columnDot.svg`; new: `/icons/col.svg`, `/nodes/dataColumn.svg`, `/icons/expui/column.svg`, `/icons/newui/column.svg`, `/expui/nodes/dataColumn.svg`, `/icons/colDot.svg`
- [ ] `actions/table/column-index` <- `/icons/index.svg`; new: `/icons/expui/index.svg`
- [ ] `actions/table/column-index-unique` <- `/icons/indexUnique.svg`; new: `/icons/expui/indexUnique.svg`
- [ ] `actions/table/column-key` <- `/icons/columnGoldKeyDot.svg`; new: `/icons/colGoldKeyDot.svg`, `/icons/expui/columnGoldKeyDot.svg`
- [ ] `actions/table/table-select` <- `/icons/expui/goToTable.svg`, `/icons/goToTable.svg`
- [ ] `actions/database/database-command` <- `/resharper/DpaCore/SqlCommandCount.svg`; new: `/resharper/expui/DpaCore/SqlCommandCount.svg`
- [ ] `actions/database/database-configure` <- `/icons/manageDataSources.svg`, `/icons/expui/manageDataSources.svg`
- [ ] `actions/database/database-connect` <- `/resharper/DpaCore/SqlConnectionCount.svg`; new: `/resharper/expui/DpaCore/SqlConnectionCount.svg`
- [ ] `actions/database/database-records` <- `/resharper/DpaCore/SqlRecordCount.svg`; new: `/resharper/expui/DpaCore/SqlRecordCount.svg`
- [ ] `actions/database/database-time` <- `/resharper/DpaCore/SqlCommandDuration.svg`; new: `/resharper/expui/DpaCore/SqlCommandDuration.svg`
- [ ] `actions/database/table-edit` <- `/icons/editData.svg`; new: `/icons/expui/editData.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/importDataCell.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/importDataCell.svg`
- [ ] `actions/profile/profile-all` <- `/rider/expui/roslyn/RoslynStatus.svg`, `/resharper/DotProfiler/ProfileAll.svg`, `/resharper/DotTraceCore/UtrProfileAll.svg`; new: `/resharper/expui/DotTraceCore/UtrProfileAll.svg`
- [ ] `actions/profile/profile-attach` <- `/resharper/DotProfiler/ProfileAttach.svg`; new: `/resharper/expui/DotProfiler/ProfileAttach.svg`
- [ ] `actions/profile/profile-cpu` <- `/actions/profileCPU.svg`, `/expui/actions/profileCPU.svg`
- [ ] `actions/profile/profile-memory` <- `/actions/startMemoryProfile.svg`; new: `/expui/actions/startMemoryProfile.svg`
- [ ] `actions/profile/profile-run` <- `/actions/profile.svg`; new: `/expui/run/profile.svg`
- [ ] `apps/cmake` <- `/icons/CMakeToolWindow.svg`; new: `/icons/expui/CMakeToolWindow.svg`, `/icons/cmake/rider/templates/TemplateCMake.svg`, `/icons/expui/CMakeToolWindow@20x20.svg`
- [ ] `apps/console-scheduled` <- `/scope/scratches.svg`; new: `/expui/fileTypes/scratches.svg`
- [ ] `apps/dot-net-executable` <- `/rider/runConfigurations/dotNetExecutable.svg`; new: `/rider/expui/runConfigurations/dotNetExecutable.svg`
- [ ] `apps/word` <- `/actions/words.svg`; new: `/actions/wordsHovered.svg`, `/actions/wordsSelected.svg`, `/expui/inline/exactWords.svg`
- [ ] `actions/build/build-cancel` <- `/rider/actions/cancelCompile.svg`; new: `/rider/expui/actions/cancelCompile.svg`, `/rider/expui/actions/cancelCompile@20x20.svg`
- [ ] `actions/build/build-selected` <- `/rider/actions/compileSelected.svg`; new: `/rider/expui/actions/compileSelected.svg`
- [ ] `actions/build/build-startup` <- `/rider/actions/compileStartup.svg`; new: `/rider/expui/actions/compileStartup.svg`
- [ ] `actions/build/build-sync` <- `/icons/gradleLoadChanges.svg`, `/studio/icons/shell/toolbar/gradle-sync.svg`; new: `/icons/expui/gradleLoadChanges.svg`
- [ ] `actions/build/clean-project` <- `/resharper/AssemblyExplorer/WorkspaceClear.svg`, `/resharper/expui/AssemblyExplorer/WorkspaceClear.svg`
- [ ] `actions/layout/flag-checked` <- `/resharper/Common/FlagChecked.svg`; new: `/resharper/expui/Common/FlagChecked.svg`
- [ ] `actions/layout/flag-unchecked` <- `/resharper/Common/FlagUnchecked.svg`; new: `/resharper/expui/Common/FlagUnchecked.svg`
- [ ] `actions/layout/form-component` <- `/rider/designer/winforms-component.svg`
- [ ] `actions/layout/user-control` <- `/rider/designer/winforms-usercontrol.svg`
- [ ] `actions/layout/user-control-window` <- `/resharper/WinForms/UserControl.svg`

## N06: Design in the sister: layout, virtual-machine, player, text, edit, tools, emblems, view, folder, layers, step

- [ ] `actions/layout/vertical-layout` <- `/expui/debugger/dbArray.svg`, `/icons/parallelStacks/parallelStacks.svg`, `/debugger/dbArray.svg`, `/studio/icons/layout-editor/palette/linear-layout-vert.svg`; new: `/debugger/db_array.svg`
- [ ] `actions/layout/vertical-split` <- `/expui/ide/externalLink.svg`, `/icons/splitVertically.svg`, `/studio/icons/layout-editor/palette/vertical-divider.svg`
- [ ] `actions/virtual-machine/virtual-machine-services` <- `/icons/kubernetes_Y.svg`, `/icons/expui/dockerCompose.svg`, `/icons/dockerCompose.svg`; new: `/icons/newui/kubernetesY.svg`, `/icons/DockerCompose.svg`, `/icons/DockerComposeFile.svg`, `/icons/DockerComposeScaledService.svg`, `/icons/expui/dockerComposeScaledServiceUp.svg`
- [ ] `actions/virtual-machine/virtual-machines-stopped` <- `/icons/expui/composeProjectStopped.svg`, `/icons/expui/dockerComposeServiceStopped.svg`, `/icons/composeProjectStopped.svg`, `/icons/dockerComposeServiceStopped.svg`; new: `/icons/ContainersList_2_grey.svg`, `/icons/DockerComposeServiceStopped.svg`
- [ ] `actions/player/play-back` <- `/actions/play_back.svg`; new: `/icons/expui/playBack.svg`, `/expui/actions/playBack.svg`
- [ ] `actions/player/record` <- `/nodes/record.svg`, `/studio/icons/layout-editor/palette/chip.svg`, `/studio/icons/layout-editor/palette/table-row.svg`, `/studio/icons/layout-editor/palette/chip-group.svg`; new: `/expui/nodes/record.svg`
- [ ] `actions/player/restart` <- `/actions/restart.svg`; new: `/expui/run/restart.svg`, `/icons/restartResource.svg`
- [ ] `actions/player/resume` <- `/actions/resume.svg`; new: `/expui/run/resume.svg`
- [ ] `actions/text/string-format-value` <- `/resharper/PsiResx/ResxStringFormatValue.svg`
- [ ] `actions/text/string-value` <- `/resharper/PsiResx/ResxStringValue.svg`; new: `/resharper/expui/PsiResx/ResxStringValue.svg`
- [ ] `actions/text/text` <- `/actions/matchCase.svg`, `/actions/matchCaseHovered.svg`, `/actions/matchCaseSelected.svg`, `/resharper/ExternalSources/String.svg`, `/intui/icons/layout-editor/palette/text-view.svg`; new: `/expui/inline/matchCase.svg`
- [ ] `actions/text/text-highlight` <- `/actions/highlighting.svg`; new: `/expui/actions/highlighting.svg`
- [ ] `actions/edit/caret-check` <- `/actions/CheckMulticaret.svg`
- [ ] `actions/edit/find-backward` <- `/actions/findBackward.svg`; new: `/expui/actions/findBackward.svg`
- [ ] `actions/edit/find-entire-file` <- `/actions/findEntireFile.svg`; new: `/expui/actions/findEntireFile.svg`
- [ ] `actions/edit/find-forward` <- `/actions/findForward.svg`; new: `/expui/actions/findForward.svg`
- [ ] `actions/edit/search-add` <- `/resharper/Common/AddMissing.svg`; new: `/resharper/expui/Common/AddMissing.svg`
- [ ] `actions/tools/gears` <- `/resharper/ProjectModel/TargetFramework.svg`; new: `/resharper/expui/ProjectModel/TargetFramework.svg`
- [ ] `actions/tools/tool` <- `/actions/realIntentionBulb.svg`, `/resharper/Bulb/ContextAction.svg`, `/expui/actions/realIntentionBulb.svg`; new: `/icons/ContextAction(RiderDay).svg`, `/resharper/expui/Bulb/ContextAction.svg`
- [ ] `actions/tools/unpinned` <- `/expui/debugger/pinToTop/unpinnedItem.svg`, `/debugger/pinToTop/unpinnedItem.svg`; new: `/icons/pinToTop/unpinnedItem.svg`
- [ ] `emblems/protected-internal-mark` <- `/resharper/PsiSymbols/ModifiersProtectedInternal.svg`
- [ ] `emblems/protected-modifier` <- `/resharper/PsiSymbols/ModifiersProtected.svg`
- [ ] `emblems/reference` <- `/resharper/ExternalSources/Usages.svg`
- [ ] `emblems/shortcut-overlay` <- `/resharper/ProjectModel/ShortcutOverlay.svg`; new: `/resharper/expui/ProjectModel/ShortcutOverlay.svg`
- [ ] `emblems/static-modifier` <- `/resharper/PsiSymbols/ModifiersStatic.svg`; new: `/resharper/expui/PsiSymbols/ModifiersStatic.svg`
- [ ] `emblems/virtual-modifier` <- `/resharper/PsiSymbols/ModifiersVirtual.svg`; new: `/resharper/expui/PsiSymbols/ModifiersVirtual.svg`
- [ ] `actions/view/view-editor` <- `/general/layoutEditorOnly.svg`; new: `/expui/general/editorOnly.svg`
- [ ] `actions/view/view-editor-preview` <- `/general/layoutEditorPreview.svg`; new: `/expui/general/editorPreview.svg`
- [ ] `actions/view/view-preview` <- `/general/layoutPreviewOnly.svg`; new: `/expui/general/previewOnly.svg`
- [ ] `actions/folder/add-to-folder` <- `/resharper/UnitTesting/AppendSession.svg`, `/resharper/PsiFeaturesUnsorted/AddFolder.svg`, `/resharper/expui/PsiFeaturesUnsorted/AddFolder.svg`
- [ ] `actions/folder/edit-folder` <- `/expui/nodes/editFolder.svg`, `/nodes/editFolder.svg`; new: `/modules/editFolder.svg`
- [ ] `actions/layers/add-layer` <- `/resharper/Options/MountLayer.svg`
- [ ] `actions/layers/edit-layer` <- `/resharper/Options/EditLayer.svg`, `/resharper/expui/Options/EditLayer.svg`
- [ ] `actions/layers/layer-layout` <- `/rider/codeStyle/configurableLayer.svg`, `/rider/expui/codeStyle/configurableLayer.svg`
- [ ] `actions/step/force-run-to-caret` <- `/resharper/Debugger/ForceRunToCursor.svg`, `/icons/actions/force_run_to_cursor.svg`

## N07: Design in the sister: step, draw, system, menu, misc, save, devices, zoom, code, mime, navigation, run, objects, window, test, file, profile, apps, build, layout

- [ ] `actions/step/run-to-cursor` <- `/expui/run/forceRunToCursor.svg`, `/run/forceRunToCursor.svg`; new: `/debugger/forceRunToCursor.svg`
- [ ] `actions/step/smart-step-into` <- `/debugger/smartStepInto.svg`, `/actions/smartStepInto.svg`; new: `/expui/run/smartStepInto.svg`
- [ ] `actions/draw/palette` <- `/actions/colors.svg`, `/expui/toolwindows/palette.svg`, `/toolwindows/palette.svg`; new: `/toolwindows/toolWindowPalette.svg`, `/expui/toolwindows/palette@20x20.svg`
- [ ] `actions/system/install` <- `/actions/install.svg`, `/rider/nuget/nugetInstall.svg`; new: `/expui/actions/install.svg`
- [ ] `actions/menu/dropdown-arrow` <- `/general/dropdown.svg`; new: `/expui/general/dropdown.svg`
- [ ] `actions/misc/wait` <- `/rider/debugger/taskAwaiting.svg`, `/rider/expui/debugger/taskAwaiting.svg`
- [ ] `actions/save/save-project` <- `/resharper/AssemblyExplorer/WorkspaceSave.svg`, `/resharper/expui/AssemblyExplorer/WorkspaceSave.svg`
- [ ] `devices/multiple-devices` <- `/resharper/ProjectModel/MauiProject.svg`, `/resharper/expui/ProjectModel/MauiProject.svg`, `/studio/icons/avd/start-mirror.svg`, `/studio/icons/device-explorer/multiple-devices.svg`, `/studio/icons/shell/tool-windows/multi-preview.svg`, `/studio/icons/shell/tool-windows/device-explorer.svg`
- [ ] `actions/zoom/zoom-actual` <- `/general/actualZoom.svg`
- [ ] `actions/code/code-completion` <- `/icons/toolwindow_completions.svg` **[other IDE]**
- [ ] `actions/code/code-review` <- `/icons/code_review.svg` **[other IDE]**
- [ ] `mime/android-file` <- `/studio/icons/common/android-head.svg`, `/studio/icons/shell/filetree/android-file.svg` **[other IDE]**
- [ ] `mime/windows-file` <- `/rider/fileTypes/microsoftWindows.svg`, `/rider/expui/fileTypes/microsoftWindows.svg` **[other IDE]**
- [ ] `actions/navigation/expand-horizontal` <- `/studio/icons/layout-editor/toolbar/expand-horizontal.svg` **[other IDE]**
- [ ] `actions/navigation/expand-vertical` <- `/studio/icons/layout-editor/toolbar/expand-vertical.svg` **[other IDE]**
- [ ] `actions/run/run-configuration` <- `/studio/icons/shell/toolbar/build-run-configuration.svg` **[other IDE]**
- [ ] `objects/wand-disabled` <- `/icons/aiAssistantDisabled.svg` **[other IDE]**
- [ ] `actions/window/computer-code-window` <- `/icons/coding_agent.svg` **[other IDE]**
- [ ] `actions/window/view-bottom` <- `/studio/icons/layout-editor/palette/bottom-navigation-view.svg` **[other IDE]**
- [ ] `actions/window/window-enabled` <- `/icons/chat/context/autoContextOn.svg` **[other IDE]**
- [ ] `actions/window/window-inspect` <- `/rider/toolWindows/toolWindowSolutionExplorer.svg` **[other IDE]**
- [ ] `actions/window/window-overview` <- `/studio/icons/emulator/toolbar/overview.svg`, `/studio/icons/shell/tool-windows/captures.svg`, `/studio/icons/layout-editor/toolbar/view-mode.svg` **[other IDE]**
- [ ] `actions/test/continuous-cover` <- `/resharper/UnitTestingCoverage/ContinuousTestingModeCover.svg` **[other IDE]**
- [ ] `actions/test/not-covered` <- `/resharper/DocumentSummaryPrivate/CoverageSummaryNotCovered.svg` **[other IDE]**
- [ ] `actions/test/unit-test-continuous` <- `/resharper/UnitTestingCoverage/ContinuousTestingModeRunAll.svg` **[other IDE]**
- [ ] `actions/test/unit-test-coverage` <- `/toolwindow/coverage.svg`, `/icons/toolwindowUnitTestCoverage.svg` **[other IDE]**
- [ ] `actions/file/send-to-editor` <- `/icons/sendToEditor.svg`, `/icons/expui/sendToEditor.svg` **[other IDE]**
- [ ] `actions/profile/profile-attach-window` <- `/ProfileAttach.svg` **[other IDE]**
- [ ] `apps/web-browser` <- `/studio/icons/layout-editor/palette/web-view.svg` **[other IDE]**
- [ ] `actions/build/build-module` <- `/studio/icons/shell/toolbar/build-module.svg` **[other IDE]**
- [ ] `actions/build/build-script` <- `/idea/icons/kotlinGradleScript.svg`, `/idea/icons/expui/kotlinGradleScript.svg` **[other IDE]**
- [ ] `actions/layout/button` <- `/intui/icons/layout-editor/palette/button.svg`, `/studio/icons/layout-editor/palette/button.svg`, `/studio/icons/layout-editor/palette/toggle-button.svg`, `/studio/icons/layout-editor/palette/floating-action-button.svg` **[other IDE]**
- [ ] `actions/layout/create-horizontal-chain` <- `/studio/icons/layout-editor/toolbar/create-horiz-chain.svg` **[other IDE]**
- [ ] `actions/layout/frame-layout` <- `/studio/icons/layout-editor/palette/view.svg`, `/studio/icons/layout-editor/palette/frame-layout.svg`, `/studio/icons/layout-editor/palette/surface-view.svg` **[other IDE]**
- [ ] `actions/layout/frame-layout-semi` <- `/studio/icons/layout-editor/palette/view-stub.svg` **[other IDE]**

## N08: Design in the sister: layout, layers, step, draw, system, devices, im, map, network, video

- [ ] `actions/layout/horizontal-chain-expand` <- `/studio/icons/layout-editor/toolbar/cycle-chain-spread.svg`, `/studio/icons/layout-editor/toolbar/cycle-chain-spread-inline.svg` **[other IDE]**
- [ ] `actions/layout/horizontal-guide` <- `/studio/icons/layout-editor/palette/guideline-horizontal.svg` **[other IDE]**
- [ ] `actions/layout/horizontal-layout` <- `/studio/icons/layout-editor/palette/linear-layout-horz.svg` **[other IDE]**
- [ ] `actions/layout/horizontal-scroll-pane` <- `/studio/icons/layout-editor/palette/nested-scroll-view.svg`, `/studio/icons/layout-editor/palette/horizontal-scroll-view.svg` **[other IDE]**
- [ ] `actions/layout/horizontal-space` <- `/studio/icons/layout-editor/palette/barrier-horizontal.svg` **[other IDE]**
- [ ] `actions/layout/horizontal-split` <- `/studio/icons/layout-editor/palette/horizontal-divider.svg` **[other IDE]**
- [ ] `actions/layout/label` <- `/studio/icons/layout-editor/palette/text-view.svg` **[other IDE]**
- [ ] `actions/layout/layout-inspector` <- `/studio/icons/common/zoom-select.svg`, `/studio/icons/shell/menu/layout-inspector.svg`, `/studio/icons/shell/tool-windows/inspection.svg` **[other IDE]**
- [ ] `actions/layout/masked-text-box` <- `/studio/icons/layout-editor/palette/password-textfield.svg`, `/studio/icons/layout-editor/palette/password-numeric-textfield.svg` **[other IDE]**
- [ ] `actions/layout/multi-text-box-autocomplete` <- `/studio/icons/layout-editor/palette/multi-auto-complete-text-view.svg` **[other IDE]**
- [ ] `actions/layout/number-text-box` <- `/studio/icons/layout-editor/palette/number-textfield.svg`, `/studio/icons/layout-editor/palette/number-signed-textfield.svg`, `/studio/icons/layout-editor/palette/number-decimal-textfield.svg` **[other IDE]**
- [ ] `actions/layout/progress-bar` <- `/studio/icons/layout-editor/palette/progress-bar.svg`, `/studio/icons/layout-editor/palette/progress-bar-horizontal.svg` **[other IDE]**
- [ ] `actions/layout/radio` <- `/studio/icons/layout-editor/palette/radio-group.svg`, `/studio/icons/layout-editor/palette/radio-button.svg` **[other IDE]**
- [ ] `actions/layout/recycle-layout` <- `/studio/icons/layout-editor/palette/recycler-view.svg` **[other IDE]**
- [ ] `actions/layout/scroll-layout` <- `/studio/icons/layout-editor/palette/scroll-view.svg` **[other IDE]**
- [ ] `actions/layout/seek-bar` <- `/studio/icons/layout-editor/palette/seek-bar.svg`, `/studio/icons/layout-editor/palette/seek-bar-discrete.svg` **[other IDE]**
- [ ] `actions/layout/status-bar` <- `/studio/icons/layout-editor/palette/bottom-app-bar.svg` **[other IDE]**
- [ ] `actions/layout/tab-item` <- `/studio/icons/layout-editor/palette/tab-item.svg` **[other IDE]**
- [ ] `actions/layout/text-box-autocomplete` <- `/studio/icons/layout-editor/palette/checked-text-view.svg`, `/studio/icons/layout-editor/palette/auto-complete-text-view.svg` **[other IDE]**
- [ ] `actions/layout/tool-window` <- `/icons/toolwindowLogo.svg` **[other IDE]**
- [ ] `actions/layout/toolbar` <- `/studio/icons/layout-editor/palette/toolbar.svg`, `/studio/icons/layout-editor/palette/app-bar-layout.svg`, `/studio/icons/layout-editor/palette/collapsing-toolbar-layout.svg` **[other IDE]**
- [ ] `actions/layout/vertical-guide` <- `/studio/icons/layout-editor/palette/guideline-vertical.svg` **[other IDE]**
- [ ] `actions/layout/vertical-scroll-pane` <- `/studio/icons/layout-editor/palette/vertical-scroll-view.svg` **[other IDE]**
- [ ] `actions/layout/vertical-space` <- `/studio/icons/layout-editor/palette/space.svg`, `/studio/icons/layout-editor/palette/barrier-vertical.svg` **[other IDE]**
- [ ] `actions/layers/layers` <- `/studio/icons/layout-editor/palette/layer.svg` **[other IDE]**
- [ ] `actions/step/force-step-over` <- `/actions/force_step_over.svg`, `/icons/actions/force_step_over.svg` **[other IDE]**
- [ ] `actions/draw/draw-path-disabled` <- `/studio/icons/layout-editor/toolbar/auto-correct-off.svg` **[other IDE]**
- [ ] `actions/system/device-settings` <- `/studio/icons/emulator/toolbar/device-settings.svg` **[other IDE]**
- [ ] `devices/cancel-pair` <- `/studio/icons/avd/stop-mirror.svg` **[other IDE]**
- [ ] `devices/temp-storage` <- `/resharper/DotTraceCore/TempStorage.svg` **[other IDE]**
- [ ] `actions/im/computer-chat` <- `/icons/new-ui/toolwindow/toolwindow_copilot.svg` **[other IDE]**
- [ ] `actions/map/create-coordinate` <- `/studio/icons/layout-editor/toolbar/create-constraints.svg` **[other IDE]**
- [ ] `actions/map/delete-coordinate` <- `/studio/icons/layout-editor/toolbar/clear-constraints.svg` **[other IDE]**
- [ ] `actions/network/globe-add` <- `/studio/icons/layout-editor/toolbar/add-locale.svg` **[other IDE]**
- [ ] `actions/video/video` <- `/studio/icons/common/video-capture.svg`, `/studio/icons/layout-editor/palette/video-view.svg`, `/studio/icons/layout-editor/palette/view-animator.svg` **[other IDE]**

## D01: Editor, actions and general controls (1 of 3)

- [ ] `/expui/actions/addDirectory.svg`
- [ ] `/expui/actions/addLink.svg`; also: `/toolbarDecorator/addLink.svg`
- [ ] `/expui/actions/aiIntentionBulb.svg`
- [ ] `/expui/actions/attach.svg`; also: `/resharper/DotProfiler/AttachAiAnalyses.svg`
- [ ] `/actions/enableNewUi.svg`
- [ ] `/actions/enableNewUiSelected.svg`
- [ ] `/actions/inlayRenameInCommentsActive.svg` (12×12); also: `/expui/codeInsight/inlayRenameInCommentsActive.svg`
- [ ] `/actions/inlayRenameInNoCodeFiles.svg` (12×12); also: `/expui/codeInsight/inlayRenameInNoCodeFiles.svg`
- [ ] `/actions/inlayRenameInNoCodeFilesActive.svg` (12×12); also: `/expui/codeInsight/inlayRenameInNoCodeFilesActive.svg`
- [ ] `/actions/inlaySecuredShield.svg` (12×12); also: `/expui/codeInsight/inlaySecuredShield.svg`
- [ ] `/actions/inlineDropFrameSelected.svg` (12×12)
- [ ] `/actions/move-to-button.svg` (12×12); also: `/expui/actions/moveToButton.svg`
- [ ] `/expui/actions/moveToLeft.svg`
- [ ] `/expui/actions/moveToLeftSideBySide.svg`
- [ ] `/expui/actions/moveToRight.svg`
- [ ] `/expui/actions/moveToRightSideBySide.svg`
- [ ] `/actions/moveToTopLeft.svg`
- [ ] `/actions/moveToTopRight.svg`
- [ ] `/expui/actions/notificationsBottomLeft.svg`
- [ ] `/expui/actions/notificationsBottomRight.svg`
- [ ] `/expui/actions/notificationsTopLeft.svg`
- [ ] `/expui/actions/notificationsTopRight.svg`
- [ ] `/expui/actions/playSound.svg`
- [ ] `/actions/popFrame.svg`; also: `/expui/actions/popFrame.svg`
- [ ] `/actions/preserveCase.svg`; also: `/actions/preserveCaseHover.svg`, `/expui/inline/preserveCase.svg`, `/actions/preserveCaseSelected.svg`
- [ ] `/actions/profileBlue.svg`; also: `/expui/actions/profileBlue.svg`
- [ ] `/actions/profileRed.svg`; also: `/expui/actions/profileRed.svg`
- [ ] `/actions/profileYellow.svg`; also: `/expui/actions/profileYellow.svg`
- [ ] `/actions/projectWideAnalysisOff.svg`; also: `/expui/general/projectWideAnalysisOff.svg`
- [ ] `/actions/projectWideAnalysisOn.svg`; also: `/expui/general/projectWideAnalysisOn.svg`
- [ ] `/actions/quickfixBulb.svg`; also: `/expui/codeInsight/quickfixBulb.svg`
- [ ] `/actions/quickfixOffBulb.svg`; also: `/expui/codeInsight/quickfixOffBulb.svg`
- [ ] `/actions/rebuild.svg`; also: `/expui/build/rebuild.svg`, `/icons/rebuildResource.svg`
- [ ] `/actions/refactoringBulb.svg`; also: `/expui/actions/refactoringBulb.svg`
- [ ] `/actions/rerunAutomatically.svg`; also: `/expui/actions/rerunAutomatically.svg`
- [ ] `/actions/restartFrame.svg`; also: `/expui/run/restartFrame.svg`
- [ ] `/actions/shortcutFilter.svg`; also: `/expui/actions/shortcutFilter.svg`
- [ ] `/actions/stepOutCodeBlock.svg`; also: `/expui/run/stepOutCodeBlock.svg`
- [ ] `/actions/stopAndRestart.svg`; also: `/expui/actions/restartStop.svg`

## D02: Editor, actions and general controls (2 of 3)

- [ ] `/actions/stopRefresh.svg`; also: `/expui/actions/stopRefresh.svg`
- [ ] `/actions/stub.svg`
- [ ] `/actions/suggestedRefactoringBulb.svg`; also: `/expui/actions/suggestedRefactoringBulb.svg`
- [ ] `/actions/syncPanels.svg`
- [ ] `/actions/uninstall.svg`; also: `/expui/actions/uninstall.svg`; sister: status/updates/uninstall
- [ ] `/expui/actions/unshare.svg`
- [ ] `/expui/actions/viewAsImage.svg`
- [ ] `/codeStyle/AddNewSectionRule.svg`
- [ ] `/expui/duplicates/sendToTheLeft.svg`
- [ ] `/expui/duplicates/sendToTheLeftGrayed.svg`
- [ ] `/expui/duplicates/sendToTheRight.svg`
- [ ] `/expui/duplicates/sendToTheRightGrayed.svg`
- [ ] `/general/addJdk.svg`
- [ ] `/general/arrowDownSmall.svg` (9×5)
- [ ] `/general/arrowSplitCenterH.svg`
- [ ] `/general/arrowSplitCenterV.svg`
- [ ] `/general/buttonDropTriangle.svg` (8×4)
- [ ] `/expui/general/chevronDownLargeWhite.svg`
- [ ] `/general/debugDisabled.svg`; also: `/expui/general/debugDisabled.svg`, `/rider/general/debugDisabled.svg`, `/rider/expui/general/debugDisabled.svg`
- [ ] `/general/divider.svg` (2×19)
- [ ] `/general/drag.svg`; also: `/expui/general/drag.svg`, `/rider/general/drag.svg`, `/rider/expui/general/drag.svg`
- [ ] `/general/dropdownGutter.svg` (13×13); also: `/expui/general/dropdownGutter.svg`
- [ ] `/general/dropPlace.svg` (2×20)
- [ ] `/expui/general/editorPreviewVertical.svg`
- [ ] `/general/ellipsis.svg` (9×9)
- [ ] `/general/exclMark.svg`
- [ ] `/general/greenCheckmark.svg`; also: `/expui/general/greenCheckmark.svg`
- [ ] `/expui/general/hashtag.svg`
- [ ] `/expui/general/indentDetected.svg`
- [ ] `/general/inlineClose.svg`; also: `/expui/inline/inlineClose.svg`, `/general/inlineCloseHover.svg`
- [ ] `/general/inspectionsPause.svg`; also: `/expui/general/inspections/inspectionsPause.svg`
- [ ] `/general/inspectionsTrafficOff.svg`; also: `/expui/general/inspections/inspectionsTrafficOff.svg`
- [ ] `/expui/general/lockedUltimate.svg`
- [ ] `/expui/general/menu.svg`; sister: actions/menu/menu
- [ ] `/general/modified.svg` (13×13); also: `/expui/fileTypes/modified.svg`; sister: emblems/modified
- [ ] `/general/modifiedSelected.svg` (13×13)
- [ ] `/general/moreTabs.svg`
- [ ] `/general/overridenMethod.svg`; also: `/expui/general/overriddenMethod.svg`
- [ ] `/general/overridingMethod.svg`; also: `/expui/general/overridingMethod.svg`

## D03: Editor, actions and general controls (3 of 3)

- [ ] `/expui/general/pinHovered.svg`
- [ ] `/expui/general/pinSelected.svg`
- [ ] `/expui/general/pinSelectedHovered.svg`
- [ ] `/general/projectConfigurable.svg` (9×9); also: `/expui/general/projectConfigurable.svg`
- [ ] `/general/readerMode.svg`; also: `/expui/general/readerMode.svg`
- [ ] `/expui/general/refreshAuto.svg`
- [ ] `/expui/general/selectIn.svg`
- [ ] `/general/separatorH.svg`; also: `/expui/general/separatorHorizontal.svg`
- [ ] `/general/show_to_implement.svg`; also: `/general/implementingMethod.svg`, `/expui/general/showToImplement.svg`
- [ ] `/expui/general/sortBy.svg`
- [ ] `/general/tbShown.svg`
- [ ] `/general/todoImportant.svg`
- [ ] `/general/todoQuestion.svg`
- [ ] `/general/treeHovered.svg`; also: `/expui/general/treeHovered.svg`
- [ ] `/general/treeSelected.svg`; also: `/expui/general/treeSelected.svg`
- [ ] `/expui/Godot.svg`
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
- [ ] `/modules/addExcludedRoot.svg`; also: `/expui/actions/addExcludedRoot.svg`
- [ ] `/modules/split.svg`; also: `/expui/actions/split.svg`; sister: actions/vcs/split
- [ ] `/table/pagination.svg`; also: `/expui/table/pagination.svg`
- [ ] `/toolbar/addSlot.svg`
- [ ] `/toolbarDecorator/addBlankLine.svg`
- [ ] `/toolbarDecorator/addClass.svg`
- [ ] `/toolbarDecorator/addIcon.svg`
- [ ] `/toolbarDecorator/addJira.svg`
- [ ] `/toolbarDecorator/addPattern.svg`
- [ ] `/toolbarDecorator/addRemoteDatasource.svg`
- [ ] `/toolbarDecorator/addYouTrack.svg`
- [ ] `/toolbarDecorator/exportSmall.svg`

## D04: Tool windows, notifications and status (1 of 2)

- [ ] `/expui/build/completionCloud.svg`
- [ ] `/expui/build/completionLocalCache.svg`
- [ ] `/ide/dislikeDimmed.svg` (20×20)
- [ ] `/ide/errorPoint.svg` (6×6)
- [ ] `/ide/externalLinkArrowWhite.svg` (14×14); also: `/expui/ide/externalLinkWhite.svg`
- [ ] `/ide/feedback.svg`
- [ ] `/ide/gift.svg`; also: `/expui/ide/gift.svg`
- [ ] `/ide/grayDot.svg`; also: `/icons/localChanges.svg`, `/icons/expui/localChanges.svg`
- [ ] `/ide/hectorOff.svg`
- [ ] `/ide/hectorOn.svg`
- [ ] `/ide/hectorSyntax.svg`
- [ ] `/ide/likeDimmed.svg` (20×20)
- [ ] `/ide/likeSelected.svg` (20×20)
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
- [ ] `/ide/upDown.svg`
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

## D05: Tool windows, notifications and status (2 of 2)

- [ ] `/process/stopHovered.svg` (14×14); also: `/process/stopSmallHovered.svg`, `/expui/progress/stopHovered.svg`
- [ ] `/scope/changedFiles.svg`; also: `/expui/fileTypes/changedFile.svg`
- [ ] `/status/failedInProgress.svg`; also: `/expui/status/failedInProgress.svg`
- [ ] `/expui/toolwindows/ant.svg`; also: `/toolwindows/toolWindowAnt.svg`, `/expui/toolwindows/ant@20x20.svg`
- [ ] `/expui/toolwindows/changes.svg`; also: `/expui/toolwindows/changes@20x20.svg`
- [ ] `/expui/toolwindows/dependencies.svg`; also: `/expui/toolwindows/dependencies@20x20.svg`
- [ ] `/toolwindows/errorEvents.svg` (13×13); same name: `/ide/notification/errorEvents.svg`
- [ ] `/toolwindows/infoEvents.svg` (13×13); same name: `/ide/notification/infoEvents.svg`
- [ ] `/expui/toolwindows/meetNewUi.svg`; also: `/expui/toolwindows/meetNewUi@20x20.svg`
- [ ] `/toolwindows/noEvents.svg` (13×13); same name: `/ide/notification/noEvents.svg`
- [ ] `/toolwindows/problemsEmpty.svg` (13×13)
- [ ] `/expui/toolwindows/profilerAndroid.svg`; also: `/toolwindows/toolWindowProfilerAndroid.svg`, `/expui/toolwindows/profilerAndroid@20x20.svg`
- [ ] `/expui/toolwindows/repositories.svg`; also: `/expui/toolwindows/repositories@20x20.svg`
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

## D06: Gutter, hierarchy and code symbols (1 of 4)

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
- [ ] `/icons/aggregate.svg`; also: `/expui/nodes/attribute.svg`, `/icons/expui/aggregate.svg`, `/nodes/objectTypeAttribute.svg`
- [ ] `/icons/collation.svg`; also: `/icons/expui/collation.svg`, `/objectBrowser/sortByType.svg`, `/expui/objectBrowser/sortByType.svg`
- [ ] `/icons/list.svg`; also: `/json/array.svg`, `/expui/json/array.svg`, `/icons/expui/list.svg`; same name: `/modifiers/list.svg`; sister: actions/file/list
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
- [ ] `/modifiers/braces.svg`

## D07: Gutter, hierarchy and code symbols (2 of 4)

- [ ] `/modifiers/check.svg`
- [ ] `/modifiers/client.svg`
- [ ] `/modifiers/cloud.svg`; sister: network/cloud
- [ ] `/modifiers/code.svg`
- [ ] `/modifiers/contexts.svg`; also: `/fileTypes/contextsModifier.svg`, `/expui/fileTypes/contextsModifier.svg`
- [ ] `/modifiers/cross.svg`
- [ ] `/modifiers/cup.svg`
- [ ] `/modifiers/data.svg`
- [ ] `/modifiers/db.svg`
- [ ] `/modifiers/dot.svg`
- [ ] `/modifiers/embeddable.svg`
- [ ] `/modifiers/factory.svg`
- [ ] `/modifiers/failed.svg`
- [ ] `/modifiers/generated.svg`
- [ ] `/modifiers/github.svg`
- [ ] `/modifiers/goTo.svg`
- [ ] `/modifiers/inside.svg`
- [ ] `/modifiers/items.svg`
- [ ] `/modifiers/jetbrains.svg`
- [ ] `/modifiers/js.svg`
- [ ] `/modifiers/memory.svg`; sister: devices/memory
- [ ] `/modifiers/plug.svg`
- [ ] `/modifiers/plus.svg`
- [ ] `/modifiers/ref.svg`
- [ ] `/modifiers/replay.svg`
- [ ] `/modifiers/resources.svg`
- [ ] `/modifiers/save.svg`; sister: actions/save/save
- [ ] `/modifiers/snapshot.svg`
- [ ] `/modifiers/spring.svg`
- [ ] `/modifiers/star.svg`
- [ ] `/modifiers/zip.svg`
- [ ] `/modules/annotation.svg`; also: `/expui/nodes/annotationFolder.svg`; sister: actions/code/annotation
- [ ] `/modules/generatedTestRoot.svg`; also: `/expui/nodes/generatedTestRoot.svg`
- [ ] `/modules/sourceRootFileLayer.svg`; also: `/expui/nodes/sourceRootFileLayer.svg`
- [ ] `/modules/unloadedModule.svg`; also: `/expui/nodes/unloadedModule.svg`
- [ ] `/modules/unmarkWebroot.svg`; also: `/expui/nodes/unmarkWebRoot.svg`
- [ ] `/nodes/abstractException.svg`; also: `/expui/nodes/abstractException.svg`

## D08: Gutter, hierarchy and code symbols (3 of 4)

- [ ] `/nodes/abstractMethod.svg`; also: `/expui/nodes/methodAbstract.svg`
- [ ] `/nodes/alias.svg`; also: `/expui/nodes/alias.svg`
- [ ] `/nodes/anonymousClass.svg`; also: `/expui/nodes/classAnonymous.svg`
- [ ] `/nodes/artifact.svg`; also: `/expui/nodes/artifact.svg`
- [ ] `/nodes/aspect.svg`
- [ ] `/nodes/c_plocal.svg`; also: `/nodes/packageLocal.svg`, `/expui/nodes/accessLocal.svg`
- [ ] `/nodes/compiledClassesFolder.svg`; also: `/expui/nodes/compiledClassesFolder.svg`
- [ ] `/nodes/controller.svg`; also: `/expui/nodes/controller.svg`
- [ ] `/nodes/customRegion.svg`
- [ ] `/nodes/cvs_global.svg`
- [ ] `/nodes/cvs_roots.svg`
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
- [ ] `/nodes/gvariable.svg`; also: `/expui/nodes/gvariable.svg`
- [ ] `/nodes/inspectionResults.svg`
- [ ] `/nodes/j2eeParameter.svg`; also: `/nodes/classInitializer.svg`, `/expui/nodes/classInitializer.svg`
- [ ] `/nodes/jarDirectory.svg`; also: `/expui/nodes/jarDirectory.svg`
- [ ] `/nodes/javaDocFolder.svg`; also: `/expui/nodes/javaDocFolder.svg`
- [ ] `/nodes/javaModule.svg`; also: `/expui/nodes/moduleJava.svg`, `/icons/SingleRunningContainer.svg`, `/icons/expui/singleRunningContainer.svg`, `/icons/newui/singleRunningContainer.svg`
- [ ] `/nodes/jsf/renderer.svg`
- [ ] `/nodes/junitTestMark.svg`; also: `/expui/nodes/junitTestMark.svg`, `/runConfigurations/testMark.svg`, `/expui/runConfigurations/junitTestMark.svg`
- [ ] `/nodes/lambda.svg`; also: `/expui/nodes/lambda.svg`
- [ ] `/nodes/locked.svg`; also: `/modifiers/locked.svg`, `/expui/nodes/locked.svg`
- [ ] `/nodes/logFolder.svg`; also: `/expui/nodes/logFolder.svg`
- [ ] `/expui/nodes/mcpServer.svg`
- [ ] `/nodes/mnemonic.svg`; also: `/expui/bookmarks/mnemonic.svg`; same name: `/gutter/mnemonic.svg`, `/expui/gutter/mnemonic.svg`
- [ ] `/nodes/modelClass.svg`; also: `/expui/nodes/modelClass.svg`
- [ ] `/nodes/multipleTypeDefinitions.svg`; also: `/expui/nodes/multipleTypeDefinitions.svg`
- [ ] `/nodes/nativeLibrariesFolder.svg`; also: `/expui/nodes/nativeLibrariesFolder.svg`

## D09: Gutter, hierarchy and code symbols (4 of 4)

- [ ] `/nodes/nodePlaceholder.svg`
- [ ] `/nodes/ppInvalid.svg`; also: `/nodes/unknownJdk.svg`, `/expui/nodes/ppInvalid.svg`, `/rider/schemaComparison/elementUnsupported.svg`, `/rider/expui/schemaComparison/elementUnsupported.svg`
- [ ] `/nodes/private.svg`; also: `/nodes/c_private.svg`, `/expui/nodes/accessPrivate.svg`
- [ ] `/nodes/processMark.svg`; also: `/expui/nodes/processMark.svg`
- [ ] `/nodes/protected.svg`; also: `/nodes/c_protected.svg`, `/expui/nodes/accessProtected.svg`
- [ ] `/nodes/public.svg`; also: `/nodes/c_public.svg`, `/expui/nodes/accessPublic.svg`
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
- [ ] `/nodes/test.svg`; also: `/expui/nodes/test.svg`; same name: `/modifiers/test.svg`
- [ ] `/nodes/testGroup.svg`; also: `/expui/nodes/testGroup.svg`
- [ ] `/nodes/testIgnored.svg`; also: `/expui/nodes/testIgnored.svg`
- [ ] `/nodes/testSourceFolder.svg`; also: `/expui/nodes/testSourceFolder.svg`
- [ ] `/nodes/type.svg`; also: `/expui/nodes/type.svg`
- [ ] `/nodes/upFolder.svg`; also: `/expui/nodes/upFolder.svg`
- [ ] `/nodes/upLevel.svg`; also: `/expui/nodes/upLevel.svg`
- [ ] `/nodes/warningIntroduction.svg`; also: `/expui/nodes/warningIntroduction.svg`
- [ ] `/nodes/weblistener.svg`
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

## D10: Run, debug, test and profile (1 of 2)

- [ ] `/expui/breakpoints/breakpointFieldUnsuspendentDisabled.svg` (14×14)
- [ ] `/expui/breakpoints/breakpointMethodUnsuspendentDisabled.svg` (14×14)
- [ ] `/expui/breakpoints/breakpointUnsuspendentDisabled.svg` (14×14)
- [ ] `/expui/breakpoints/conditionalInstrumentation.svg` (14×14)
- [ ] `/expui/breakpoints/loggingInstrumentation.svg` (14×14)
- [ ] `/debugger/db_dep_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldDependent.svg`
- [ ] `/debugger/db_dep_line_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointDependent.svg`
- [ ] `/debugger/db_dep_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodDependent.svg`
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
- [ ] `/debugger/db_verified_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldValid.svg`
- [ ] `/debugger/db_verified_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodValid.svg`
- [ ] `/debugger/db_verified_no_suspend_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointUnsuspendentValid.svg`
- [ ] `/debugger/db_verified_no_suspend_field_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointFieldUnsuspendentValid.svg`
- [ ] `/debugger/db_verified_no_suspend_method_breakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointMethodUnsuspendentValid.svg`
- [ ] `/debugger/forceStepInto.svg`; also: `/expui/run/forceStepInto.svg`
- [ ] `/debugger/frame.svg`; also: `/expui/debugger/frame.svg`
- [ ] `/debugger/freeze.svg`; also: `/expui/debugger/freeze.svg`
- [ ] `/debugger/freezeAll.svg`; also: `/expui/debugger/freezeAll.svg`
- [ ] `/expui/debugger/inspectionSeverity.svg`
- [ ] `/debugger/LambdaBreakpoint.svg` (12×12); also: `/expui/breakpoints/breakpointLambda.svg`
- [ ] `/debugger/MultipleBreakpoints.svg` (12×12); also: `/expui/breakpoints/multipleBreakpoints.svg`
- [ ] `/debugger/multipleBreakpointsDisabled.svg` (14×14); same name: `/expui/breakpoints/multipleBreakpointsDisabled.svg`
- [ ] `/debugger/multipleBreakpointsMuted.svg` (14×14); same name: `/expui/breakpoints/multipleBreakpointsMuted.svg`
- [ ] `/debugger/nextStatement.svg` (12×12); also: `/expui/debugger/nextStatement.svg`
- [ ] `/debugger/promptInput.svg`; also: `/expui/debugger/promptInput.svg`
- [ ] `/debugger/promptInputHistory.svg`; also: `/expui/debugger/promptInputHistory.svg`

## D11: Run, debug, test and profile (2 of 2)

- [ ] `/debugger/question_badge.svg` (7×9); also: `/expui/breakpoints/questionBadge.svg`
- [ ] `/debugger/selfreference.svg`; also: `/expui/debugger/selfReference.svg`
- [ ] `/debugger/specialVar.svg`; also: `/expui/debugger/specialVar.svg`
- [ ] `/debugger/stepIntoMyCode.svg`; also: `/expui/debugger/stepIntoMyCode.svg`
- [ ] `/debugger/thaw.svg`; also: `/expui/debugger/thaw.svg`
- [ ] `/debugger/thawAll.svg`; also: `/expui/debugger/thawAll.svg`
- [ ] `/debugger/threadAtBreakpoint.svg`; also: `/expui/debugger/threadAtBreakpoint.svg`
- [ ] `/expui/debugger/threadDaemon.svg`
- [ ] `/debugger/threadFrozen.svg`; also: `/expui/debugger/threadFrozen.svg`
- [ ] `/debugger/threadGroupCurrent.svg`; also: `/expui/debugger/threadGroupCurrent.svg`
- [ ] `/debugger/threadRunning.svg`; also: `/expui/debugger/threadRunning.svg`
- [ ] `/debugger/threadStates/daemon_sign.svg`
- [ ] `/debugger/threadStates/socket.svg`
- [ ] `/expui/debugger/threadVirtual.svg`
- [ ] `/debugger/variablesTab.svg`; also: `/expui/debugger/variablesTab.svg`
- [ ] `/debugger/watchLastReturnValue.svg`; also: `/expui/debugger/watchLastReturnValue.svg`
- [ ] `/icons/actions/debuggerSync.svg`; also: `/expui/debugger/debuggerSync.svg`
- [ ] `/icons/expui/breakpointExceptionUnsuspendent.svg` (14×14)
- [ ] `/icons/expui/breakpointExceptionUnsuspendentDisabled.svg` (14×14)
- [ ] `/icons/expui/javaScriptRemote.svg`; also: `/icons/JavaScript_remote_debug_configuration.svg`
- [ ] `/icons/returnValue.svg`; also: `/icons/expui/returnValue.svg`
- [ ] `/icons/expui/sourceMapDisable.svg`
- [ ] `/icons/statusNotRun.svg`; also: `/expui/run/testNotRunYet.svg`, `/runConfigurations/testNotRan.svg`
- [ ] `/icons/stream_debugger.svg`; also: `/icons/expui/traceStream.svg`
- [ ] `/icons/vagrant.svg`
- [ ] `/icons/valueMuted.svg`; also: `/icons/expui/valueMuted.svg`
- [ ] `/profiler/collapseNode.svg` (9×9); also: `/expui/profiler/collapseNode.svg`
- [ ] `/profiler/expandNode.svg` (9×9); also: `/expui/profiler/expandNode.svg`
- [ ] `/profiler/rec.svg` (12×12); also: `/expui/profiler/rec.svg`
- [ ] `/expui/run/testCustom.svg`; also: `/runConfigurations/testCustom.svg`
- [ ] `/expui/run/testFailed.svg`; also: `/runConfigurations/testFailed.svg`, `/runConfigurations/toolbarFailed.svg`
- [ ] `/expui/run/testIgnored.svg`; also: `/runConfigurations/testIgnored.svg`
- [ ] `/expui/run/testPassedIgnored.svg`; also: `/runConfigurations/testPassedIgnored.svg`, `/runConfigurations/toolbarPassedIgnored.svg`
- [ ] `/expui/run/testPaused.svg`; also: `/runConfigurations/testPaused.svg`
- [ ] `/expui/run/testSkipped.svg`; also: `/runConfigurations/testSkipped.svg`, `/runConfigurations/toolbarSkipped.svg`
- [ ] `/expui/run/testTerminated.svg`; also: `/runConfigurations/testTerminated.svg`, `/runConfigurations/toolbarTerminated.svg`
- [ ] `/expui/run/testUnknown.svg`; also: `/runConfigurations/testUnknown.svg`
- [ ] `/runConfigurations/compound.svg`; also: `/expui/runConfigurations/compound.svg`
- [ ] `/runConfigurations/hidePassed.svg`
- [ ] `/runConfigurations/ignoredTest.svg`; also: `/expui/runConfigurations/ignoredTest.svg`
- [ ] `/runConfigurations/remote.svg`; also: `/expui/runConfigurations/applicationRemote.svg`
- [ ] `/runConfigurations/remoteDebug.svg`; also: `/expui/runConfigurations/remoteDebug.svg`
- [ ] `/runConfigurations/tomcat.svg`
- [ ] `/runConfigurations/web_app.svg`; also: `/expui/runConfigurations/webApp.svg`
- [ ] `/runConfigurations/wsl.svg`

## D12: Version control, diff and review (1 of 2)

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
- [ ] `/icons/AzureDevOpsWarning.svg`
- [ ] `/icons/comment.svg`; also: `/icons/expui/comment.svg`, `/icons/review/commentUnresolved.svg`; sister: actions/comment/comment
- [ ] `/icons/CommitInline.svg`
- [ ] `/icons/Common.svg`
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

## D13: Version control, diff and review (2 of 2)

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
- [ ] `/icons/review/commentHovered.svg`
- [ ] `/icons/review/commentReadMany.svg`
- [ ] `/icons/review/commentUnread.svg`; also: `/icons/expui/review/commentUnread.svg`
- [ ] `/icons/review/commentUnreadMany.svg`
- [ ] `/icons/review/fileUnread.svg`; also: `/icons/expui/review/fileUnread.svg`
- [ ] `/icons/review/nonMergeable.svg`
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
- [ ] `/org/jetbrains/plugins/gitlab/gitLabWarning.svg`
- [ ] `/expui/vcs/abort.svg`
- [ ] `/vcs/arrow_left.svg`; also: `/expui/vcs/arrowLeft.svg`
- [ ] `/vcs/equal.svg`
- [ ] `/vcs/fromVCSDialog.svg` (24×24)
- [ ] `/vcs/not_equal.svg`
- [ ] `/vcs/patch_applied.svg`; also: `/expui/vcs/patchApplied.svg`
- [ ] `/vcs/ShowUnversionedFiles.svg`; also: `/expui/vcs/showUnversionedFiles.svg`

## D14: File types and languages (1 of 2)

- [ ] `/fileTypes/addAny.svg`; also: `/expui/fileTypes/addAny.svg`
- [ ] `/fileTypes/as.svg`; also: `/expui/fileTypes/actionScript.svg`
- [ ] `/fileTypes/aspectj.svg`; also: `/expui/fileTypes/aspectJ.svg`
- [ ] `/expui/fileTypes/bazel.svg`
- [ ] `/fileTypes/contexts.svg`; also: `/expui/fileTypes/contexts.svg`
- [ ] `/expui/fileTypes/csv.svg`
- [ ] `/fileTypes/diagram.svg`; also: `/expui/fileTypes/diagram.svg`
- [ ] `/expui/fileTypes/font.svg`
- [ ] `/expui/fileTypes/gitignore.svg`
- [ ] `/expui/fileTypes/graphql.svg`
- [ ] `/fileTypes/hprof.svg`; also: `/expui/fileTypes/hprof.svg`
- [ ] `/fileTypes/htaccess.svg`
- [ ] `/fileTypes/http.svg`; also: `/expui/fileTypes/http.svg`
- [ ] `/fileTypes/i18n.svg`; also: `/expui/fileTypes/i18n.svg`
- [ ] `/fileTypes/idl.svg`; also: `/expui/fileTypes/idl.svg`
- [ ] `/fileTypes/jfr.svg`; also: `/expui/fileTypes/jfr.svg`
- [ ] `/fileTypes/jsonSchema.svg`; also: `/expui/fileTypes/jsonSchema.svg`
- [ ] `/fileTypes/jsp.svg`; also: `/expui/fileTypes/jsp.svg`
- [ ] `/fileTypes/jspx.svg`; also: `/icons/fileTypes/jsx.svg`, `/expui/fileTypes/jspx.svg`, `/icons/expui/fileTypes/jsx.svg`
- [ ] `/fileTypes/jupyter.svg`; also: `/expui/fileTypes/jupyter.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/jupyter.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/jupyter.svg`
- [ ] `/expui/fileTypes/perl.svg`
- [ ] `/fileTypes/regexp.svg`; also: `/expui/fileTypes/regexp.svg`
- [ ] `/expui/fileTypes/rst.svg`
- [ ] `/expui/fileTypes/swiftLang.svg`

## D15: File types and languages (2 of 2)

- [ ] `/expui/fileTypes/terraform.svg`
- [ ] `/fileTypes/wsdlFile.svg`; also: `/expui/fileTypes/wsdl.svg`
- [ ] `/fileTypes/xsdFile.svg`; also: `/expui/fileTypes/xsd.svg`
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
- [ ] `/icons/fileTypes/TSX.svg`; also: `/icons/expui/fileTypes/tsx.svg`
- [ ] `/icons/fileTypes/TsxTest.svg`; also: `/icons/expui/fileTypes/tsxTest.svg`
- [ ] `/icons/go.svg`; also: `/language/go.svg`, `/icons/expui/go.svg`
- [ ] `/icons/jest/jest.svg`; also: `/icons/expui/jest/jest.svg`, `/icons/fileTypes/jestSnapshot.svg`
- [ ] `/icons/rustMod.svg`; also: `/language/rust.svg`, `/icons/rustFile.svg`, `/icons/rustMain.svg`, `/icons/expui/rustFile.svg`
- [ ] `/icons/vue.svg`; also: `/expui/fileTypes/vue.svg`
- [ ] `/language/php.svg`; also: `/expui/language/php.svg`
- [ ] `/language/python.svg`; also: `/icons/com/jetbrains/python/parser/pythonFile.svg`, `/icons/com/jetbrains/python/parser/expui/python.svg`
- [ ] `/language/scala.svg`; also: `/expui/language/scala.svg`

## D16: Code With Me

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

## D17: Databases (1 of 4)

- [ ] `/icons/access_method.svg`; also: `/icons/expui/accessMethod.svg`
- [ ] `/icons/adapter_script.svg`; also: `/icons/expui/adapterScript.svg`
- [ ] `/icons/add-hover.svg` (10×10)
- [ ] `/icons/argument.svg`; also: `/icons/expui/argument.svg`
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
- [ ] `/icons/colDotIndex.svg`; also: `/icons/expui/columnDotIndex.svg`
- [ ] `/icons/colGoldBlueKey.svg`; also: `/icons/expui/columnGoldBlueKey.svg`
- [ ] `/icons/colGoldBlueKeyDot.svg`; also: `/icons/expui/columnGoldBlueKeyDot.svg`
- [ ] `/icons/colGoldBlueKeyDotIndex.svg`; also: `/icons/expui/columnGoldBlueKeyDotIndex.svg`
- [ ] `/icons/colGoldBlueKeyIndex.svg`; also: `/icons/expui/columnGoldBlueKeyIndex.svg`
- [ ] `/icons/colGoldKey.svg`; also: `/icons/expui/columnGoldKey.svg`
- [ ] `/icons/colGoldKeyDotIndex.svg`; also: `/icons/expui/columnGoldKeyDotIndex.svg`
- [ ] `/icons/colGoldKeyIndex.svg`; also: `/icons/expui/columnGoldKeyIndex.svg`
- [ ] `/icons/colGreyKey.svg`; also: `/icons/expui/columnGreyKey.svg`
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

## D18: Databases (2 of 4)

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
- [ ] `/icons/hashCluster.svg`; also: `/icons/expui/hashCluster.svg`
- [ ] `/icons/hashTable.svg`; also: `/icons/expui/hashTable.svg`
- [ ] `/icons/hashTableKey.svg`; also: `/icons/expui/hashTableKey.svg`
- [ ] `/icons/indexCluster.svg`; also: `/icons/expui/indexCluster.svg`
- [ ] `/icons/indexFun.svg`; also: `/icons/expui/indexFun.svg`
- [ ] `/icons/indexUniqueFun.svg`; also: `/icons/expui/indexFunUnique.svg`
- [ ] `/icons/jsonDocument.svg`; also: `/icons/expui/jsonDocument.svg`
- [ ] `/icons/jsonDocumentKey.svg`; also: `/icons/expui/jsonDocumentKey.svg`
- [ ] `/icons/level1.svg` (12×16)
- [ ] `/icons/level1_declared.svg`; also: `/icons/expui/levelOneDeclared.svg`

## D19: Databases (3 of 4)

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
- [ ] `/icons/locked.svg`; also: `/icons/expui/locked.svg`
- [ ] `/icons/lockUltimate.svg`; also: `/icons/expui/lockUltimate.svg`
- [ ] `/icons/expui/logOverlap.svg`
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
- [ ] `/icons/scheduledEvent.svg`; also: `/icons/expui/scheduledEvent.svg`

## D20: Databases (4 of 4)

- [ ] `/icons/scripting_script.svg`; also: `/icons/expui/scriptingScript.svg`
- [ ] `/icons/sequence.svg`; also: `/icons/expui/sequence.svg`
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

## D21: Terminal, web, markup and built-in tools (1 of 5)

- [ ] `/com/intellij/ws/rest/client/icons/http_requests_run_configuration.svg`; also: `/com/intellij/ws/rest/client/icons/expui/httpRequestsRunConfiguration.svg`
- [ ] `/com/intellij/ws/rest/client/icons/request.svg`
- [ ] `/icons.css/custom_property.svg`; also: `/icons/css/custom_property.svg`
- [ ] `/icons.css/pseudo-class.svg`; also: `/icons/css/pseudo-class.svg`
- [ ] `/icons.css/pseudo-element.svg`; also: `/icons/css/pseudo-element.svg`
- [ ] `/icons/addNote.svg`; also: `/icons/expui/addNote.svg`
- [ ] `/icons/agents/claude-code.svg`; also: `/icons/agentSetup/clients/claude.svg`
- [ ] `/icons/agents/codex.svg`; also: `/icons/agentSetup/clients/codex.svg`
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
- [ ] `/icons/custom_media.svg`

## D22: Terminal, web, markup and built-in tools (2 of 5)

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
- [ ] `/icons/freemarker-icon.svg`; also: `/icons/expui/freemarker.svg`
- [ ] `/icons/goToDeclaration.svg` (12×12)
- [ ] `/icons/goToImplementation.svg` (12×12)
- [ ] `/icons/Grazie.svg`; same name: `/icons/stroke/Grazie.svg`

## D23: Terminal, web, markup and built-in tools (3 of 5)

- [ ] `/icons/GrazieCloudProcessing.svg`; same name: `/icons/stroke/GrazieCloudProcessing.svg`
- [ ] `/icons/handlebars_icon.svg`; also: `/icons/expui/handlebars.svg`
- [ ] `/icons/hexSerial.svg`
- [ ] `/icons/high.svg`; also: `/icons/severityWarning.svg`
- [ ] `/icons/ideBrowser.svg`
- [ ] `/icons/imageGutter.svg` (12×12)
- [ ] `/icons/info.svg`; also: `/icons/severityNone.svg`; sister: emblems/info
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

## D24: Terminal, web, markup and built-in tools (4 of 5)

- [ ] `/icons/overrideProperty.svg` (14×14)
- [ ] `/icons/partiallyOverridden.svg` (12×12)
- [ ] `/icons/partiallyOverriding.svg` (12×12)
- [ ] `/icons/postcss.svg`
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

## D25: Terminal, web, markup and built-in tools (5 of 5)

- [ ] `/icons/swagger.svg`
- [ ] `/icons/tailwind_16.svg`
- [ ] `/icons/tailwindClass.svg`
- [ ] `/icons/tailwindDirective.svg`
- [ ] `/icons/toolbox_logo_large.svg` (24×24)
- [ ] `/icons/toolboxWelcome.svg` (20×20)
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

## D26: AI Assistant and Air (1 of 5)

- [ ] `/icons/acp.svg`
- [ ] `/icons/addToGit.svg`
- [ ] `/icons/addToQueueButtonAccent.svg`
- [ ] `/icons/addToQueueButtonDisabled.svg`
- [ ] `/icons/addToQueueMenuItem.svg`
- [ ] `/icons/agentSetup/agentSetup.svg`
- [ ] `/icons/agentSetup/clients/githubCopilot.svg`
- [ ] `/icons/agentSetup/clients/vscode.svg`
- [ ] `/icons/agentSetup/clients/windsurf.svg`
- [ ] `/icons/aiAssistantBlocked.svg`
- [ ] `/icons/expui/applyCode.svg`
- [ ] `/icons/assistantResponse.svg`
- [ ] `/icons/attachSchema.svg`
- [ ] `/icons/bypassPermissionsWarning.svg`
- [ ] `/icons/chatToolWindowClosed.svg` (20×20)
- [ ] `/icons/chatToolWindowOpened.svg` (20×20)
- [ ] `/icons/chevronAccent.svg`
- [ ] `/icons/chevronDisabled.svg`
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
- [ ] `/icons/featureDocs.svg`; also: `/icons/login/featureDocs.svg`, `/icons/expui/login/featureDocs.svg`
- [ ] `/icons/fixQueryProblems.svg`
- [ ] `/icons/folders/folderDimmed.svg`
- [ ] `/icons/folders/folderOpenedDimmed.svg`
- [ ] `/icons/full-line.svg`; also: `/icons/status-bar/full-line.svg`, `/icons/status-bar/next-edit.svg`
- [ ] `/icons/generateCommitMessage.svg`
- [ ] `/icons/goal.svg`
- [ ] `/icons/grazie.svg`

## D27: AI Assistant and Air (2 of 5)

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
- [ ] `/icons/megachat.svg`; also: `/icons/megachat@20x20.svg`
- [ ] `/icons/mobile/androidDevice.svg`
- [ ] `/icons/mobile/iPhoneDevice.svg`
- [ ] `/icons/mobile/remoteControlConnected.svg` (20×16)
- [ ] `/icons/mobile/remoteControlLost.svg`
- [ ] `/icons/mobile/remoteControlOff.svg`
- [ ] `/icons/opencode.svg`; also: `/icons/opencodeGray.svg`
- [ ] `/icons/openInNewSession.svg`
- [ ] `/icons/openInWeb.svg`
- [ ] `/icons/openRouter.svg`
- [ ] `/icons/pi.svg`
- [ ] `/icons/plan.svg`

## D28: AI Assistant and Air (3 of 5)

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
- [ ] `/images/nes/LikeSelected.svg`
- [ ] `/resharper/AIChat/AddHeaderDropdown16.svg`
- [ ] `/resharper/AIChat/AddOther16.svg`
- [ ] `/resharper/AIChat/AIColorHoverIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/AIColorPressedIcons12.svg` (12×12); same name: `/resharper/AIChat/AIColorPressedIcons16.svg`
- [ ] `/resharper/AIChat/AIColorRestIcons12.svg` (12×12)
- [ ] `/resharper/AIChat/AIMessagesDisliked16.svg`
- [ ] `/resharper/AIChat/AIMessagesLiked16.svg`
- [ ] `/resharper/AIChat/AIWelcome72.svg`
- [ ] `/resharper/AIChat/AskAIChevronLeftDisabled.svg` (24×24)
- [ ] `/resharper/AIChat/AskAIChevronLeftEnabled.svg` (24×24)
- [ ] `/resharper/AIChat/AskAIChevronRightDisabled.svg` (24×24)

## D29: AI Assistant and Air (4 of 5)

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
- [ ] `/resharper/AIChat/GitIcons16.svg`
- [ ] `/resharper/AIChat/HelpOther16.svg`

## D30: AI Assistant and Air (5 of 5)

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
- [ ] `/resharper/AIChat/SendInput24.svg`
- [ ] `/resharper/AIChat/SettingsMenu20.svg`
- [ ] `/resharper/AIChat/UndoPrompts16.svg`
- [ ] `/resharper/AIChat/UpSnippet12.svg`
- [ ] `/resharper/AIChat/WarningIcons16.svg`
- [ ] `/resharper/Common/Bulb.svg`; also: `/resharper/AIChat/SmartMode.svg`, `/resharper/expui/Common/Bulb.svg`, `/resharper/expui/AIChat/SmartMode.svg`
- [ ] `/resharper/Common/ReSharperLogo.svg`; also: `/resharper/AIChat/ReSharper16x16.svg`, `/resharper/Services/ReSharperServices16x16.svg`

## D31: Rider (1 of 5)

- [ ] `/icons/columnTypes/boolType.svg`; also: `/rider/debugger/table_view_boolType.svg`
- [ ] `/icons/columnTypes/numericType.svg`; also: `/rider/debugger/table_view_numericType.svg`
- [ ] `/icons/columnTypes/objectType.svg`; also: `/rider/debugger/table_view_objectType.svg`
- [ ] `/icons/columnTypes/stringType.svg`; also: `/rider/debugger/table_view_stringType.svg`
- [ ] `/icons/columnTypes/temporalType.svg`; also: `/rider/debugger/table_view_dateTimeType.svg`
- [ ] `/icons/Fsharp.svg`; also: `/expui/icons/Fsharp.svg`, `/resharper/ProjectModel/Fsharp.svg`, `/resharper/expui/ProjectModel/Fsharp.svg`
- [ ] `/icons/FsharpScript.svg`; also: `/expui/icons/FsharpScript.svg`, `/resharper/ProjectModel/FsharpScript.svg`, `/resharper/expui/ProjectModel/FsharpScript.svg`
- [ ] `/icons/FsharpSignature.svg` (16×16.08); also: `/expui/icons/FsharpSignature.svg`, `/resharper/ProjectModel/FsharpSignature.svg`, `/resharper/expui/ProjectModel/FsharpSignature.svg`
- [ ] `/icons/GDScript.svg`
- [ ] `/icons/Godot.svg`; also: `/resharper/Icons/Godot.svg`
- [ ] `/icons/Logo/Noesis.svg`; also: `/icons/Logo/expui/Noesis.svg`
- [ ] `/icons/toolWindowRenderdoc.svg` (13×13); also: `/icons/expui/toolWindowRenderdoc.svg`, `/icons/expui/toolWindowRenderdoc@20x20.svg`
- [ ] `/icons/welcome/welcomeTerminal.svg`
- [ ] `/resharper/DatabaseProjects/TemplateDatabaseFile.svg`; also: `/resharper/expui/DatabaseProjects/TemplateDatabaseFile.svg`
- [ ] `/resharper/DatabaseProjects/TemplatePublishDatabaseFile.svg`; also: `/resharper/expui/DatabaseProjects/TemplatePublishDatabaseFile.svg`
- [ ] `/resharper/DpaCore/Process.svg`; also: `/resharper/expui/DpaCore/Process.svg`, `/rider/inspections/issueGroupProject.svg`, `/rider/expui/inspections/issueGroupProject.svg`
- [ ] `/resharper/Logo/Unity.svg`; also: `/expui/resharper/Logo/Unity.svg`, `/resharper/expui/Logo/Unity.svg`, `/resharper/PsiSymbols/UnityHint.svg`, `/resharper/Toolbar/UnityToolbar.svg`, `/resharper/UnityGutter/UnityLogo.svg`, `/resharper/UnityFileType/FileUnity.svg`, `/expui/resharper/Toolbar/UnityToolbar.svg`, `/resharper/expui/PsiSymbols/UnityHint.svg`, `/resharper/expui/UnityGutter/UnityLogo.svg`, `/expui/resharper/UnityFileType/FileUnity.svg`, `/resharper/expui/UnityFileType/FileUnity.svg`, `/expui/resharper/Logo/Unity@20x20.svg`, `/expui/resharper/Toolbar/UnityToolbar@20x20.svg`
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
- [ ] `/resharper/UnityObjectType/UsageAnimationClip.svg`; also: `/expui/resharper/UnityObjectType/UsageAnimationClip.svg`
- [ ] `/resharper/UnityObjectType/UsageAnimatorState.svg`; also: `/expui/resharper/UnityObjectType/UsageAnimatorState.svg`
- [ ] `/resharper/UnityObjectType/UsageAnimatorStateMachine.svg`; also: `/expui/resharper/UnityObjectType/UsageAnimatorStateMachine.svg`
- [ ] `/resharper/YamlFileType/FileYaml.svg`; also: `/expui/resharper/YamlFileType/FileYaml.svg`
- [ ] `/rider/actions/compileLive.svg`; also: `/rider/expui/actions/compileLive.svg`, `/rider/expui/actions/compileLive@20x20.svg`

## D32: Rider (2 of 5)

- [ ] `/rider/actions/groupByKind.svg`; also: `/rider/expui/actions/groupByKind.svg`, `/resharper/ServicesNavigation/Kind.svg`, `/resharper/expui/ServicesNavigation/Kind.svg`
- [ ] `/rider/actions/menu-openSolution.svg`
- [ ] `/rider/actions/OpenInXcode.svg`; also: `/rider/expui/actions/OpenInXcode.svg`
- [ ] `/rider/actions/showLog.svg`; also: `/rider/expui/actions/showLog.svg`
- [ ] `/rider/actions/solutionAnalysis.svg`; same name: `/resharper/SolutionAnalysis/SolutionAnalysis.svg`, `/rider/toolwindows/toolWindowSolutionWideAnalysis.svg`, `/resharper/expui/SolutionAnalysis/SolutionAnalysis.svg`, `/rider/expui/toolwindows/toolWindowSolutionWideAnalysis.svg`, `/rider/expui/toolwindows/toolWindowSolutionWideAnalysis@20x20.svg`
- [ ] `/rider/actions/solutionAnalysisOff.svg`; also: `/rider/expui/actions/solutionAnalysisOff.svg`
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
- [ ] `/rider/commandLineArgs/addArgument.svg`; also: `/rider/expui/commandLineArgs/addArgument.svg`
- [ ] `/rider/commandLineArgs/addValue.svg`; also: `/rider/expui/commandLineArgs/addValue.svg`
- [ ] `/rider/databaseProjectToolWindow.svg` (13×13); also: `/rider/expui/databaseProjectToolWindow.svg`, `/rider/expui/databaseProjectToolWindow@20x20.svg`
- [ ] `/rider/debugger/db_add_breakpoint.svg` (12×12)
- [ ] `/rider/debugger/db_cant_add_breakpoint.svg` (12×12)
- [ ] `/rider/debugger/debugger.svg`
- [ ] `/rider/debugger/external.svg`
- [ ] `/rider/debugger/followupStatement.svg`
- [ ] `/rider/debugger/frameAsync.svg` (19×12); also: `/rider/expui/debugger/frameAsync.svg`
- [ ] `/rider/debugger/frameAsyncEnumerable.svg` (19×12); also: `/rider/expui/debugger/frameAsyncEnumerable.svg`
- [ ] `/rider/debugger/frameBreakpoint.svg` (19×12); also: `/rider/expui/debugger/frameBreakpoint.svg`
- [ ] `/rider/debugger/frameEnumerable.svg` (19×12); also: `/rider/expui/debugger/frameEnumerable.svg`
- [ ] `/rider/debugger/frameException.svg` (19×12); also: `/rider/expui/debugger/frameException.svg`
- [ ] `/rider/debugger/frameLambda.svg` (19×12); also: `/rider/expui/debugger/frameLambda.svg`
- [ ] `/rider/debugger/frameNative.svg` (19×12); also: `/rider/expui/debugger/frameNative.svg`
- [ ] `/rider/debugger/frameRegular.svg` (19×12); also: `/rider/expui/debugger/frameRegular.svg`
- [ ] `/rider/debugger/Immediate.svg`
- [ ] `/rider/debugger/muteOtherBreakpoints.svg`; also: `/rider/expui/debugger/muteOtherBreakpoints.svg`
- [ ] `/rider/debugger/nextAndFollowupStatement.svg`
- [ ] `/rider/debugger/nextStatement.svg`; also: `/rider/expui/debugger/nextStatement.svg`
- [ ] `/rider/debugger/predictedException.svg`
- [ ] `/rider/debugger/predictedExceptionInline.svg` (12×12)
- [ ] `/rider/debugger/predictedFlow.svg`

## D33: Rider (3 of 5)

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
- [ ] `/rider/debugger/taskBlocked.svg`; also: `/rider/expui/debugger/taskBlocked.svg`
- [ ] `/rider/debugger/taskDeadlocked.svg`; also: `/rider/expui/debugger/taskDeadlocked.svg`
- [ ] `/rider/debugger/typeGroup.svg`
- [ ] `/rider/debugger/typeVariable.svg`
- [ ] `/rider/Diagramming/aggregation.svg`; also: `/rider/expui/Diagramming/aggregation.svg`; sister: actions/uml/aggregation
- [ ] `/rider/Diagramming/inheritance.svg`; also: `/rider/expui/Diagramming/inheritance.svg`
- [ ] `/rider/Diagramming/injection.svg`; also: `/rider/expui/Diagramming/injection.svg`
- [ ] `/rider/Diagramming/MetricDisplay.svg`; also: `/resharper/Diagramming/MetricDisplay.svg`, `/rider/expui/Diagramming/MetricDisplay.svg`, `/resharper/expui/Diagramming/MetricDisplay.svg`
- [ ] `/rider/Diagramming/returnType.svg`; also: `/rider/expui/Diagramming/returnType.svg`
- [ ] `/rider/Diagramming/TransitiveEdges.svg`; also: `/resharper/Diagramming/TransitiveEdges.svg`, `/rider/expui/Diagramming/TransitiveEdges.svg`, `/resharper/expui/Diagramming/TransitiveEdges.svg`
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
- [ ] `/rider/fileTypes/folderVSCode.svg`; also: `/rider/expui/fileTypes/folderVSCode.svg`
- [ ] `/rider/gdScript/completion.svg`; also: `/rider/expui/gdScript/completion.svg`; sister: actions/code/completion
- [ ] `/rider/general/CollateIndicator.svg`
- [ ] `/rider/general/dependencies.svg`; also: `/rider/expui/general/dependencies.svg`
- [ ] `/rider/general/dotUltimate.svg`; also: `/rider/expui/general/dotUltimate.svg`, `/rider/expui/general/dotUltimate@20x20.svg`
- [ ] `/rider/general/inspectionsUnknown.svg`
- [ ] `/rider/general/noDevice.svg`; also: `/rider/expui/general/noDevice.svg`, `/rider/expui/general/noDevice@20x20.svg`
- [ ] `/rider/graph/fitSelected.svg`; also: `/icons/parallelStacks/fitSelected.svg`

## D34: Rider (4 of 5)

- [ ] `/rider/inspections/issueGroupCategory.svg`; also: `/rider/expui/inspections/issueGroupCategory.svg`
- [ ] `/rider/inspections/issueGroupFile.svg`; also: `/rider/expui/inspections/issueGroupFile.svg`
- [ ] `/rider/inspections/issueGroupSolutionFolder.svg`; also: `/rider/expui/inspections/issueGroupSolutionFolder.svg`
- [ ] `/rider/inspections/issueGroupType.svg`; also: `/rider/expui/inspections/issueGroupType.svg`
- [ ] `/rider/ios/RemoteAgent.svg`; also: `/rider/expui/ios/RemoteAgent.svg`
- [ ] `/rider/ios/RemoteAgentOff.svg`; also: `/rider/expui/ios/RemoteAgentOff.svg`
- [ ] `/rider/nodes/FolderClaude.svg`; also: `/rider/expui/nodes/FolderClaude.svg`
- [ ] `/rider/nodes/FolderFilter.svg`; also: `/rider/expui/nodes/FolderFilter.svg`
- [ ] `/rider/nuget/downgrade.svg`; sister: emblems/downgrade
- [ ] `/rider/pencils/Pencils.svg`; also: `/rider/expui/pencils/Pencils.svg`
- [ ] `/rider/pencils/Pencils0Pressed.svg`; also: `/rider/expui/pencils/Pencils0Pressed.svg`
- [ ] `/rider/pencils/Pencils0Regular.svg`; also: `/rider/expui/pencils/Pencils0Regular.svg`
- [ ] `/rider/pencils/Pencils1Pressed.svg`; also: `/rider/expui/pencils/Pencils1Pressed.svg`
- [ ] `/rider/pencils/Pencils1Regular.svg`; also: `/rider/expui/pencils/Pencils1Regular.svg`
- [ ] `/rider/pencils/Pencils2Pressed.svg`; also: `/rider/expui/pencils/Pencils2Pressed.svg`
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
- [ ] `/rider/roslyn/RoslynStatusIssues.svg`; also: `/rider/expui/roslyn/RoslynStatusIssues.svg`
- [ ] `/rider/roslyn/RoslynStatusOff.svg`; also: `/rider/expui/roslyn/RoslynStatusOff.svg`
- [ ] `/rider/roslyn/RoslynStatusUpdate.svg`; also: `/rider/expui/roslyn/RoslynStatusUpdate.svg`
- [ ] `/rider/roslyn/RoslynStatusUpdateIssues.svg`; also: `/rider/expui/roslyn/RoslynStatusUpdateIssues.svg`
- [ ] `/rider/runConfigurations/coreDumpDotNet.svg`; also: `/rider/expui/runConfigurations/coreDumpDotNet.svg`
- [ ] `/rider/runConfigurations/coreDumpNative.svg`; also: `/rider/expui/runConfigurations/coreDumpNative.svg`
- [ ] `/rider/runConfigurations/monoRemote.svg`; also: `/rider/expui/runConfigurations/monoRemote.svg`
- [ ] `/rider/runConfigurations/staticMethod.svg`; also: `/rider/expui/runConfigurations/staticMethod.svg`
- [ ] `/rider/runConfigurations/Uproject.svg`; also: `/rider/expui/runConfigurations/Uproject.svg`
- [ ] `/rider/runConfigurations/xamarinApple.svg`; also: `/rider/expui/runConfigurations/xamarinApple.svg`
- [ ] `/rider/schemaComparison/compare.svg`; also: `/rider/expui/schemaComparison/compare.svg`
- [ ] `/rider/schemaComparison/elementCreate.svg`; also: `/rider/expui/schemaComparison/elementCreate.svg`
- [ ] `/rider/schemaComparison/elementDelete.svg`; also: `/rider/expui/schemaComparison/elementDelete.svg`
- [ ] `/rider/schemaComparison/elementGeneric.svg`; also: `/rider/expui/schemaComparison/elementGeneric.svg`
- [ ] `/rider/schemaComparison/elementSame.svg`; also: `/rider/expui/schemaComparison/elementSame.svg`
- [ ] `/rider/schemaComparison/elementUpdate.svg`; also: `/rider/expui/schemaComparison/elementUpdate.svg`
- [ ] `/rider/schemaComparison/fileSchemaComp.svg`; also: `/rider/schemaComparison/fileDataTierApp.svg`, `/rider/expui/schemaComparison/fileSchemaComp.svg`, `/rider/expui/schemaComparison/fileDataTierApp.svg`

## D35: Rider (5 of 5)

- [ ] `/rider/schemaComparison/showEqual.svg`; also: `/rider/expui/schemaComparison/showEqual.svg`
- [ ] `/rider/schemaComparison/showUnsupported.svg`; also: `/rider/expui/schemaComparison/showUnsupported.svg`
- [ ] `/rider/templates/formsApp.svg`; also: `/rider/expui/templates/formsApp.svg`
- [ ] `/rider/templates/TemplateAndroidApp.svg`; also: `/rider/expui/templates/TemplateAndroidApp.svg`
- [ ] `/rider/templates/TemplateAngular.svg`; also: `/rider/expui/templates/TemplateAngular.svg`
- [ ] `/rider/templates/TemplateAppleApp.svg`; also: `/rider/expui/templates/TemplateAppleApp.svg`
- [ ] `/rider/templates/TemplateBlazor.svg`; also: `/rider/expui/templates/TemplateBlazor.svg`
- [ ] `/rider/templates/TemplateClassLibrary.svg`; also: `/rider/expui/templates/TemplateClassLibrary.svg`
- [ ] `/rider/templates/TemplateConsoleApp.svg`; also: `/rider/expui/templates/TemplateConsoleApp.svg`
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
- [ ] `/rider/toolwindows/toolwindowEFCore.svg` (13×13); also: `/rider/expui/toolwindows/toolwindowEFCore.svg`, `/rider/expui/toolwindows/toolwindowEFCore@20x20.svg`
- [ ] `/rider/toolwindows/toolWindowUnreal.svg` (13×13)
- [ ] `/rider/toolwindows/toolwindowUnrealBuildTool.svg` (13×13); also: `/rider/expui/toolwindows/toolwindowUnrealBuildTool.svg`, `/rider/expui/toolwindows/toolwindowUnrealBuildTool@20x20.svg`
- [ ] `/rider/toolwindows/toolWindowWPFPreview.svg` (13×13)
- [ ] `/rider/unitTesting/abbreviatePackageNames.svg`; also: `/rider/expui/unitTesting/abbreviatePackageNames.svg`
- [ ] `/rider/unreal/newClass.svg`; also: `/rider/unreal/connectionStatus.svg`
- [ ] `/rider/welcome/csharpSingleFileApp.svg` (24×24); also: `/rider/expui/welcome/csharpSingleFileApp.svg`; same name: `/rider/fileTypes/csharpSingleFileApp.svg`, `/rider/expui/fileTypes/csharpSingleFileApp.svg`
- [ ] `/rider/welcome/open.svg` (24×24); also: `/rider/expui/welcome/open.svg`
- [ ] `/rider/wizard/resharper.svg` (20×20); also: `/transferSettings/resharper.svg`

## D36: ReSharper: symbols, projects and files (1 of 7)

- [ ] `/resharper/AssemblyExplorer/AddNugetPackage.svg`; also: `/resharper/expui/AssemblyExplorer/AddNugetPackage.svg`
- [ ] `/resharper/AssemblyExplorer/AddProcess.svg`; also: `/resharper/expui/AssemblyExplorer/AddProcess.svg`
- [ ] `/resharper/AssemblyExplorer/AssembliesDiff.svg`; also: `/resharper/expui/AssemblyExplorer/AssembliesDiff.svg`
- [ ] `/resharper/AssemblyExplorer/AssemblyBroken.svg`
- [ ] `/resharper/AssemblyExplorer/AssemblyDiff.svg`; also: `/resharper/expui/AssemblyExplorer/AssemblyDiff.svg`
- [ ] `/resharper/AssemblyExplorer/AssemblyExplorerToolWindow.svg`; also: `/resharper/expui/AssemblyExplorer/AssemblyExplorerToolWindow.svg`
- [ ] `/resharper/AssemblyExplorer/DiffAdded.svg`; also: `/resharper/expui/AssemblyExplorer/DiffAdded.svg`
- [ ] `/resharper/AssemblyExplorer/DiffChanged.svg`; also: `/resharper/expui/AssemblyExplorer/DiffChanged.svg`
- [ ] `/resharper/AssemblyExplorer/DiffRemoved.svg`; also: `/resharper/expui/AssemblyExplorer/DiffRemoved.svg`
- [ ] `/resharper/AssemblyExplorer/DiffSame.svg`; also: `/resharper/expui/AssemblyExplorer/DiffSame.svg`
- [ ] `/resharper/AssemblyExplorer/DocumentBitmap.svg`
- [ ] `/resharper/AssemblyExplorer/DocumentContainer.svg`
- [ ] `/resharper/AssemblyExplorer/FolderDiff.svg`; also: `/resharper/expui/AssemblyExplorer/FolderDiff.svg`
- [ ] `/resharper/AssemblyExplorer/FolderUnloaded.svg`
- [ ] `/resharper/AssemblyExplorer/LibraryAdd.svg`
- [ ] `/resharper/AssemblyExplorer/NugetFolderDiff.svg`; also: `/resharper/expui/AssemblyExplorer/NugetFolderDiff.svg`
- [ ] `/resharper/AssemblyExplorer/NugetFolderUnloaded.svg`; also: `/resharper/expui/AssemblyExplorer/NugetFolderUnloaded.svg`
- [ ] `/resharper/AssemblyExplorer/Produce.svg`
- [ ] `/resharper/AssemblyExplorer/ProjectGeneration.svg`; also: `/resharper/expui/AssemblyExplorer/ProjectGeneration.svg`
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
- [ ] `/resharper/Databases/SqlFile.svg`; also: `/resharper/expui/Databases/SqlFile.svg`
- [ ] `/resharper/Databases/SqlForeignKey.svg`; also: `/resharper/expui/Databases/SqlForeignKey.svg`
- [ ] `/resharper/Databases/SqlFunction.svg`; also: `/resharper/expui/Databases/SqlFunction.svg`

## D37: ReSharper: symbols, projects and files (2 of 7)

- [ ] `/resharper/Databases/SqlKey.svg`; also: `/resharper/expui/Databases/SqlKey.svg`
- [ ] `/resharper/Databases/SqlKeyword.svg`; also: `/resharper/expui/Databases/SqlKeyword.svg`
- [ ] `/resharper/Databases/SqlSchema.svg`; also: `/resharper/expui/Databases/SqlSchema.svg`
- [ ] `/resharper/Databases/SqlTable.svg`; also: `/resharper/expui/Databases/SqlTable.svg`
- [ ] `/resharper/Databases/SqlView.svg`; also: `/resharper/expui/Databases/SqlView.svg`
- [ ] `/resharper/DotCover/FilterEditorEdit.svg`; also: `/resharper/LiveTemplates/EditTemplate.svg`
- [ ] `/resharper/DotTraceCore/Filters.svg`; also: `/resharper/LiveTemplates/FilterLiveTemplate.svg`, `/resharper/SolBuilderDuo/SolBuilderDuoEventsViewFilter.svg`
- [ ] `/resharper/ExternalSources/AttribSecurity.svg`
- [ ] `/resharper/ExternalSources/ClassInfo.svg`
- [ ] `/resharper/ExternalSources/ClassNested.svg`
- [ ] `/resharper/ExternalSources/DecompiledSources.svg`
- [ ] `/resharper/ExternalSources/EventMap.svg`
- [ ] `/resharper/ExternalSources/ExternalSources.svg`; also: `/resharper/expui/ExternalSources/ExternalSources.svg`, `/resharper/FeaturesFinding/SourceBrowserOptionsPage.svg`, `/resharper/expui/FeaturesFinding/SourceBrowserOptionsPage.svg`
- [ ] `/resharper/ExternalSources/FieldInfo.svg`
- [ ] `/resharper/ExternalSources/GenerationLog.svg`; also: `/resharper/UnitTestingFeature/SessionLog.svg`, `/resharper/expui/ExternalSources/GenerationLog.svg`, `/resharper/expui/UnitTestingFeature/SessionLog.svg`
- [ ] `/resharper/ExternalSources/Generic.svg`
- [ ] `/resharper/ExternalSources/GenericConstraint.svg`
- [ ] `/resharper/ExternalSources/GenericMethod.svg`
- [ ] `/resharper/ExternalSources/Guid.svg`
- [ ] `/resharper/ExternalSources/Header.svg`
- [ ] `/resharper/ExternalSources/HeaderField.svg`
- [ ] `/resharper/ExternalSources/Marshalling.svg`
- [ ] `/resharper/ExternalSources/Mask.svg`
- [ ] `/resharper/ExternalSources/MetadataView.svg`
- [ ] `/resharper/ExternalSources/MethodImpl.svg`
- [ ] `/resharper/ExternalSources/MethodInfo.svg`
- [ ] `/resharper/ExternalSources/MethodNative.svg`
- [ ] `/resharper/ExternalSources/MethodSpecial.svg`
- [ ] `/resharper/ExternalSources/NativeModuleReference.svg`
- [ ] `/resharper/ExternalSources/OptionSelected.svg`
- [ ] `/resharper/ExternalSources/OptionUnselected.svg`
- [ ] `/resharper/ExternalSources/PropertyMap.svg`
- [ ] `/resharper/ExternalSources/Resource.svg`
- [ ] `/resharper/ExternalSources/SourcesFromSymbolFiles.svg`; also: `/resharper/expui/ExternalSources/SourcesFromSymbolFiles.svg`
- [ ] `/resharper/ExternalSources/StreamRoot.svg`
- [ ] `/resharper/FeaturesWebOptions/JsOptionPage.svg`; also: `/resharper/FeaturesWebOptions/Js2OptionPage.svg`, `/resharper/LiveTemplatesJavaScripts/ScopeJS.svg`, `/resharper/expui/FeaturesWebOptions/JsOptionPage.svg`, `/resharper/expui/FeaturesWebOptions/Js2OptionPage.svg`, `/resharper/expui/LiveTemplatesJavaScripts/ScopeJS.svg`
- [ ] `/resharper/FeaturesWebOptions/TsOptionPage.svg`; also: `/resharper/expui/FeaturesWebOptions/TsOptionPage.svg`, `/resharper/LiveTemplatesJavaScripts/ScopeTypeScript.svg`, `/resharper/expui/LiveTemplatesJavaScripts/ScopeTypeScript.svg`
- [ ] `/resharper/FileLayout/Body.svg`; also: `/resharper/DotCover/FilterEditorMethod.svg`
- [ ] `/resharper/FileLayout/Composition.svg`; sister: actions/uml/composition
- [ ] `/resharper/FileLayout/DependencyProperty.svg`

## D38: ReSharper: symbols, projects and files (3 of 7)

- [ ] `/resharper/FileLayout/DependencyPropertySnippet.svg`
- [ ] `/resharper/FileLayout/Entry.svg`
- [ ] `/resharper/FileLayout/EntryTag.svg`; also: `/resharper/PsiJavaScript/JsLabel.svg`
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
- [ ] `/resharper/Options/ExportLayer2.svg`; also: `/resharper/LiveTemplates/ExportLiveTemplate.svg`
- [ ] `/resharper/ProjectModel/CsharpLegacyProject.svg`; also: `/resharper/expui/ProjectModel/CsharpLegacyProject.svg`
- [ ] `/resharper/ProjectModel/DatabaseProjectFolder.svg`; also: `/resharper/expui/ProjectModel/DatabaseProjectFolder.svg`
- [ ] `/resharper/ProjectModel/DatabaseReference.svg`; also: `/resharper/expui/ProjectModel/DatabaseReference.svg`
- [ ] `/resharper/ProjectModel/DependentProjectInactive.svg`; also: `/resharper/expui/ProjectModel/DependentProjectInactive.svg`
- [ ] `/resharper/ProjectModel/DotNetLegacy.svg`; also: `/resharper/expui/ProjectModel/DotNetLegacy.svg`
- [ ] `/resharper/ProjectModel/DotNetLegacyProject.svg`; also: `/resharper/expui/ProjectModel/DotNetLegacyProject.svg`
- [ ] `/resharper/ProjectModel/FolderTizen.svg`; also: `/resharper/expui/ProjectModel/FolderTizen.svg`

## D39: ReSharper: symbols, projects and files (4 of 7)

- [ ] `/resharper/ProjectModel/FsharpCoreProject.svg`; also: `/resharper/expui/ProjectModel/FsharpCoreProject.svg`
- [ ] `/resharper/ProjectModel/FsharpLegacyProject.svg`; also: `/resharper/expui/ProjectModel/FsharpLegacyProject.svg`
- [ ] `/resharper/ProjectModel/FsharpProject.svg`; also: `/resharper/expui/ProjectModel/FsharpProject.svg`
- [ ] `/resharper/ProjectModel/SourceGenerator.svg`; also: `/resharper/expui/ProjectModel/SourceGenerator.svg`
- [ ] `/resharper/ProjectModel/SQLVariable.svg`; also: `/resharper/expui/ProjectModel/SQLVariable.svg`
- [ ] `/resharper/ProjectModel/SQLVariablesFolder.svg`; also: `/resharper/expui/ProjectModel/SQLVariablesFolder.svg`
- [ ] `/resharper/ProjectModel/VbasicCoreProject.svg`; also: `/resharper/expui/ProjectModel/VbasicCoreProject.svg`
- [ ] `/resharper/ProjectModel/VbasicLegacyProject.svg`; also: `/resharper/expui/ProjectModel/VbasicLegacyProject.svg`
- [ ] `/resharper/ProjectModel/VbasicProj.svg`; also: `/resharper/expui/ProjectModel/VbasicProj.svg`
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
- [ ] `/resharper/PsiBuildScripts/UsingTask.svg`
- [ ] `/resharper/PsiCSharp/AllParameters.svg`; also: `/resharper/expui/PsiCSharp/AllParameters.svg`
- [ ] `/resharper/PsiCSharp/CSharpIndexer.svg`; also: `/resharper/expui/PsiCSharp/CSharpIndexer.svg`
- [ ] `/resharper/PsiCSharp/LocalFunction.svg`; also: `/resharper/expui/PsiCSharp/LocalFunction.svg`
- [ ] `/resharper/PsiCss/CssAtRule.svg`
- [ ] `/resharper/PsiCss/CssClass.svg`
- [ ] `/resharper/PsiCss/CssFunction.svg`
- [ ] `/resharper/PsiCss/CssId.svg`
- [ ] `/resharper/PsiCss/CssProperty.svg`
- [ ] `/resharper/PsiCss/CssPropertyValue.svg`
- [ ] `/resharper/PsiCss/CssPseudoElement.svg`
- [ ] `/resharper/PsiCss/CssRuleset.svg`
- [ ] `/resharper/PsiCss/CssRuleset2.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/Analyze.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/Analyze.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/ExpandHaircomb.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/ExpandHaircomb.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/FindSymbolsExternalToScope.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/FindSymbolsExternalToScope.svg`

## D40: ReSharper: symbols, projects and files (5 of 7)

- [ ] `/resharper/PsiFeaturesUnsorted/Generate.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/Generate.svg`, `/resharper/PsiFeaturesUnsorted/GenerateQuickFix.svg`, `/resharper/expui/PsiFeaturesUnsorted/GenerateQuickFix.svg`, `/resharper/PsiFeaturesUnsorted/FuncZoneGenerateQuickFix.svg`, `/resharper/expui/PsiFeaturesUnsorted/FuncZoneGenerateQuickFix.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/LangInjection.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/LangInjection.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/LangInjectionOff.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/LangInjectionOff.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/Navigate.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/Navigate.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/NavigateToSource.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/NavigateToSource.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/OverrideOptions.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/OverrideOptions.svg`
- [ ] `/resharper/PsiFeaturesUnsorted/OverrideOptionsBack.svg`; also: `/resharper/expui/PsiFeaturesUnsorted/OverrideOptionsBack.svg`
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

## D41: ReSharper: symbols, projects and files (6 of 7)

- [ ] `/resharper/PsiResx/ResxAssembly.svg`
- [ ] `/resharper/PsiResx/ResxBlobValue.svg`
- [ ] `/resharper/PsiResx/ResxData.svg`
- [ ] `/resharper/PsiResx/ResxFileRefValue.svg`
- [ ] `/resharper/PsiResx/ResxHeader.svg`
- [ ] `/resharper/PsiResx/ResxRoot.svg`
- [ ] `/resharper/PsiServices/Empty.svg`
- [ ] `/resharper/PsiServices/Hides.svg`; also: `/resharper/expui/PsiServices/Hides.svg`
- [ ] `/resharper/PsiServices/HidesAndImplements.svg`; also: `/resharper/expui/PsiServices/HidesAndImplements.svg`
- [ ] `/resharper/PsiServices/ImplementsOverDefault.svg`; also: `/resharper/PsiServices/ImplementsWithDefault.svg`, `/resharper/expui/PsiServices/ImplementsOverDefault.svg`, `/resharper/expui/PsiServices/ImplementsWithDefault.svg`
- [ ] `/resharper/PsiServices/QuasiImplements.svg`; also: `/resharper/expui/PsiServices/QuasiImplements.svg`
- [ ] `/resharper/PsiServices/TypeConversionHint.svg`
- [ ] `/resharper/PsiSymbols/AnonymousTypeProperty.svg`; also: `/resharper/expui/PsiSymbols/AnonymousTypeProperty.svg`
- [ ] `/resharper/PsiSymbols/DynamicMethod.svg`; also: `/resharper/expui/PsiSymbols/DynamicMethod.svg`
- [ ] `/resharper/PsiSymbols/DynamicProperty.svg`; also: `/resharper/expui/PsiSymbols/DynamicProperty.svg`
- [ ] `/resharper/PsiSymbols/FileShader.svg`; also: `/resharper/expui/PsiSymbols/FileShader.svg`
- [ ] `/resharper/PsiSymbols/GlobalFunction.svg`; also: `/resharper/expui/PsiSymbols/GlobalFunction.svg`
- [ ] `/resharper/PsiSymbols/GlobalVariable.svg`; also: `/resharper/expui/PsiSymbols/GlobalVariable.svg`
- [ ] `/resharper/PsiSymbols/Glsl.svg`; same name: `/resharper/expui/PsiSymbols/GLSL.svg`
- [ ] `/resharper/PsiSymbols/Hlsl.svg`; same name: `/resharper/expui/PsiSymbols/HLSL.svg`
- [ ] `/resharper/PsiSymbols/InterceptedCall.svg`; also: `/resharper/expui/PsiSymbols/InterceptedCall.svg`
- [ ] `/resharper/PsiSymbols/ModifiersLambda.svg`; also: `/resharper/expui/PsiSymbols/ModifiersLambda.svg`
- [ ] `/resharper/PsiSymbols/Operator.svg`; also: `/resharper/expui/PsiSymbols/Operator.svg`, `/resharper/StructuralSearch/Expression.svg`, `/resharper/expui/StructuralSearch/Expression.svg`
- [ ] `/resharper/PsiSymbols/Pipeline.svg`; also: `/resharper/expui/PsiSymbols/Pipeline.svg`
- [ ] `/resharper/PsiSymbols/Private.svg`; also: `/resharper/expui/PsiSymbols/Private.svg`
- [ ] `/resharper/PsiSymbols/PropertyWrite.svg`; also: `/resharper/expui/PsiSymbols/PropertyWrite.svg`
- [ ] `/resharper/PsiSymbols/Protected.svg`; also: `/resharper/expui/PsiSymbols/Protected.svg`
- [ ] `/resharper/PsiSymbols/Public.svg`; also: `/resharper/expui/PsiSymbols/Public.svg`
- [ ] `/resharper/PsiSymbols/ShaderGlsl.svg`; also: `/resharper/expui/PsiSymbols/ShaderGlsl.svg`
- [ ] `/resharper/PsiSymbols/ShaderHlsl.svg`; also: `/resharper/expui/PsiSymbols/ShaderHlsl.svg`
- [ ] `/resharper/PsiSymbols/ShaderPass.svg`; also: `/resharper/expui/PsiSymbols/ShaderPass.svg`
- [ ] `/resharper/PsiSymbols/SubShader.svg`; also: `/resharper/expui/PsiSymbols/SubShader.svg`
- [ ] `/resharper/PsiSymbols/SymbolUnitTestSet.svg`; also: `/resharper/expui/PsiSymbols/SymbolUnitTestSet.svg`
- [ ] `/resharper/PsiSymbols/Syntax.svg`; also: `/resharper/expui/PsiSymbols/Syntax.svg`
- [ ] `/resharper/PsiSymbols/SyntheticsGroup.svg`; also: `/resharper/expui/PsiSymbols/SyntheticsGroup.svg`
- [ ] `/resharper/PsiSymbols/SyntheticVariable.svg`; also: `/resharper/expui/PsiSymbols/SyntheticVariable.svg`
- [ ] `/resharper/PsiSymbols/Token.svg`; also: `/resharper/expui/PsiSymbols/Token.svg`
- [ ] `/resharper/PsiSymbols/TypeDef.svg`; also: `/resharper/expui/PsiSymbols/TypeDef.svg`
- [ ] `/resharper/PsiSymbols/Typeparameter.svg`; also: `/resharper/expui/PsiSymbols/Typeparameter.svg`
- [ ] `/resharper/PsiSymbols/Union.svg`; also: `/resharper/expui/PsiSymbols/Union.svg`

## D42: ReSharper: symbols, projects and files (7 of 7)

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

## D43: ReSharper: common, inspections and services (1 of 10)

- [ ] `/resharper/AlteringFeatu/DisplayAlphabetic.svg`
- [ ] `/resharper/AlteringFeatu/DisplayByType.svg`
- [ ] `/resharper/AlteringFeatu/FileHeaderText.svg`; also: `/resharper/expui/AlteringFeatu/FileHeaderText.svg`
- [ ] `/resharper/AlteringFeatu/GeneratedMembers.svg`; also: `/resharper/expui/AlteringFeatu/GeneratedMembers.svg`, `/resharper/FeaturesEnvironmentOptions/GeneratedCode.svg`, `/resharper/expui/FeaturesEnvironmentOptions/GeneratedCode.svg`
- [ ] `/resharper/AlteringFeatu/IconTriangle.svg`
- [ ] `/resharper/Bulb/BulbFrame.svg`
- [ ] `/resharper/Bulb/OptionsVS.svg`; also: `/resharper/Bulb/ContextActionVS.svg`, `/resharper/expui/Bulb/OptionsVS.svg`, `/resharper/expui/Bulb/ContextActionVS.svg`
- [ ] `/resharper/Bulb/RedBulb.svg`; also: `/resharper/expui/Bulb/RedBulb.svg`
- [ ] `/resharper/Bulb/RedBulbVS.svg`; also: `/resharper/expui/Bulb/RedBulbVS.svg`
- [ ] `/resharper/Bulb/YellowBulbVS.svg`; also: `/resharper/expui/Bulb/YellowBulbVS.svg`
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
- [ ] `/resharper/Common/AIMain12.svg` (12×12); same name: `/resharper/Common/AIMain16.svg`
- [ ] `/resharper/Common/AIMain12Disabled.svg` (12×12)
- [ ] `/resharper/Common/AIMenus12.svg` (12×12)
- [ ] `/resharper/Common/AIStatus16.svg`
- [ ] `/resharper/Common/Appearance.svg`; also: `/resharper/expui/Common/Appearance.svg`
- [ ] `/resharper/Common/Backward.svg`
- [ ] `/resharper/Common/BulbYellow.svg`
- [ ] `/resharper/Common/Cleanup.svg`; also: `/resharper/expui/Common/Cleanup.svg`
- [ ] `/resharper/Common/ClearSearch.svg`; also: `/resharper/expui/Common/ClearSearch.svg`
- [ ] `/resharper/Common/CloseTabStripItem.svg`; also: `/resharper/DotTraceCore/PlainListGroupByNone.svg`
- [ ] `/resharper/Common/Clr.svg`
- [ ] `/resharper/Common/ColorSelection16x16.svg`
- [ ] `/resharper/Common/Components.svg`; also: `/resharper/expui/Common/Components.svg`
- [ ] `/resharper/Common/CQRS.svg`; also: `/resharper/expui/Common/CQRS.svg`

## D44: ReSharper: common, inspections and services (2 of 10)

- [ ] `/resharper/Common/CreateBookmark.svg`
- [ ] `/resharper/Common/CreateUnitTest.svg`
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
- [ ] `/resharper/Common/FindWindow.svg`; also: `/resharper/expui/Common/FindWindow.svg`
- [ ] `/resharper/Common/GraphML.svg`
- [ ] `/resharper/Common/Hide.svg`
- [ ] `/resharper/Common/Hourglass.svg`; also: `/resharper/expui/Common/Hourglass.svg`
- [ ] `/resharper/Common/Ignore.svg`; also: `/resharper/expui/Common/Ignore.svg`, `/resharper/UnitTesting/StatusIgnored.svg`, `/resharper/expui/UnitTesting/StatusIgnored.svg`
- [ ] `/resharper/Common/Info.svg`; also: `/resharper/expui/Common/Info.svg`; sister: emblems/info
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
- [ ] `/resharper/Common/Save.svg`; also: `/resharper/expui/Common/Save.svg`; sister: actions/save/save
- [ ] `/resharper/Common/ScanText.svg`
- [ ] `/resharper/Common/SendDisabled.svg`
- [ ] `/resharper/Common/ShowOverflowTabStripItems.svg`

## D45: ReSharper: common, inspections and services (3 of 10)

- [ ] `/resharper/Common/ShowRecentTabStripItems.svg`
- [ ] `/resharper/Common/Substitute.svg`
- [ ] `/resharper/Common/SuggestRefactoring.svg`
- [ ] `/resharper/Common/TextSearch.svg`
- [ ] `/resharper/Common/ToolWindowDebug.svg`
- [ ] `/resharper/Common/TransparentNothing.svg`
- [ ] `/resharper/Common/Unpin.svg`; also: `/resharper/expui/Common/Unpin.svg`
- [ ] `/resharper/Common/UnpinnedTabStripItem.svg`
- [ ] `/resharper/Common/Warning5.svg`
- [ ] `/resharper/Common/XPS.svg`
- [ ] `/resharper/Daemon/Recursion.svg`; also: `/resharper/expui/Daemon/Recursion.svg`
- [ ] `/resharper/Daemon/RecursionInPartialCall.svg`; also: `/resharper/expui/Daemon/RecursionInPartialCall.svg`
- [ ] `/resharper/Daemon/RecursionProblematic.svg`; also: `/resharper/expui/Daemon/RecursionProblematic.svg`
- [ ] `/resharper/Debugger/ForceStepInto.svg`
- [ ] `/resharper/Dfa/DfaCollection.svg`
- [ ] `/resharper/Dfa/DfaFrom.svg`; also: `/resharper/expui/Dfa/DfaFrom.svg`
- [ ] `/resharper/Dfa/DfaLambda.svg`
- [ ] `/resharper/Dfa/DfaTo.svg`; also: `/resharper/expui/Dfa/DfaTo.svg`
- [ ] `/resharper/Diagramming/ArchScrollDown.svg`
- [ ] `/resharper/Diagramming/ArchScrollUp.svg`
- [ ] `/resharper/Diagramming/CollapseGraph.svg`
- [ ] `/resharper/Diagramming/DiagramTypeDependency.svg`; also: `/resharper/expui/Diagramming/DiagramTypeDependency.svg`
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

## D46: ReSharper: common, inspections and services (4 of 10)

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
- [ ] `/resharper/FeaturesInspections/Bookmarks.svg`

## D47: ReSharper: common, inspections and services (5 of 10)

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

## D48: ReSharper: common, inspections and services (6 of 10)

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
- [ ] `/resharper/Services/AnalyzeThis.svg`
- [ ] `/resharper/Services/Base.svg`; sister: actions/code/base
- [ ] `/resharper/Services/FileStorage.svg`
- [ ] `/resharper/Services/FileTemplate.svg`
- [ ] `/resharper/Services/FindResultsToolWindow.svg`
- [ ] `/resharper/Services/InspectionToolWindow.svg`
- [ ] `/resharper/Services/LiveTemplate.svg`; also: `/resharper/expui/Services/LiveTemplate.svg`
- [ ] `/resharper/Services/PointForExceptionsFromTracker.svg`; also: `/resharper/SolBuilderDuo/SolBuilderDuoRunningBuildWarning.svg`
- [ ] `/resharper/Services/PredefinedTemplates.svg`
- [ ] `/resharper/Services/Recursion2.svg`; also: `/resharper/expui/Services/Recursion2.svg`
- [ ] `/resharper/Services/RecursionInFeatures.svg`
- [ ] `/resharper/Services/ScopeGlobal.svg`
- [ ] `/resharper/Services/SharedSolutionTemplates.svg`
- [ ] `/resharper/Services/StackTraceExplorerToolWindow.svg`; also: `/resharper/expui/Services/StackTraceExplorerToolWindow.svg`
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

## D49: ReSharper: common, inspections and services (7 of 10)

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
- [ ] `/resharper/ServicesNavigation/UsageExtensionMethod.svg`; also: `/resharper/expui/ServicesNavigation/UsageExtensionMethod.svg`
- [ ] `/resharper/ServicesNavigation/UsageIniFile.svg`; also: `/resharper/expui/ServicesNavigation/UsageIniFile.svg`
- [ ] `/resharper/ServicesNavigation/UsageInterface.svg`; also: `/resharper/expui/ServicesNavigation/UsageInterface.svg`
- [ ] `/resharper/ServicesNavigation/UsageInUsings.svg`; also: `/resharper/expui/ServicesNavigation/UsageInUsings.svg`
- [ ] `/resharper/ServicesNavigation/UsageInvocation.svg`; also: `/resharper/expui/ServicesNavigation/UsageInvocation.svg`
- [ ] `/resharper/ServicesNavigation/UsageLocalVariableDeclaration.svg`; also: `/resharper/expui/ServicesNavigation/UsageLocalVariableDeclaration.svg`
- [ ] `/resharper/ServicesNavigation/UsageMethod.svg`; also: `/resharper/expui/ServicesNavigation/UsageMethod.svg`
- [ ] `/resharper/ServicesNavigation/UsageNestedClassAccess.svg`; also: `/resharper/expui/ServicesNavigation/UsageNestedClassAccess.svg`
- [ ] `/resharper/ServicesNavigation/UsageOther.svg`; also: `/resharper/expui/ServicesNavigation/UsageOther.svg`
- [ ] `/resharper/ServicesNavigation/UsagePatternChecking.svg`; also: `/resharper/expui/ServicesNavigation/UsagePatternChecking.svg`
- [ ] `/resharper/ServicesNavigation/UsageReadWrite.svg`; also: `/resharper/expui/ServicesNavigation/UsageReadWrite.svg`
- [ ] `/resharper/ServicesNavigation/UsageRecursion.svg`; also: `/resharper/expui/ServicesNavigation/UsageRecursion.svg`
- [ ] `/resharper/ServicesNavigation/UsageRecursionPartialCall.svg`; also: `/resharper/expui/ServicesNavigation/UsageRecursionPartialCall.svg`
- [ ] `/resharper/ServicesNavigation/UsageRecursionProblematic.svg`; also: `/resharper/expui/ServicesNavigation/UsageRecursionProblematic.svg`
- [ ] `/resharper/ServicesNavigation/UsageReturnType.svg`; also: `/resharper/expui/ServicesNavigation/UsageReturnType.svg`
- [ ] `/resharper/ServicesNavigation/UsageString.svg`; also: `/resharper/expui/ServicesNavigation/UsageString.svg`
- [ ] `/resharper/ServicesNavigation/UsageStruct.svg`; also: `/resharper/expui/ServicesNavigation/UsageStruct.svg`
- [ ] `/resharper/ServicesNavigation/UsageTag.svg`; also: `/resharper/expui/ServicesNavigation/UsageTag.svg`
- [ ] `/resharper/ServicesNavigation/UsageTest.svg`; also: `/resharper/expui/ServicesNavigation/UsageTest.svg`
- [ ] `/resharper/ServicesNavigation/UsageTupleComponent.svg`; also: `/resharper/expui/ServicesNavigation/UsageTupleComponent.svg`
- [ ] `/resharper/ServicesNavigation/UsageTypeConversions.svg`; also: `/resharper/expui/ServicesNavigation/UsageTypeConversions.svg`
- [ ] `/resharper/ServicesNavigation/UsageTypeOf.svg`; also: `/resharper/expui/ServicesNavigation/UsageTypeOf.svg`
- [ ] `/resharper/ServicesNavigation/UsageUnitTestOverlay.svg`; also: `/resharper/expui/ServicesNavigation/UsageUnitTestOverlay.svg`
- [ ] `/resharper/ServicesNavigation/UsageVBHandles.svg`; also: `/resharper/expui/ServicesNavigation/UsageVBHandles.svg`, `/resharper/ServicesNavigation/UsageEventDeclaration.svg`, `/resharper/expui/ServicesNavigation/UsageEventDeclaration.svg`
- [ ] `/resharper/ServicesRazor/RazorBaseType.svg`
- [ ] `/resharper/ServicesRazor/RazorCodeBlock.svg`
- [ ] `/resharper/ServicesRazor/RazorImplicitExpression.svg`
- [ ] `/resharper/ServicesRazor/RazorLineMarkup.svg`
- [ ] `/resharper/ServicesRazor/RazorNamespaceImport.svg`

## D50: ReSharper: common, inspections and services (8 of 10)

- [ ] `/resharper/SolutionAnalysis/AnalysingWarnings1.svg`; also: `/resharper/SolutionAnalysis/AnalysingWarnings2.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings3.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings4.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings5.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings6.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings7.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings8.svg`, `/resharper/SolutionAnalysis/AnalysingWarnings9.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings1.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings2.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings3.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings4.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings5.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings6.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings7.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings8.svg`, `/resharper/expui/SolutionAnalysis/AnalysingWarnings9.svg`
- [ ] `/resharper/SolutionAnalysis/AnalysisOff.svg`; also: `/resharper/expui/SolutionAnalysis/AnalysisOff.svg`
- [ ] `/resharper/SolutionAnalysis/AnalyzingErrors1.svg`; also: `/resharper/SolutionAnalysis/AnalyzingErrors2.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors3.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors4.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors5.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors6.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors7.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors8.svg`, `/resharper/SolutionAnalysis/AnalyzingErrors9.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors1.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors2.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors3.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors4.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors5.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors6.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors7.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors8.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingErrors9.svg`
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
- [ ] `/resharper/SolutionAnalysis/CacheLocked.svg`; also: `/resharper/expui/SolutionAnalysis/CacheLocked.svg`
- [ ] `/resharper/SolutionAnalysis/ErrorsGroupNode.svg`
- [ ] `/resharper/SolutionAnalysis/FilterIssues.svg`
- [ ] `/resharper/SolutionAnalysis/FinishedWarningsSwea.svg`; also: `/resharper/expui/SolutionAnalysis/FinishedWarningsSwea.svg`
- [ ] `/resharper/SolutionAnalysis/IgnoreErrors.svg`; also: `/resharper/expui/SolutionAnalysis/IgnoreErrors.svg`
- [ ] `/resharper/SolutionAnalysis/InvalidError.svg`
- [ ] `/resharper/SolutionAnalysis/IssueGroup.svg`

## D51: ReSharper: common, inspections and services (9 of 10)

- [ ] `/resharper/SolutionAnalysis/Loading1.svg`; also: `/resharper/SolutionAnalysis/Loading2.svg`, `/resharper/SolutionAnalysis/Loading3.svg`, `/resharper/SolutionAnalysis/Loading4.svg`, `/resharper/SolutionAnalysis/Loading5.svg`, `/resharper/SolutionAnalysis/Loading6.svg`, `/resharper/SolutionAnalysis/Loading7.svg`, `/resharper/SolutionAnalysis/Loading8.svg`, `/resharper/SolutionAnalysis/Loading9.svg`, `/resharper/expui/SolutionAnalysis/Loading1.svg`, `/resharper/expui/SolutionAnalysis/Loading2.svg`, `/resharper/expui/SolutionAnalysis/Loading3.svg`, `/resharper/expui/SolutionAnalysis/Loading4.svg`, `/resharper/expui/SolutionAnalysis/Loading5.svg`, `/resharper/expui/SolutionAnalysis/Loading6.svg`, `/resharper/expui/SolutionAnalysis/Loading7.svg`, `/resharper/expui/SolutionAnalysis/Loading8.svg`, `/resharper/expui/SolutionAnalysis/Loading9.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors1.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors2.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors3.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors4.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors5.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors6.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors7.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors8.svg`, `/resharper/SolutionAnalysis/AnalyzingNoErrors9.svg`, `/resharper/SolutionAnalysis/CheckingForChanges1.svg`, `/resharper/SolutionAnalysis/CheckingForChanges2.svg`, `/resharper/SolutionAnalysis/CheckingForChanges3.svg`, `/resharper/SolutionAnalysis/CheckingForChanges4.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors1.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors2.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors3.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors4.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors5.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors6.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors7.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors8.svg`, `/resharper/expui/SolutionAnalysis/AnalyzingNoErrors9.svg`, `/resharper/expui/SolutionAnalysis/CheckingForChanges1.svg`, `/resharper/expui/SolutionAnalysis/CheckingForChanges2.svg`, `/resharper/expui/SolutionAnalysis/CheckingForChanges3.svg`, `/resharper/expui/SolutionAnalysis/CheckingForChanges4.svg`
- [ ] `/resharper/SolutionAnalysis/ReanalyzeAllFiles.svg`; also: `/resharper/expui/SolutionAnalysis/ReanalyzeAllFiles.svg`
- [ ] `/resharper/SolutionAnalysis/ReanalyzeFilesWithErrors.svg`; also: `/resharper/expui/SolutionAnalysis/ReanalyzeFilesWithErrors.svg`
- [ ] `/resharper/SolutionAnalysis/ShowIgnoredErrors.svg`; also: `/resharper/expui/SolutionAnalysis/ShowIgnoredErrors.svg`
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

## D52: ReSharper: common, inspections and services (10 of 10)

- [ ] `/resharper/TreeProgress/Progress2.svg`
- [ ] `/resharper/TreeProgress/Progress3.svg`
- [ ] `/resharper/TreeProgress/Progress4.svg`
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
- [ ] `/resharper/UnitTesting/RunBroken.svg`; also: `/resharper/expui/UnitTesting/RunBroken.svg`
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

## D53: Docker, Kubernetes and cloud (1 of 2)

- [ ] `/icons/autoRefresh.svg`; also: `/icons/newui/autoRefresh.svg`
- [ ] `/icons/clusterRole.svg`; also: `/icons/newui/clusterRole.svg`
- [ ] `/icons/clusterRoleBinding.svg`; also: `/icons/newui/clusterRoleBinding.svg`
- [ ] `/icons/expui/colima.svg`
- [ ] `/icons/configMap.svg`; also: `/icons/newui/configMap.svg`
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
- [ ] `/icons/DockerComposeScaledServiceStopped.svg`; also: `/icons/expui/dockerComposeScaledServiceStopped.svg`
- [ ] `/icons/events.svg`; also: `/icons/newui/events.svg`
- [ ] `/icons/forwardPorts.svg`; also: `/icons/newui/forwardPorts.svg`
- [ ] `/icons/helm.svg`; also: `/icons/newui/helm.svg`
- [ ] `/icons/helmArchive.svg`; also: `/icons/newui/helmArchive.svg`
- [ ] `/icons/helmChart.svg`; also: `/icons/newui/helmChart.svg`
- [ ] `/icons/helmChartLock.svg`; also: `/icons/newui/helmChartLock.svg`
- [ ] `/icons/helmDirectory.svg`; also: `/icons/newui/helmDirectory.svg`
- [ ] `/icons/helmNotes.svg`; also: `/icons/newui/helmNotes.svg`
- [ ] `/icons/helmRequirementsLock.svg`; also: `/icons/newui/helmRequirementsLock.svg`
- [ ] `/icons/helmRequirementsYaml.svg`; also: `/icons/newui/helmRequirements.svg`
- [ ] `/icons/helmUndeployable.svg`; also: `/icons/newui/helmUndeployable.svg`
- [ ] `/icons/helmUpdateGutter.svg` (12×12)
- [ ] `/icons/helmValues.svg`; also: `/icons/newui/helmValues.svg`
- [ ] `/icons/helmValuesSchemaJson.svg`; also: `/icons/newui/helmValuesSchemaJson.svg`
- [ ] `/icons/ingress.svg`; also: `/icons/newui/ingress.svg`
- [ ] `/icons/jobs.svg`; also: `/icons/newui/jobs.svg`
- [ ] `/icons/kubernetes_J.svg`; also: `/icons/newui/kubernetesJ.svg`
- [ ] `/icons/kustomize.svg`; also: `/icons/newui/kustomize.svg`
- [ ] `/icons/labelsGutter.svg` (12×12)
- [ ] `/icons/expui/minikube.svg`
- [ ] `/icons/namespacedMark.svg`; also: `/icons/newui/namespacedMark.svg`
- [ ] `/icons/newui/blankStateDataBase.svg`
- [ ] `/icons/newui/blankStateDebug.svg`
- [ ] `/icons/newui/blankStateForwardPorts.svg`
- [ ] `/icons/newui/blankStateShowLogs.svg`

## D54: Docker, Kubernetes and cloud (2 of 2)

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

## D55: C, C++ and embedded (1 of 3)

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
- [ ] `/icons/CMake_Function.svg`; also: `/icons/expui/CMakeFunction.svg`
- [ ] `/icons/CMake_Macro.svg`; also: `/icons/expui/CMakeMacro.svg`
- [ ] `/icons/CMakeDebug.svg`; also: `/icons/expui/CMakeDebug.svg`
- [ ] `/icons/CMakeLoadChanges.svg`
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
- [ ] `/icons/codeAssistantNamespace.svg`; also: `/icons/expui/codeAssistantNamespace.svg`
- [ ] `/icons/codeAssistantOperator.svg`; also: `/icons/expui/codeAssistantOperator.svg`

## D56: C, C++ and embedded (2 of 3)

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
- [ ] `/icons/minGW.svg`

## D57: C, C++ and embedded (3 of 3)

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
- [ ] `/icons/variables.svg`; also: `/icons/expui/variables.svg`
- [ ] `/icons/vcpkg.svg`
- [ ] `/icons/west.svg`
- [ ] `/icons/westToolWindow.svg`; also: `/icons/westToolWindow@20x20.svg`

## D58: JavaScript, TypeScript and Node.js (1 of 3)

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

## D59: JavaScript, TypeScript and Node.js (2 of 3)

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

## D60: JavaScript, TypeScript and Node.js (3 of 3)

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
- [ ] `/icons/star.svg`
- [ ] `/icons/testing/testRunnerWatch.svg`
- [ ] `/icons/testing/vitest/vitest.svg`
- [ ] `/icons/expui/typeEngine.svg`
- [ ] `/icons/expui/typeEngineDisabled.svg`
- [ ] `/icons/typescript/CompileTypeScript.svg`; also: `/icons/expui/typescript/compileTypeScript.svg`
- [ ] `/icons/typescript/TypeScriptServiceBasedTypeEngine.svg`
- [ ] `/icons/typescript/TypeScriptServiceBasedTypeEngineOff.svg`
- [ ] `/icons/typescript/TypeScriptStatusBar.svg`
- [ ] `/icons/TypeScriptVue.svg`
- [ ] `/icons/TypeScriptVueStatusBar.svg`
- [ ] `/icons/vector.svg`
- [ ] `/icons/vite.svg`

## D61: Python and notebooks (1 of 2)

- [ ] `/icons/actions/runAndSelect.svg`; also: `/icons/org.jetbrains.plugins.notebooks.jupyter/runAndSelect.svg`, `/icons/org.jetbrains.plugins.notebooks.jupyter/expui/runAndSelect.svg`
- [ ] `/icons/com/intellij/python/community/system/providers/expui/asdf.svg`
- [ ] `/icons/com/intellij/python/community/system/providers/expui/homebrew.svg`
- [ ] `/icons/com/intellij/python/community/system/providers/expui/pyenv.svg`
- [ ] `/icons/com/intellij/python/pyproject/expui/model/preview/poetry.svg`; same name: `/icons/intellij/python/community/impl/poetry/common/expui/poetry.svg`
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

## D62: Python and notebooks (2 of 2)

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
- [ ] `/images/intellij/python/black/common/expui/black.svg`
- [ ] `/images/intellij/python/community/impl/conda/common/expui/anaconda.svg`
- [ ] `/images/intellij/python/community/impl/pipenv/common/expui/pipenv.svg`
- [ ] `/images/intellij/python/pyright/common/expui/basedpyright.svg`
- [ ] `/images/intellij/python/pyright/common/expui/pyright.svg`
- [ ] `/images/intellij/python/ruff/common/expui/ruff.svg`
- [ ] `/images/intellij/python/uv/common/expui/uv.svg`; also: `/icons/com/intellij/python/pyproject/expui/model/preview/uv.svg`
- [ ] `/images/intellij/python/venv/common/expui/virtualEnv.svg`

## D63: Go, Rust, Kotlin, Groovy and other languages (1 of 2)

- [ ] `/icons/actixRS.svg`
- [ ] `/icons/appEngine.svg`; also: `/icons/expui/appEngine.svg`
- [ ] `/icons/axum.svg`
- [ ] `/icons/cargo.svg`; also: `/icons/expui/cargo.svg`
- [ ] `/icons/cargoGenerate.svg`; also: `/icons/expui/cargoGenerate.svg`
- [ ] `/icons/cargoLock.svg`; also: `/icons/expui/cargoLock.svg`
- [ ] `/icons/dep.svg`
- [ ] `/icons/externalLinter.svg`; also: `/icons/expui/externalLinter.svg`
- [ ] `/icons/gearOff.svg`
- [ ] `/icons/go_template.svg`; also: `/icons/expui/goTemplate.svg`
- [ ] `/icons/goMod.svg`; also: `/icons/expui/goMod.svg`
- [ ] `/icons/goSum.svg`; also: `/icons/expui/goSum.svg`
- [ ] `/icons/goWork.svg`; also: `/icons/expui/goWork.svg`
- [ ] `/icons/groovy/abstractField.svg`; also: `/icons/groovy/newui/abstractField.svg`
- [ ] `/icons/groovy/abstractProperty.svg`; also: `/icons/groovy/newui/abstractProperty.svg`
- [ ] `/icons/groovy/classInitializer.svg`; also: `/icons/groovy/newui/classInitializer.svg`
- [ ] `/icons/groovy/gant_16x16.svg`
- [ ] `/icons/groovy/gant_sdk.svg`
- [ ] `/icons/groovy/gant_target.svg`
- [ ] `/icons/importAlias.svg`; also: `/icons/expui/importAlias.svg`
- [ ] `/icons/nodes/abstractConstant.svg`; also: `/icons/expui/nodes/abstractConstant.svg`
- [ ] `/icons/nodes/abstractFunction.svg`; also: `/icons/expui/nodes/abstractFunction.svg`
- [ ] `/icons/nodes/abstractTypeAlias.svg`; also: `/icons/expui/nodes/abstractTypeAlias.svg`
- [ ] `/icons/nodes/impl.svg`; also: `/icons/expui/nodes/impl.svg`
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
- [ ] `/icons/rustBuild.svg`; also: `/icons/expui/rustBuild.svg`
- [ ] `/icons/rustDocs.svg`; also: `/icons/expui/rustDocs.svg`
- [ ] `/icons/rustReload.svg`; also: `/icons/expui/rustReload.svg`

## D64: Go, Rust, Kotlin, Groovy and other languages (2 of 2)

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
- [ ] `/org/jetbrains/kotlin/idea/icons/classInitializerKotlin.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/classInitializerKotlin.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/dslMarkerAnnotation.svg` (12×12)
- [ ] `/org/jetbrains/kotlin/idea/icons/expect.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/expect.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/field_variable.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/fieldVariable.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/fir.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/kotlin_js.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/kotlinJs.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/kotlin_multiplatform_project.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/kotlin_native.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/kotlinNative.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/lambda.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/lambda.svg`
- [ ] `/org/jetbrains/kotlin/idea/icons/loadScriptConfiguration.svg`; also: `/org/jetbrains/kotlin/idea/icons/expui/loadScriptConfiguration.svg`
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

## D65: Java and build tools (1 of 3)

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
- [ ] `/icons/from_arrow.svg`; also: `/icons/expui/fromArrow.svg`
- [ ] `/icons/gradients.svg`
- [ ] `/icons/gradleNavigate.svg`; also: `/icons/expui/gradleNavigate.svg`
- [ ] `/icons/gradleSubproject.svg`
- [ ] `/icons/gutter/introduction.svg` (12×12)
- [ ] `/icons/gutter/messageQueueReceiver.svg` (12×12)
- [ ] `/icons/hibernate.svg`; also: `/icons/javaee/hibernate.svg`, `/icons/javaee/newui/hibernate.svg`
- [ ] `/icons/inlayKtor.svg` (12×12)
- [ ] `/icons/javaee/application_xml.svg`; also: `/icons/javaee/newui/applicationXml.svg`
- [ ] `/icons/javaee/buildOnFrameDeactivation.svg`; also: `/icons/javaee/newui/buildOnFrameDeactivation.svg`
- [ ] `/icons/javaee/ejb-jar_xml.svg`; also: `/icons/javaee/newui/ejb-jarXml.svg`

## D66: Java and build tools (2 of 3)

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

## D67: Java and build tools (3 of 3)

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

## D68: Spring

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

## D69: JPA (1 of 2)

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
- [ ] `/icons/initLiquibaseChangelog.svg`; also: `/icons/newui/initLiquibaseChangelog.svg`
- [ ] `/icons/liquibaseSnapshot.svg`; also: `/icons/newui/liquibaseSnapshot.svg`
- [ ] `/icons/liquibaseUpdate.svg`; also: `/icons/newui/liquibaseUpdate.svg`
- [ ] `/icons/mainChangelog.svg`; also: `/icons/newui/mainChangelog.svg`
- [ ] `/icons/moveToAnotherChangelog.svg`; also: `/icons/newui/moveToAnotherChangelog.svg`
- [ ] `/icons/newui/relations/manyToMany.svg`
- [ ] `/icons/newui/relations/manyToOne.svg`

## D70: JPA (2 of 2)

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
- [ ] `/icons/spring_data/save.svg`; also: `/icons/newui/spring_data/save.svg`; sister: actions/save/save
- [ ] `/icons/sqlFile.svg`; also: `/icons/newui/sqlFile.svg`

## D71: Unity, Godot and game development

- [ ] `/resharper/Icons/TemplateGodot.svg`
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
- [ ] `/unityIcons/ide/info.svg`; also: `/expui/unityIcons/ide/info.svg`; sister: emblems/info
- [ ] `/unityIcons/logView/filterBeforePlay.svg`; also: `/expui/unityIcons/logView/filterBeforePlay.svg`
- [ ] `/unityIcons/logView/filterBeforeRefresh.svg`; also: `/expui/unityIcons/logView/filterBeforeRefresh.svg`
- [ ] `/unityIcons/profiler/snapshotStatusDisabled.svg`; also: `/expui/unityIcons/profiler/snapshotStatusDisabled.svg`
- [ ] `/unityIcons/profiler/snapshotStatusFetchInProgress.svg`; also: `/expui/unityIcons/profiler/snapshotStatusFetchInProgress.svg`
- [ ] `/unityIcons/profiler/snapshotStatusHasNewData.svg`; also: `/expui/unityIcons/profiler/snapshotStatusHasNewData.svg`
- [ ] `/unityIcons/profiler/snapshotStatusNoDataAvailable.svg`; also: `/expui/unityIcons/profiler/snapshotStatusNoDataAvailable.svg`
- [ ] `/unityIcons/profiler/snapshotStatusUpToDate.svg`; also: `/expui/unityIcons/profiler/snapshotStatusUpToDate.svg`

## D72: dotMemory, dotTrace and dotCover (1 of 10)

- [ ] `/icons/flame.svg` (14×14); also: `/icons/expui/flame.svg`, `/resharper/DpaCore/Flame.svg`, `/resharper/expui/DpaCore/Flame.svg`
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

## D73: dotMemory, dotTrace and dotCover (2 of 10)

- [ ] `/resharper/DotCover/OptionsEditor.svg`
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
- [ ] `/resharper/DotProfiler/DotMemoryProfiling.svg`
- [ ] `/resharper/DotProfiler/EditName.svg` (14×13)
- [ ] `/resharper/DotProfiler/ExportWorkspace.svg` (12×12)
- [ ] `/resharper/DotProfiler/InactiveProcess.svg`

## D74: dotMemory, dotTrace and dotCover (3 of 10)

- [ ] `/resharper/DotProfiler/Info.svg`; same name: `/resharper/DotTraceCore/Info.svg`; sister: emblems/info
- [ ] `/resharper/DotProfiler/InfoNotification.svg`
- [ ] `/resharper/DotProfiler/Kill.svg`; also: `/resharper/expui/DotProfiler/Kill.svg`; same name: `/resharper/RiderDotMemorySvg/Kill.svg`
- [ ] `/resharper/DotProfiler/Magnifier.svg`
- [ ] `/resharper/DotProfiler/MonoTimeline.svg`; also: `/resharper/expui/DotProfiler/MonoTimeline.svg`
- [ ] `/resharper/DotProfiler/Next.svg`
- [ ] `/resharper/DotProfiler/NonFavorite.svg`
- [ ] `/resharper/DotProfiler/Prev.svg`
- [ ] `/resharper/DotProfiler/ProfileLineByLine.svg`; also: `/resharper/expui/DotProfiler/ProfileLineByLine.svg`
- [ ] `/resharper/DotProfiler/ProfileSamplingNet3.svg`; also: `/resharper/expui/DotProfiler/ProfileSamplingNet3.svg`
- [ ] `/resharper/DotProfiler/ProfileTracing.svg`; also: `/resharper/expui/DotProfiler/ProfileTracing.svg`
- [ ] `/resharper/DotProfiler/ProfilingNotAvailable.svg`; also: `/resharper/expui/DotProfiler/ProfilingNotAvailable.svg`
- [ ] `/resharper/DotProfiler/RemoveRed.svg`
- [ ] `/resharper/DotProfiler/Save.svg`; sister: actions/save/save
- [ ] `/resharper/DotProfiler/Shield.svg`
- [ ] `/resharper/DotProfiler/StartRecording.svg`; also: `/resharper/expui/DotProfiler/StartRecording.svg`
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
- [ ] `/resharper/DotProfilerAppKind/RemoteIisExpress.svg`
- [ ] `/resharper/DotProfilerAppKind/RemoteIisExpressMin.svg`

## D75: dotMemory, dotTrace and dotCover (4 of 10)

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

## D76: dotMemory, dotTrace and dotCover (5 of 10)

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

## D77: dotMemory, dotTrace and dotCover (6 of 10)

- [ ] `/resharper/DotTraceCore/SnapshotOverview.svg`
- [ ] `/resharper/DotTraceCore/SortArrowDown.svg`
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

## D78: dotMemory, dotTrace and dotCover (7 of 10)

- [ ] `/resharper/DotTraceLegacy/SaveSnapshot.svg`
- [ ] `/resharper/DotTraceLegacy/ShowHideZeroPercent.svg`
- [ ] `/resharper/DpaCore/AspControllerActionDuration.svg`; also: `/resharper/expui/DpaCore/AspControllerActionDuration.svg`
- [ ] `/resharper/DpaCore/AspHandlerDuration.svg`; also: `/resharper/expui/DpaCore/AspHandlerDuration.svg`
- [ ] `/resharper/DpaCore/AspViewComponentDuration.svg`; also: `/resharper/expui/DpaCore/AspViewComponentDuration.svg`
- [ ] `/resharper/DpaCore/DPALogo.svg`
- [ ] `/resharper/DpaCore/DpaOff.svg`; also: `/resharper/expui/DpaCore/DpaOff.svg`
- [ ] `/resharper/DpaCore/DpaProgress1.svg`; also: `/resharper/DpaCore/DpaProgress2.svg`, `/resharper/DpaCore/DpaProgress3.svg`, `/resharper/DpaCore/DpaProgress4.svg`, `/resharper/DpaCore/DpaProgress5.svg`, `/resharper/DpaCore/DpaProgress6.svg`, `/resharper/expui/DpaCore/DpaProgress1.svg`, `/resharper/expui/DpaCore/DpaProgress2.svg`, `/resharper/expui/DpaCore/DpaProgress3.svg`, `/resharper/expui/DpaCore/DpaProgress4.svg`, `/resharper/expui/DpaCore/DpaProgress5.svg`, `/resharper/expui/DpaCore/DpaProgress6.svg`
- [ ] `/resharper/DpaCore/DpaWarning.svg`; also: `/resharper/expui/DpaCore/DpaWarning.svg`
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
- [ ] `/resharper/RiderDotMemorySvg/ChartSampledAllocationsDark.svg`; also: `/resharper/RiderDotMemorySvg/ChartSampledAllocationsRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartSplitRiderDark.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartSplitRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartTotalUsed.svg`; also: `/resharper/RiderDotMemorySvg/ChartTotalUsedRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/ChartTotalUsedDark.svg`; also: `/resharper/RiderDotMemorySvg/ChartTotalUsedRiderDark.svg`

## D79: dotMemory, dotTrace and dotCover (8 of 10)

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
- [ ] `/resharper/RiderDotMemorySvg/ExpandTree.svg`
- [ ] `/resharper/RiderDotMemorySvg/Favourite.svg`; also: `/resharper/RiderDotMemorySvg/FavouriteDark.svg`, `/resharper/RiderDotMemorySvg/FavouriteRiderDark.svg`, `/resharper/RiderDotMemorySvg/FavouriteRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/FieldDark.svg`

## D80: dotMemory, dotTrace and dotCover (9 of 10)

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
- [ ] `/resharper/RiderDotMemorySvg/OpenAnalysisIconRiderLight.svg`
- [ ] `/resharper/RiderDotMemorySvg/OpenProcessDump.svg`

## D81: dotMemory, dotTrace and dotCover (10 of 10)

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

## D82: ReSharper: options, Visual Studio and product UI (1 of 5)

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
- [ ] `/resharper/DesignSystem/Info.svg`; sister: emblems/info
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

## D83: ReSharper: options, Visual Studio and product UI (2 of 5)

- [ ] `/resharper/DockPlacement/DockingLeftHalf.svg`
- [ ] `/resharper/DockPlacement/DockingToLeft.svg`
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
- [ ] `/resharper/Options/EnvironmentGeneral.svg`
- [ ] `/resharper/Options/ExportLayerLarge.svg`
- [ ] `/resharper/Options/ExtensionManager.svg`; also: `/resharper/expui/Options/ExtensionManager.svg`
- [ ] `/resharper/Options/ImportExportLayer.svg`
- [ ] `/resharper/Options/ImportExportLayer3.svg`
- [ ] `/resharper/Options/ImportLayerLarge.svg`
- [ ] `/resharper/Options/LayerThisComputer.svg`

## D84: ReSharper: options, Visual Studio and product UI (3 of 5)

- [ ] `/resharper/Options/Plugins.svg`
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

## D85: ReSharper: options, Visual Studio and product UI (4 of 5)

- [ ] `/resharper/SolBuilderDuo/VsShortcutOptionsPage.svg`
- [ ] `/resharper/Special/InvalidIcon.svg`
- [ ] `/resharper/SubsystemsManagementCore/Subsystems.svg`
- [ ] `/resharper/SubsystemsManagementCore/SubsystemSettings.svg`
- [ ] `/resharper/ToolWindowButtons/AutoHideOff.svg`
- [ ] `/resharper/ToolWindowButtons/AutoHideOffHover.svg`
- [ ] `/resharper/ToolWindowButtons/AutoHideOffUnfocused.svg`
- [ ] `/resharper/ToolWindowButtons/AutoHideOn.svg`
- [ ] `/resharper/ToolWindowButtons/AutoHideOnHover.svg`
- [ ] `/resharper/ToolWindowButtons/AutoHideOnUnfocused.svg`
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

## D86: ReSharper: options, Visual Studio and product UI (5 of 5)

- [ ] `/resharper/VisualStudio/Vs2013unavailable.svg`
- [ ] `/resharper/VisualStudio/Vs2015.svg`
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
- [ ] `/resharper/VsDebugger/BreakpointEnabled.svg`
- [ ] `/resharper/VsDebugger/BreakpointTraceConditionalDisabled.svg`
- [ ] `/resharper/VsDebugger/BreakpointTraceConditionalEnabled.svg`
- [ ] `/resharper/VsDebugger/BreakpointTraceDisabled.svg`
- [ ] `/resharper/VsDebugger/BreakpointTraceEnabled.svg`
- [ ] `/resharper/VsDebugger/CallStack.svg`
- [ ] `/resharper/VsDebugger/CallStackActiveFrame.svg`
- [ ] `/resharper/VsOptionPages/ProductSuspended.svg`
- [ ] `/resharper/WinForms/Component.svg`
- [ ] `/resharper/Xamarin/AssetsColors.svg`
- [ ] `/resharper/Xamarin/AssetsIcons.svg`
- [ ] `/resharper/Xamarin/AssetsImages.svg`
- [ ] `/resharper/Xamarin/StoryboardFile.svg`; also: `/resharper/expui/Xamarin/StoryboardFile.svg`
- [ ] `/resharper/Xamarin/XamarinApple.svg`; also: `/resharper/expui/Xamarin/XamarinApple.svg`
- [ ] `/resharper/Xamarin/XamarinArchiveAab.svg`; also: `/resharper/Xamarin/XamarinArchiveApk.svg`, `/resharper/expui/Xamarin/XamarinArchiveAab.svg`, `/resharper/expui/Xamarin/XamarinArchiveApk.svg`
- [ ] `/resharper/Xamarin/XamarinArchiveIos.svg`; also: `/resharper/expui/Xamarin/XamarinArchiveIos.svg`
- [ ] `/resharper/Xamarin/XibFile.svg`; also: `/resharper/expui/Xamarin/XibFile.svg`

## D87: Other platform icons (1 of 2)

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
- [ ] `/icons/listener.svg`; also: `/icons/expui/listener.svg`; same name: `/icons/gutter/listener.svg`
- [ ] `/icons/memoryView/active.svg`
- [ ] `/icons/mergeCallees.svg`; also: `/icons/arrowDownRight.svg`, `/icons/expui/mergeCallees.svg`
- [ ] `/icons/prototypeBean.svg`; also: `/icons/expui/prototypeBean.svg`

## D88: Other platform icons (2 of 2)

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

- [ ] `actions/build/build` <- `/expui/fileTypes/gradle.svg` **[choose]** or: mime/makefile
- [ ] `actions/code/branch` <- `/icons/new/vcs.svg`, `/expui/toolwindows/vcs.svg`, `/expui/toolwindows/vcs@20x20.svg` **[choose]** or: actions/code/git
- [ ] `actions/code/class` <- `/process/progressPause.svg`, `/process/progressPauseSmall.svg` **[choose]** or: actions/player/pause
- [ ] `actions/code/project` <- `/runConfigurations/applet.svg`, `/expui/runConfigurations/application.svg` **[choose]** or: apps/application
- [ ] `actions/code/threads` <- `/debugger/threadGroup.svg` **[choose]** or: actions/code/thread-suspended
- [ ] `actions/edit/edit` <- `/expui/general/edit.svg` **[choose]** or: actions/file/edit-scheme, actions/file/document-edit
- [ ] `actions/file/store-document` <- `/icons/Stash.svg`, `/icons/Shelve.svg`, `/ide/incomingChangesOn.svg` **[choose]** or: mime/archive
- [ ] `actions/folder/folder-open` <- `/expui/general/open.svg`, `/expui/toolwindows/project.svg`, `/expui/toolwindows/project@20x20.svg` **[choose]** or: actions/code/project
- [ ] `actions/localization/character-set` <- `/toolbar/locale.svg` **[choose]** or: preferences/localization
- [ ] `actions/navigation/collapse` <- `/general/arrowUp.svg`, `/general/chevron-up.svg` **[choose]** or: actions/navigation/tree-collapse, actions/navigation/arrow-up
- [ ] `actions/navigation/expand` <- `/general/arrowDown.svg`, `/general/chevron-down.svg`, `/general/linkDropTriangle.svg` **[choose]** or: actions/navigation/tree-expand, actions/navigation/arrow-down
- [ ] `actions/navigation/expand-left` <- `/general/arrowLeft.svg`, `/general/chevron-left.svg` **[choose]** or: actions/navigation/tree-collapse
- [ ] `actions/navigation/expand-right` <- `/ide/link.svg`, `/general/arrowRight.svg`, `/icons/ide/menuArrow.svg`, `/general/chevron-right.svg`, `/icons/ide/menuArrowSelected.svg` **[choose]** or: actions/navigation/tree-expand
- [ ] `actions/navigation/external-link` <- `/ide/external_link_arrow.svg`, `/icons/expui/externalLink.svg`, `/icons/external_link_arrow.svg` **[choose]** or: actions/layout/vertical-split
- [ ] `actions/run/run-all` <- `/actions/runAnything.svg`, `/icons/expui/consoleRun.svg` **[choose]** or: apps/console, actions/run/run
- [ ] `actions/symbols/add` <- `/expui/general/add.svg`, `/expui/general/add@20x20.svg` **[choose]** or: actions/edit/caret-add
- [ ] `actions/symbols/cancel` <- `/expui/general/close.svg`, `/codeWithMe/cwmTerminate.svg` **[choose]** or: actions/symbols/close, actions/symbols/close-hover
- [ ] `actions/symbols/commit` <- `/icons/commit.svg`, `/vcs/commitNode.svg`, `/expui/vcs/commit.svg`, `/icons/expui/commit.svg`, `/icons/statusEnabled.svg`, `/expui/run/testPassed.svg`, `/expui/toolwindows/commit.svg`, `/icons/expui/statusEnabled.svg`, `/runConfigurations/toolbarPassed.svg`, `/expui/general/inspections/inspectionsOK.svg`, `/expui/toolwindows/commit@20x20.svg` **[choose]** or: emblems/checkmark
- [ ] `actions/symbols/create` <- `/resharper/expui/Common/Create.svg`, `/rider/expui/nuget/nugetInstall.svg`, `/resharper/LiveTemplates/AddLiveTemplate.svg`, `/resharper/expui/UnitTesting/AppendSession.svg`, `/resharper/expui/LiveTemplates/AddLiveTemplate.svg` **[choose]** or: actions/system/install, actions/folder/add-to-folder
- [ ] `actions/symbols/eye` <- `/icons/newui/show.svg`, `/expui/general/show.svg` **[choose]** or: actions/group/group
- [ ] `actions/symbols/note` <- `/expui/status/infoOutline.svg` **[choose]** or: actions/symbols/information
- [ ] `actions/symbols/warning` <- `/unityIcons/ide/warning.svg`, `/expui/unityIcons/ide/warning.svg`, `/resharper/expui/Common/Warning.svg`, `/resharper/expui/ProjectModel/MissingFile.svg`, `/unityIcons/Explorer/UnityPackageUnresolved.svg`, `/expui/unityIcons/Explorer/UnityPackageUnresolved.svg` **[choose]** or: mime/missing-file
- [ ] `actions/tag/tag` <- `/expui/general/listFiles.svg` **[choose]** or: mime/list-file
- [ ] `actions/test/coverage` <- `/expui/toolwindows/documentation@20x20.svg` **[choose]** or: mime/document
- [ ] `actions/test/unit-test` <- `/resharper/expui/UnitTesting/StatusAll.svg`, `/resharper/expui/UnitTesting/TestFixture.svg` **[choose]** or: actions/test/unit-test-fixture
- [ ] `actions/test/unit-test-rerun` <- `/rider/expui/unitTesting/reRun.svg`, `/resharper/expui/UnitTesting/Rerun.svg` **[choose]** or: actions/run/rerun
- [ ] `actions/tools/configure` <- `/expui/general/moreVertical.svg` **[choose]** or: actions/menu/menu-more
- [ ] `actions/virtual-machine/virtual-machines` <- `/icons/Docker.svg`, `/expui/fileTypes/docker.svg`, `/icons/DockerComposeService.svg`, `/icons/expui/dockerComposeServiceUp.svg` **[choose]** or: mime/virtual-machine-file
- [ ] `actions/window/view-list-tree` <- `/expui/general/showAsTree.svg` **[choose]** or: actions/window/view-tree
- [ ] `actions/window/window` <- `/actions/MoveTo2.svg` **[choose]** or: actions/window/window-maximize
- [ ] `apps/calculator` <- `/debugger/db_evaluateNode.svg` **[choose]** or: actions/debug/evaluate-expression
- [ ] `apps/console` <- `/nodes/ssh.svg`, `/expui/nodes/ssh.svg`, `/icons/CMakeTarget_Executable.svg`, `/org/jetbrains/kotlin/idea/icons/wizard/console.svg`, `/org/jetbrains/kotlin/idea/icons/expui/wizard/console.svg` **[choose]** or: mime/script-file, apps/application
- [ ] `emblems/protected-modifier` <- `/resharper/expui/PsiSymbols/ModifiersProtected.svg`, `/resharper/expui/PsiSymbols/ModifiersProtectedInternal.svg` **[choose]** or: emblems/protected-internal-mark
- [ ] `mime/config-file` <- `/icons/gear.svg`, `/icons/newui/task.svg`, `/icons/otherActions.svg`, `/icons/configuration.svg`, `/expui/general/settings.svg`, `/icons/newui/otherActions.svg`, `/icons/newui/configuration.svg`, `/expui/fileTypes/properties.svg`, `/expui/general/settings@20x20.svg` **[choose]** or: actions/tools/configure, actions/system/activities
- [ ] `mime/core-dump` <- `/icons/register.svg`, `/icons/binaryData.svg`, `/fileTypes/binaryData.svg`, `/icons/expui/register.svg`, `/debugger/db_primitive.svg`, `/icons/expui/binaryData.svg`, `/expui/fileTypes/javaClass.svg`, `/expui/fileTypes/binaryData.svg` **[choose]** or: actions/code/class
- [ ] `mime/image-file` <- `/resharper/expui/PsiResx/ResxFile.svg` **[choose]** or: mime/resource-file
- [ ] `mime/kotlin-file` <- `/language/kotlin.svg`, `/org/jetbrains/kotlin/idea/icons/kotlin.svg`, `/org/jetbrains/kotlin/idea/icons/kotlin_launch_configuration.svg` **[choose]** or: actions/system/activities
- [ ] `mime/library` <- `/expui/fileTypes/archive.svg` **[choose]** or: mime/archive
- [ ] `mime/library` <- `/objectBrowser/showLibraryContents.svg`, `/expui/objectBrowser/showLibraryContents.svg` **[choose]** or: objects/book
- [ ] `mime/signature-file` <- `/resharper/expui/ProjectModel/Certificate.svg` **[choose]** or: mime/certificate
- [ ] `mime/text-file` <- `/icons/rule.svg`, `/actions/minimap.svg`, `/expui/fileTypes/text.svg`, `/expui/actions/minimap.svg` **[choose]** or: mime/file
- [ ] `objects/chart/line-chart` <- `/expui/stub.svg`, `/resharper/expui/DpaCore/Monitoring.svg`, `/expui/stub@20x20.svg`, `/resharper/DpaCore/ToolWindowIcon@20x20.svg`, `/resharper/expui/DpaCore/Monitoring@20x20.svg`, `/resharper/expui/DpaCore/ToolWindowIcon@20x20.svg` **[choose]** or: objects/stopwatch
- [ ] `objects/database` <- `/icons/Volume.svg`, `/icons/expui/dbms.svg`, `/icons/newui/dbms.svg`, `/icons/newui/volume.svg`, `/icons/newui/dbmsAction.svg`, `/icons/persistentVolumes.svg`, `/icons/newui/persistentVolume.svg`, `/icons/newui/persistentVolumes.svg`, `/icons/welcome/welcomeDatabase.svg`, `/icons/expui/dbms@20x20.svg` **[choose]** or: devices/hard-disk
- [ ] `objects/plugin` <- `/expui/nodes/plugin.svg` **[choose]** or: objects/plugin-restart, objects/plugin-obsolete, objects/plugin-not-installed
- [ ] `places/folder` <- `/icons/expui/objectGroup.svg` **[choose]** or: places/document-folder
- [ ] `places/project-folder` <- `/resharper/expui/ProjectModel/SolutionFolder.svg` **[choose]** or: places/folder

## A02: Same name, to be checked (1 of 6)

- [ ] `actions/build/build` <- `/expui/run/widget/build.svg` **[check]**
- [ ] `actions/build/build` <- `/modifiers/build.svg` **[check]**
- [ ] `actions/build/build` <- `/rider/expui/actions/compile.svg`, `/rider/expui/actions/compile@20x20.svg` **[check]**
- [ ] `actions/clock/history` <- `/resharper/AIChat/History.svg`, `/resharper/expui/AIChat/History.svg` **[check]**
- [ ] `actions/clock/recent` <- `/icons/recent.svg` **[check]**
- [ ] `actions/code/abstract-class` <- `/icons/groovy/abstractClass.svg`, `/icons/groovy/newui/abstractClass.svg` **[check]**
- [ ] `actions/code/brackets` <- `/icons/namespace.svg`, `/icons/newui/namespace.svg` **[check]**
- [ ] `actions/code/branch` <- `/icons/branch.svg` **[check]**
- [ ] `actions/code/class` <- `/hierarchy/class.svg`, `/general/inheritedMethod.svg`, `/expui/hierarchy/classHierarchy.svg` **[check]**
- [ ] `actions/code/class` <- `/icons/groovy/class.svg`, `/icons/codeAssistantClass.svg`, `/icons/groovy/newui/class.svg`, `/icons/expui/codeAssistantClass.svg` **[check]**
- [ ] `actions/code/class` <- `/modifiers/schema.svg` **[check]** or: mime/schema
- [ ] `actions/code/constant` <- `/icons/constant.svg` **[check]**
- [ ] `actions/code/constant` <- `/icons/nodes/constant.svg`, `/icons/expui/nodes/constant.svg` **[check]**
- [ ] `actions/code/constant` <- `/nodes/constant.svg`, `/expui/nodes/constant.svg` **[check]**
- [ ] `actions/code/constructor` <- `/icons/constructor.svg`, `/nodes/constructor.svg`, `/expui/nodes/constructor.svg`, `/icons/expui/constructor.svg` **[check]**
- [ ] `actions/code/constructor` <- `/rider/Diagramming/constructor.svg`, `/rider/expui/Diagramming/constructor.svg` **[check]**
- [ ] `actions/code/enum` <- `/icons/groovy/enum.svg`, `/icons/groovy/newui/enum.svg` **[check]**
- [ ] `actions/code/enum` <- `/icons/nodes/enum.svg`, `/icons/expui/nodes/enum.svg`, `/icons/codeAssistantEnum.svg`, `/icons/expui/codeAssistantEnum.svg` **[check]**
- [ ] `actions/code/event` <- `/icons/cdi/event.svg`, `/icons/cdi/newui/event.svg` **[check]**
- [ ] `actions/code/event` <- `/icons/cdi/gutter/event.svg` **[check]**
- [ ] `actions/code/function` <- `/icons/fileTypes/closure.svg` **[check]**
- [ ] `actions/code/function` <- `/icons/function.svg`, `/icons/expui/function.svg` **[check]**
- [ ] `actions/code/function` <- `/icons/groovy/method.svg`, `/icons/codeAssistantMember.svg`, `/icons/groovy/newui/method.svg`, `/icons/expui/codeAssistantMember.svg` **[check]**
- [ ] `actions/code/function` <- `/icons/nodes/function.svg`, `/icons/expui/nodes/function.svg` **[check]**
- [ ] `actions/code/function` <- `/icons/nodes/method.svg`, `/icons/expui/nodes/method.svg` **[check]**
- [ ] `actions/code/function` <- `/resharper/CallHierarchy/Closure.svg` **[check]**
- [ ] `actions/code/function` <- `/resharper/DotTraceLegacy/Method.svg` **[check]**
- [ ] `actions/code/function` <- `/resharper/PsiBuildScripts/Function.svg` **[check]**
- [ ] `actions/code/function-reference` <- `/nodes/methodReference.svg`, `/expui/nodes/methodReference.svg` **[check]**
- [ ] `actions/code/git` <- `/modifiers/git.svg` **[check]**
- [ ] `actions/code/interface` <- `/icons/groovy/interface.svg`, `/icons/groovy/newui/interface.svg` **[check]** or: actions/code/interface-lollipop
- [ ] `actions/code/macro` <- `/icons/macro.svg`, `/icons/expui/macro.svg` **[check]**
- [ ] `actions/code/macro` <- `/icons/nodes/macro.svg`, `/icons/expui/nodes/macro.svg` **[check]**
- [ ] `actions/code/package` <- `/icons/com/jetbrains/python/packaging/package.svg` **[check]**
- [ ] `actions/code/package` <- `/icons/pythonPackages.svg`, `/icons/com/jetbrains/pythonCore/python/pythonPackages.svg`, `/icons/com/jetbrains/pythonCore/python/expui/pythonPackages.svg`, `/icons/com/jetbrains/pythonCore/python/expui/pythonPackages@20x20.svg` **[check]**
- [ ] `actions/code/package` <- `/modifiers/package.svg` **[check]**
- [ ] `actions/code/package` <- `/nodes/models.svg`, `/icons/package.svg`, `/icons/STM32CubeMX.svg`, `/expui/nodes/models.svg`, `/icons/expui/package.svg`, `/icons/expui/STM32CubeMX.svg` **[check]**
- [ ] `actions/code/package` <- `/rider/android/sdk_manager.svg` **[check]**
- [ ] `actions/code/property` <- `/icons.css/property.svg`, `/icons/css/property.svg` **[check]**
- [ ] `actions/code/property` <- `/icons/groovy/property.svg`, `/icons/groovy/newui/property.svg` **[check]**
- [ ] `actions/code/property` <- `/icons/property.svg` **[check]**
- [ ] `actions/code/property` <- `/nodes/property.svg`, `/nodes/propertyRead.svg`, `/nodes/propertyWrite.svg`, `/expui/nodes/property.svg`, `/nodes/propertyReadWrite.svg`, `/nodes/propertyReadStatic.svg`, `/nodes/propertyWriteStatic.svg`, `/nodes/propertyReadWriteStatic.svg` **[check]**
- [ ] `actions/code/refactor` <- `/resharper/PsiFeaturesUnsorted/Refactor.svg`, `/resharper/expui/PsiFeaturesUnsorted/Refactor.svg`, `/resharper/PsiFeaturesUnsorted/RefactorQuickFix.svg`, `/resharper/expui/PsiFeaturesUnsorted/RefactorQuickFix.svg`, `/resharper/PsiFeaturesUnsorted/FuncZoneRefactoringQuickFix.svg`, `/resharper/expui/PsiFeaturesUnsorted/FuncZoneRefactoringQuickFix.svg` **[check]**
- [ ] `actions/code/refactor` <- `/rider/gdScript/refactor.svg`, `/rider/expui/gdScript/refactor.svg` **[check]**
- [ ] `actions/code/solution` <- `/resharper/DotTraceCore/Solution.svg` **[check]**
- [ ] `actions/code/struct` <- `/icons/flowjs/Flow16.svg` **[check]**
- [ ] `actions/code/struct` <- `/modifiers/flow.svg` **[check]**
- [ ] `actions/code/threads` <- `/resharper/DotTraceCore/Threads.svg` **[check]**
- [ ] `actions/code/threads` <- `/resharper/DotTraceLegacy/Threads.svg` **[check]**
- [ ] `actions/code/variable` <- `/icons/groovy/field.svg`, `/icons/groovy/newui/field.svg` **[check]**
- [ ] `actions/code/variable` <- `/icons/groovy/variable.svg`, `/icons/groovy/newui/variable.svg`, `/org/jetbrains/kotlin/idea/icons/value.svg`, `/org/jetbrains/kotlin/idea/icons/expui/value.svg` **[check]** or: actions/code/constant
- [ ] `actions/code/variable` <- `/icons/nodes/field.svg`, `/icons/expui/nodes/field.svg`, `/icons/codeAssistantField.svg`, `/icons/expui/codeAssistantField.svg` **[check]**

## A03: Same name, to be checked (2 of 6)

- [ ] `actions/code/variable` <- `/nodes/field.svg`, `/expui/nodes/field.svg` **[check]**
- [ ] `actions/code/variable` <- `/nodes/variable.svg`, `/expui/nodes/variable.svg` **[check]**
- [ ] `actions/code/variable` <- `/resharper/ExternalSources/FieldValue.svg` **[check]**
- [ ] `actions/code/watch` <- `/modifiers/watch.svg` **[check]**
- [ ] `actions/code/watch` <- `/resharper/CallHierarchy/Read.svg`, `/resharper/PsiSymbols/ModifiersRead.svg`, `/resharper/expui/CallHierarchy/Read.svg`, `/resharper/expui/PsiSymbols/ModifiersRead.svg` **[check]**
- [ ] `actions/debug/breakpoint` <- `/resharper/Special/Placeholder.svg` **[check]**
- [ ] `actions/debug/breakpoint-disabled` <- `/resharper/VsDebugger/BreakpointDisabled.svg` **[check]**
- [ ] `actions/debug/detach` <- `/resharper/DotProfiler/Detach.svg`, `/resharper/expui/DotProfiler/Detach.svg` **[check]**
- [ ] `actions/debug/detach` <- `/resharper/RiderDotMemorySvg/Detach.svg` **[check]**
- [ ] `actions/debug/stack-trace` <- `/rider/stacktrace/Stacktrace.svg` **[check]**
- [ ] `actions/draw/color-picker` <- `/icons/colorPicker.svg` **[check]**
- [ ] `actions/draw/palette` <- `/gutter/colors.svg`, `/expui/gutter/colors.svg` **[check]**
- [ ] `actions/edit/copy` <- `/icons/newui/copy.svg` **[check]**
- [ ] `actions/edit/copy` <- `/resharper/DotProfiler/Copy.svg` **[check]**
- [ ] `actions/edit/delete` <- `/icons/delete.svg` **[check]**
- [ ] `actions/edit/delete` <- `/icons/spring_data/delete.svg`, `/icons/newui/spring_data/delete.svg` **[check]**
- [ ] `actions/edit/delete` <- `/icons/tools/delete.svg` **[check]**
- [ ] `actions/edit/delete` <- `/resharper/Common/Delete.svg`, `/resharper/expui/Common/Delete.svg` **[check]**
- [ ] `actions/edit/delete` <- `/resharper/DotProfiler/Delete.svg` **[check]**
- [ ] `actions/edit/delete` <- `/unityIcons/actions/gc.svg`, `/expui/unityIcons/actions/gc.svg`, `/expui/unityIcons/actions/gc@20x20.svg` **[check]**
- [ ] `actions/edit/edit` <- `/icons/tools/edit.svg` **[check]**
- [ ] `actions/edit/edit` <- `/images/intellij/python/pytools/frontend/expui/edit.svg` **[check]**
- [ ] `actions/edit/edit` <- `/modifiers/edit.svg` **[check]**
- [ ] `actions/edit/edit` <- `/resharper/DotProfiler/Edit.svg` **[check]**
- [ ] `actions/edit/filter` <- `/icons/filterHistory.svg`, `/icons/expui/filterHistory.svg` **[check]**
- [ ] `actions/edit/filter` <- `/resharper/Common/Filter.svg`, `/resharper/expui/Common/Filter.svg` **[check]**
- [ ] `actions/edit/filter` <- `/resharper/RiderDotMemorySvg/Filter.svg` **[check]**
- [ ] `actions/edit/paste` <- `/resharper/Common/Paste16x16.svg`, `/resharper/expui/Common/Paste16x16.svg` **[check]**
- [ ] `actions/edit/redo` <- `/modifiers/arrowright.svg` **[check]**
- [ ] `actions/edit/redo` <- `/resharper/Common/Redo.svg` **[check]**
- [ ] `actions/edit/redo` <- `/vcs/arrow_right.svg`, `/expui/vcs/arrowRight.svg` **[check]**
- [ ] `actions/edit/reset` <- `/icons/rollbackDB.svg`, `/icons/expui/rollback.svg` **[check]**
- [ ] `actions/edit/search` <- `/modifiers/search.svg` **[check]**
- [ ] `actions/edit/search` <- `/rider/gdScript/search.svg`, `/rider/expui/gdScript/search.svg` **[check]**
- [ ] `actions/edit/undo` <- `/resharper/Common/Undo.svg`, `/resharper/expui/Common/Undo.svg` **[check]**
- [ ] `actions/favourites/favourites` <- `/ide/rating.svg` **[check]**
- [ ] `actions/favourites/favourites` <- `/resharper/DotProfiler/Favorite.svg` **[check]**
- [ ] `actions/favourites/favourites-add` <- `/ide/like.svg` **[check]**
- [ ] `actions/favourites/favourites-add` <- `/images/nes/Like.svg` **[check]**
- [ ] `actions/favourites/favourites-remove` <- `/ide/dislike.svg` **[check]**
- [ ] `actions/favourites/favourites-remove` <- `/ide/dislikeSelected.svg` **[check]**
- [ ] `actions/favourites/favourites-remove` <- `/images/nes/Dislike.svg` **[check]**
- [ ] `actions/favourites/favourites-remove` <- `/images/nes/DislikeSelected.svg` **[check]**
- [ ] `actions/file/add-file` <- `/resharper/FeaturesEnvironment/AddFile.svg`, `/resharper/expui/FeaturesEnvironment/AddFile.svg` **[check]**
- [ ] `actions/file/diff` <- `/resharper/LocalHistory/Diff.svg`, `/resharper/expui/LocalHistory/Diff.svg` **[check]**
- [ ] `actions/file/document-edit` <- `/resharper/Common/DocumentEdit.svg` **[check]**
- [ ] `actions/file/document-left` <- `/resharper/PsiFeaturesUnsorted/AutoScrollToSource.svg`, `/resharper/expui/PsiFeaturesUnsorted/AutoScrollToSource.svg` **[check]**
- [ ] `actions/file/document-preview` <- `/icons/preview.svg` **[check]** or: actions/view/preview
- [ ] `actions/file/document-preview` <- `/resharper/RiderDotMemorySvg/PreviewDetails.svg` **[check]**
- [ ] `actions/file/document-preview` <- `/rider/gdScript/preview.svg`, `/rider/expui/gdScript/preview.svg` **[check]** or: actions/view/preview
- [ ] `actions/file/export` <- `/resharper/Common/Export.svg`, `/resharper/expui/Common/Export.svg` **[check]**
- [ ] `actions/file/export` <- `/resharper/DotProfiler/Export.svg` **[check]**

## A04: Same name, to be checked (3 of 6)

- [ ] `actions/folder/add-to-folder` <- `/toolbarDecorator/addFolder.svg` **[check]**
- [ ] `actions/folder/folder-move` <- `/icons/tools/move.svg` **[check]**
- [ ] `actions/folder/folder-share` <- `/modifiers/share.svg` **[check]**
- [ ] `actions/folder/import` <- `/icons/include.svg`, `/icons/newui/include.svg` **[check]**
- [ ] `actions/folder/import` <- `/nodes/include.svg`, `/expui/nodes/include.svg` **[check]**
- [ ] `actions/folder/import` <- `/resharper/DotProfiler/Import.svg` **[check]**
- [ ] `actions/folder/import` <- `/resharper/Options/ImportLayer4.svg`, `/resharper/StructuralSearch/Import.svg`, `/resharper/LiveTemplates/ImportLiveTemplate.svg` **[check]**
- [ ] `actions/folder/new-folder` <- `/resharper/LiveTemplates/NewFolderLiveTemplate.svg`, `/resharper/PsiFeaturesVisualStudioBackend/NewFolder.svg` **[check]**
- [ ] `actions/group/group` <- `/icons/group.svg`, `/icons/newui/group.svg` **[check]**
- [ ] `actions/group/group` <- `/modifiers/group.svg` **[check]**
- [ ] `actions/im/chat` <- `/modifiers/chat.svg` **[check]**
- [ ] `actions/im/chat` <- `/resharper/Common/Chat.svg` **[check]**
- [ ] `actions/layout/checkbox` <- `/resharper/PsiServices/Switch.svg` **[check]**
- [ ] `actions/layout/flag-checked` <- `/resharper/ExternalSources/FlagChecked.svg` **[check]**
- [ ] `actions/layout/flag-unchecked` <- `/resharper/ExternalSources/FlagUnchecked.svg` **[check]**
- [ ] `actions/layout/frame-layout` <- `/resharper/Common/View.svg`, `/resharper/expui/Common/View.svg` **[check]**
- [ ] `actions/layout/tool-window` <- `/icons.css/toolwindow.svg`, `/icons/css/toolwindow.svg` **[check]**
- [ ] `actions/layout/tool-window` <- `/icons/rust.svg`, `/icons/expui/rust.svg`, `/icons/toolWindow.svg`, `/icons/expui/toolWindow.svg`, `/icons/expui/rust@20x20.svg` **[check]**
- [ ] `actions/layout/tool-window` <- `/icons/toolwindow.svg`, `/icons/toolwindow@20x20.svg` **[check]**
- [ ] `actions/menu/dropdown` <- `/resharper/DotProfiler/Spinner.svg` **[check]**
- [ ] `actions/menu/dropdown-arrow` <- `/resharper/Common/DropDown.svg` **[check]** or: actions/menu/dropdown
- [ ] `actions/menu/menu-more` <- `/expui/general/windowsMenu@20x20.svg` **[check]**
- [ ] `actions/menu/menu-more` <- `/resharper/Common/More.svg`, `/resharper/expui/Common/More.svg` **[check]**
- [ ] `actions/navigation/collapse` <- `/resharper/PsiServices/Collapse.svg` **[check]** or: actions/navigation/tree-collapse
- [ ] `actions/navigation/expand` <- `/icons/pinChatTab.svg`, `/icons/expui/expand.svg` **[check]** or: actions/navigation/tree-expand
- [ ] `actions/navigation/expand` <- `/resharper/Common/Expand.svg` **[check]** or: actions/navigation/tree-expand
- [ ] `actions/navigation/external-link` <- `/resharper/DotProfiler/ExternalLink.svg` **[check]** or: actions/layout/vertical-split
- [ ] `actions/navigation/hierarchy` <- `/hierarchy/subtypes.svg`, `/expui/hierarchy/subtypes.svg` **[check]**
- [ ] `actions/navigation/hierarchy` <- `/hierarchy/supertypes.svg`, `/expui/hierarchy/supertypes.svg` **[check]**
- [ ] `actions/navigation/hierarchy` <- `/resharper/Services/Hierarchy.svg`, `/resharper/expui/Services/Hierarchy.svg` **[check]**
- [ ] `actions/navigation/move-back` <- `/resharper/Common/Left.svg`, `/resharper/expui/Common/Left.svg`, `/resharper/DotTraceCore/DotTraceBack.svg`, `/resharper/expui/DotTraceCore/DotTraceBack.svg` **[check]**
- [ ] `actions/navigation/move-down` <- `/modifiers/down.svg` **[check]**
- [ ] `actions/navigation/move-forward` <- `/resharper/Common/Forward.svg` **[check]**
- [ ] `actions/navigation/scroll-down` <- `/resharper/Services/ScrollDown.svg` **[check]**
- [ ] `actions/navigation/scroll-up` <- `/expui/general/scrollUp.svg`, `/runConfigurations/scroll_up.svg` **[check]**
- [ ] `actions/navigation/scroll-up` <- `/resharper/Services/ScrollUp.svg` **[check]**
- [ ] `actions/navigation/tree-collapse-all` <- `/resharper/Common/CollapseAll.svg`, `/resharper/expui/Common/CollapseAll.svg` **[check]**
- [ ] `actions/navigation/tree-expand` <- `/icons/expandHover.svg` **[check]**
- [ ] `actions/navigation/tree-expand-all` <- `/resharper/Common/ExpandAll.svg`, `/resharper/expui/Common/ExpandAll.svg` **[check]**
- [ ] `actions/player/pause` <- `/unityIcons/actions/pause.svg`, `/expui/unityIcons/actions/pause.svg`, `/expui/unityIcons/actions/pause@20x20.svg` **[check]** or: actions/code/class
- [ ] `actions/player/record` <- `/icons/groovy/record.svg`, `/icons/groovy/newui/record.svg` **[check]**
- [ ] `actions/player/record` <- `/modifiers/record.svg` **[check]**
- [ ] `actions/player/restart` <- `/expui/run/widget/restart.svg` **[check]**
- [ ] `actions/player/restart` <- `/resharper/DotProfiler/Restart.svg`, `/resharper/expui/DotProfiler/Restart.svg` **[check]**
- [ ] `actions/player/stop` <- `/modifiers/stop.svg`, `/icons/newui/modStop.svg`, `/expui/remoteServers/suspendScaled.svg` **[check]**
- [ ] `actions/player/stop` <- `/modifiers/suspend.svg` **[check]**
- [ ] `actions/player/stop` <- `/resharper/AIChat/Stop.svg`, `/resharper/expui/AIChat/Stop.svg` **[check]**
- [ ] `actions/player/stop` <- `/resharper/Common/Stop.svg` **[check]**
- [ ] `actions/profile/profile-run` <- `/resharper/DotProfiler/Profile.svg` **[check]**
- [ ] `actions/profile/profile-run` <- `/rider/welcome/profile.svg`, `/rider/expui/welcome/profile.svg` **[check]**
- [ ] `actions/refresh/refresh` <- `/modifiers/refresh.svg` **[check]**
- [ ] `actions/refresh/refresh` <- `/plugins/refresh.svg` **[check]**
- [ ] `actions/refresh/refresh` <- `/resharper/Common/Refresh.svg`, `/resharper/expui/Common/Refresh.svg` **[check]**

## A05: Same name, to be checked (4 of 6)

- [ ] `actions/refresh/refresh` <- `/resharper/DotProfiler/Refresh.svg` **[check]**
- [ ] `actions/run/execute` <- `/unityIcons/actions/execute.svg`, `/expui/unityIcons/actions/execute.svg`, `/expui/unityIcons/actions/execute@20x20.svg` **[check]**
- [ ] `actions/run/run` <- `/icons/run.svg` **[check]** or: actions/run/execute
- [ ] `actions/run/run` <- `/icons/send.svg` **[check]**
- [ ] `actions/run/run` <- `/modifiers/debug.svg`, `/icons/greenBugOverlap.svg`, `/icons/expui/greenBugOverlap.svg` **[check]**
- [ ] `actions/run/run` <- `/modifiers/run.svg`, `/expui/remoteServers/resumeScaled.svg` **[check]** or: actions/run/execute
- [ ] `actions/run/run` <- `/resharper/AIChat/Send.svg`, `/resharper/expui/AIChat/Send.svg` **[check]**
- [ ] `actions/run/run` <- `/resharper/Common/Send.svg` **[check]**
- [ ] `actions/run/run` <- `/resharper/PsiBuildScripts/Run.svg`, `/resharper/SolBuilderDuo/SolBuilderDuoDebug.svg` **[check]** or: actions/run/execute
- [ ] `actions/run/run` <- `/rider/welcome/debug.svg`, `/rider/expui/welcome/debug.svg` **[check]**
- [ ] `actions/run/run-configuration` <- `/icons/runConfiguration.svg` **[check]**
- [ ] `actions/run/run-error` <- `/expui/gutter/runError.svg`, `/runConfigurations/testState/red2.svg` **[check]**
- [ ] `actions/security/lock` <- `/icons/com/jetbrains/python/psi/nodes/lock.svg` **[check]**
- [ ] `actions/security/unlock` <- `/resharper/CallHierarchy/ReadWrite.svg`, `/resharper/PsiSymbols/ModifiersReadWrite.svg`, `/resharper/expui/CallHierarchy/ReadWrite.svg`, `/resharper/expui/PsiSymbols/ModifiersReadWrite.svg` **[check]**
- [ ] `actions/selection/cursor` <- `/icons/agentSetup/clients/cursor.svg` **[check]**
- [ ] `actions/selection/select-none` <- `/resharper/RiderDotMemorySvg/Unselectall.svg`, `/resharper/RiderDotMemorySvg/UnselectallRiderLight.svg` **[check]**
- [ ] `actions/shop/cart` <- `/language/ruby.svg` **[check]**
- [ ] `actions/step/force-step-over` <- `/debugger/forceStepOver.svg`, `/expui/run/forceStepOver.svg` **[check]**
- [ ] `actions/step/force-step-over` <- `/resharper/Debugger/ForceStepOver.svg` **[check]**
- [ ] `actions/step/smart-step-into` <- `/resharper/Debugger/SmartStepInto.svg` **[check]**
- [ ] `actions/step/step-out` <- `/resharper/Debugger/StepOut.svg` **[check]**
- [ ] `actions/step/step-over` <- `/resharper/Debugger/TraceOver.svg` **[check]**
- [ ] `actions/step/trace-into` <- `/resharper/Debugger/TraceInto.svg` **[check]**
- [ ] `actions/symbols/add` <- `/icons/add.svg` **[check]**
- [ ] `actions/symbols/add` <- `/resharper/AIChat/Add.svg`, `/resharper/AIChat/Attach.svg`, `/resharper/expui/AIChat/Add.svg`, `/resharper/expui/AIChat/Attach.svg` **[check]**
- [ ] `actions/symbols/add` <- `/resharper/CallHierarchy/Add.svg` **[check]**
- [ ] `actions/symbols/add` <- `/resharper/DotProfiler/Add.svg` **[check]**
- [ ] `actions/symbols/close` <- `/icons/newui/close.svg` **[check]**
- [ ] `actions/symbols/close` <- `/resharper/Common/Close.svg`, `/resharper/expui/Common/Close.svg` **[check]**
- [ ] `actions/symbols/close` <- `/resharper/ToolWindowButtons/Close.svg` **[check]**
- [ ] `actions/symbols/close-hover` <- `/resharper/ToolWindowButtons/CloseHover.svg` **[check]**
- [ ] `actions/symbols/error` <- `/icons/failed.svg`, `/icons/newui/failed.svg`, `/icons/inspectionKts/error.svg` **[check]**
- [ ] `actions/symbols/error` <- `/resharper/AIChat/Error.svg` **[check]**
- [ ] `actions/symbols/error` <- `/resharper/Common/Error.svg`, `/resharper/expui/Common/Error.svg` **[check]**
- [ ] `actions/symbols/error` <- `/resharper/MessageBox/ErrorDialog.svg` **[check]**
- [ ] `actions/symbols/error` <- `/unityIcons/ide/error.svg`, `/expui/unityIcons/ide/error.svg` **[check]**
- [ ] `actions/symbols/help` <- `/icons/ContextHelp.svg` **[check]**
- [ ] `actions/symbols/help` <- `/resharper/MessageBox/QuestionDialog.svg` **[check]**
- [ ] `actions/symbols/information` <- `/resharper/AIChat/Information.svg` **[check]**
- [ ] `actions/symbols/information` <- `/resharper/MessageBox/InformationDialog.svg` **[check]**
- [ ] `actions/symbols/question` <- `/icons/newui/unknown.svg` **[check]** or: mime/file, mime/unknown-file
- [ ] `actions/symbols/question` <- `/resharper/DotCover/Unknown.svg` **[check]** or: mime/file, mime/unknown-file
- [ ] `actions/symbols/remove` <- `/debugger/killProcess.svg`, `/expui/run/killProcess.svg` **[check]**
- [ ] `actions/symbols/remove` <- `/diff/remove.svg` **[check]** or: actions/symbols/remove-inline, actions/edit/delete
- [ ] `actions/symbols/remove` <- `/icons/remove.svg` **[check]** or: actions/symbols/remove-inline, actions/edit/delete
- [ ] `actions/symbols/remove` <- `/resharper/DotProfiler/Remove.svg` **[check]** or: actions/symbols/remove-inline, actions/edit/delete
- [ ] `actions/symbols/remove` <- `/welcome/recentProjects/remove.svg` **[check]** or: actions/symbols/remove-inline, actions/edit/delete
- [ ] `actions/symbols/warning` <- `/resharper/DotProfiler/Warning.svg` **[check]**
- [ ] `actions/symbols/warning` <- `/resharper/MessageBox/WarningDialog.svg` **[check]**
- [ ] `actions/system/activities` <- `/expui/toolwindows/task.svg`, `/expui/toolwindows/task@20x20.svg` **[check]**
- [ ] `actions/system/activities` <- `/icons/categories/Activities.svg`, `/org/jetbrains/plugins/emojipicker/icons/categories/Activities.svg` **[check]**
- [ ] `actions/system/activities` <- `/modifiers/kotlin.svg`, `/icons/kotlinLayer.svg` **[check]**

## A06: Same name, to be checked (5 of 6)

- [ ] `actions/system/activities` <- `/org/jetbrains/kotlin/idea/icons/kotlin13.svg`, `/org/jetbrains/kotlin/idea/icons/expui/kotlinToolWindow.svg`, `/org/jetbrains/kotlin/idea/icons/expui/kotlinToolWindow@20x20.svg` **[check]**
- [ ] `actions/system/activities` <- `/resharper/PsiBuildScripts/Task.svg` **[check]**
- [ ] `actions/system/install` <- `/images/intellij/python/pytools/frontend/expui/install.svg` **[check]**
- [ ] `actions/system/shutdown` <- `/resharper/DpaCore/Power.svg`, `/resharper/expui/DpaCore/Power.svg` **[check]**
- [ ] `actions/table/column-index` <- `/icons/colIndex.svg`, `/icons/expui/columnIndex.svg` **[check]**
- [ ] `actions/table/table` <- `/icons/editor_actions/table.svg`, `/icons/expui/editorActions/table.svg` **[check]**
- [ ] `actions/table/table` <- `/modifiers/table.svg` **[check]**
- [ ] `actions/tag/tag` <- `/nodes/tag.svg`, `/expui/nodes/tag.svg` **[check]**
- [ ] `actions/test/unit-test` <- `/resharper/DotProfilerAppKind/UnitTest.svg` **[check]**
- [ ] `actions/test/unit-test-run` <- `/icons/runTest.svg`, `/icons/expui/runTest.svg` **[check]**
- [ ] `actions/text/text` <- `/icons/string.svg`, `/icons/expui/string.svg`, `/icons/editor_actions/leftAlign.svg`, `/icons/expui/editorActions/leftAlign.svg` **[check]**
- [ ] `actions/tools/configure` <- `/icons/categories/Flags.svg`, `/org/jetbrains/plugins/emojipicker/icons/categories/Flags.svg` **[check]**
- [ ] `actions/tools/configure` <- `/icons/settings.svg` **[check]**
- [ ] `actions/tools/configure` <- `/images/intellij/python/pytools/frontend/expui/settings.svg` **[check]**
- [ ] `actions/tools/configure` <- `/modifiers/gear.svg` **[check]**
- [ ] `actions/tools/configure` <- `/resharper/AlteringFeatu/Gear.svg`, `/resharper/PsiBuildScripts/Settings.svg` **[check]**
- [ ] `actions/tools/configure` <- `/resharper/Common/Settings.svg` **[check]**
- [ ] `actions/tools/configure` <- `/resharper/ToolWindowButtons/Options.svg` **[check]**
- [ ] `actions/tools/gears` <- `/rider/inspections/TargetFramework.svg`, `/rider/expui/inspections/TargetFramework.svg` **[check]**
- [ ] `actions/tools/pin` <- `/resharper/Common/Pin.svg`, `/resharper/expui/Common/Pin.svg` **[check]**
- [ ] `actions/tools/tool` <- `/icons/ContextAction(RiderDark).svg`, `/icons/themes/dark/ContextAction.svg` **[check]**
- [ ] `actions/tools/tool` <- `/icons/ContextAction(RiderLight).svg`, `/rider/actions/realIntentionBulb.svg`, `/icons/themes/light/ContextAction.svg`, `/rider/expui/actions/realIntentionBulb.svg` **[check]**
- [ ] `actions/user/users` <- `/codeWithMe/users.svg`, `/icons/expui/userGroup.svg`, `/expui/codeWithMe/cwmUsers.svg`, `/expui/codeWithMe/cwmUsers@20x20.svg` **[check]**
- [ ] `actions/video/video` <- `/icons/embeds/video.svg` **[check]**
- [ ] `actions/window/window-inspect` <- `/rider/toolwindows/toolWindowSolutionExplorer.svg` **[check]**
- [ ] `actions/zoom/zoom-in` <- `/resharper/Diagramming/ZoomIn.svg` **[check]**
- [ ] `actions/zoom/zoom-out` <- `/resharper/Diagramming/ZoomOut.svg` **[check]**
- [ ] `apps/application` <- `/rider/runConfigurations/application.svg`, `/rider/expui/runConfigurations/application.svg` **[check]**
- [ ] `apps/console` <- `/icons/terminal.svg` **[check]**
- [ ] `apps/console` <- `/modifiers/console.svg` **[check]**
- [ ] `apps/console` <- `/rider/welcome/terminal.svg`, `/rider/expui/welcome/terminal.svg` **[check]**
- [ ] `apps/learn` <- `/expui/general/learn.svg` **[check]**
- [ ] `apps/services` <- `/icons/services.svg`, `/icons/newui/services.svg` **[check]**
- [ ] `apps/visual-studio` <- `/resharper/Common/VisualStudio.svg` **[check]**
- [ ] `apps/visual-studio` <- `/rider/toolwindows/Xcode.svg`, `/rider/expui/toolwindows/Xcode.svg`, `/rider/expui/toolwindows/Xcode@20x20.svg` **[check]**
- [ ] `apps/word` <- `/nodes/word.svg`, `/expui/nodes/word.svg` **[check]**
- [ ] `devices/cellphone` <- `/resharper/Xamarin/XamarinApplePhone.svg`, `/resharper/expui/Xamarin/XamarinApplePhone.svg` **[check]**
- [ ] `devices/cpu` <- `/icons/CPU.svg` **[check]**
- [ ] `devices/dram` <- `/resharper/DotProfiler/ProfileMemory.svg`, `/resharper/expui/DotProfiler/ProfileMemory.svg` **[check]** or: actions/profile/profile-memory
- [ ] `devices/hard-disk` <- `/icons/toolwindowFileSystem.svg` **[check]**
- [ ] `devices/hard-disk` <- `/rider/toolwindows/toolwindowFileSystem.svg` **[check]**
- [ ] `devices/keyboard` <- `/expui/general/keyboard.svg` **[check]**
- [ ] `devices/keyboard` <- `/icons/keyboard.svg` **[check]**
- [ ] `devices/keyboard` <- `/resharper/VsOptionPages/Keyboard.svg`, `/resharper/expui/VsOptionPages/Keyboard.svg` **[check]**
- [ ] `emblems/checkmark` <- `/resharper/AIChat/Success.svg` **[check]**
- [ ] `emblems/checkmark` <- `/resharper/Common/Success.svg` **[check]**
- [ ] `emblems/checkmark` <- `/resharper/DotTraceCore/Checked.svg`, `/resharper/expui/DotTraceCore/Checked.svg` **[check]**
- [ ] `emblems/error-mark` <- `/nodes/errorMark.svg` **[check]**
- [ ] `emblems/reference` <- `/resharper/PsiSymbols/Reference.svg`, `/resharper/expui/PsiSymbols/Reference.svg` **[check]**
- [ ] `emblems/reference` <- `/rider/Diagramming/usages.svg`, `/rider/expui/Diagramming/usages.svg`, `/resharper/PsiFeaturesUnsorted/FindDependentCode.svg`, `/resharper/expui/PsiFeaturesUnsorted/FindDependentCode.svg` **[check]**
- [ ] `emblems/warning-mark` <- `/nodes/warningMark.svg` **[check]**
- [ ] `mime/config-file` <- `/icons/com/intellij/python/pyproject/expui/toml.svg` **[check]**

## A07: Same name, to be checked (6 of 6)

- [ ] `mime/config-file` <- `/icons/config.svg`, `/icons/expui/config.svg` **[check]**
- [ ] `mime/config-file` <- `/modifiers/config.svg` **[check]**
- [ ] `mime/config-file` <- `/resharper/Common/Properties.svg`, `/resharper/expui/Common/Properties.svg` **[check]** or: preferences/preferences
- [ ] `mime/config-file` <- `/resharper/PsiCss/Css.svg` **[check]**
- [ ] `mime/core-dump` <- `/rider/toolwindows/toolWindowILViewer.svg`, `/rider/expui/toolwindows/toolWindowILViewer.svg`, `/rider/expui/toolwindows/toolWindowILViewer@20x20.svg` **[check]**
- [ ] `mime/cpp` <- `/rider/runConfigurations/cpp.svg`, `/rider/expui/runConfigurations/cpp.svg` **[check]**
- [ ] `mime/data-schema` <- `/gutter/dataSchema.svg`, `/expui/gutter/dataSchema.svg` **[check]**
- [ ] `mime/document` <- `/icons/template.svg` **[check]**
- [ ] `mime/file` <- `/icons/groovy/groovy_13x13.svg` **[check]**
- [ ] `mime/html` <- `/resharper/Ide/Html.svg`, `/resharper/Ide/ExportHtml.svg`, `/resharper/expui/Ide/Html.svg`, `/resharper/expui/Ide/ExportHtml.svg`, `/resharper/LiveTemplatesHtml/ScopeHtml.svg`, `/resharper/LiveTemplatesHtml/ScopeHtmlLike.svg`, `/resharper/expui/LiveTemplatesHtml/ScopeHtml.svg`, `/resharper/expui/LiveTemplatesHtml/ScopeHtmlLike.svg` **[check]**
- [ ] `mime/html` <- `/resharper/PsiHtml/Html.svg` **[check]**
- [ ] `mime/image-file` <- `/icons/image.svg` **[check]**
- [ ] `mime/json` <- `/resharper/PsiJavaScript/Json.svg`, `/resharper/expui/PsiJavaScript/Json.svg` **[check]**
- [ ] `mime/library` <- `/modifiers/library.svg` **[check]**
- [ ] `mime/library` <- `/resharper/Options/Library.svg`, `/resharper/expui/Options/Library.svg`, `/resharper/GrammarAndSpelling/Spelling.svg`, `/resharper/expui/GrammarAndSpelling/Spelling.svg` **[check]**
- [ ] `mime/razor-file` <- `/icons/groovy/annotationType.svg`, `/icons/groovy/newui/annotationType.svg` **[check]**
- [ ] `mime/settings-file` <- `/icons/configFile.svg` **[check]** or: mime/config-file
- [ ] `mime/text-file` <- `/icons/text.svg` **[check]** or: actions/text/text
- [ ] `mime/windows-file` <- `/fileTypes/microsoftWindows.svg`, `/rider/runConfigurations/uwp.svg`, `/expui/fileTypes/microsoftWindows.svg`, `/rider/expui/runConfigurations/uwp.svg` **[check]**
- [ ] `network/globe` <- `/gutter/web.svg`, `/expui/gutter/web.svg` **[check]**
- [ ] `network/globe` <- `/icons/embeds/web.svg` **[check]**
- [ ] `network/globe` <- `/modifiers/web.svg`, `/icons/WebOverlay.svg`, `/icons/expui/webOverlay.svg` **[check]**
- [ ] `objects/assembly` <- `/icons/expui/assembly.svg` **[check]**
- [ ] `objects/clock` <- `/icons/clock.svg`, `/icons/expui/toolWindowTimer.svg`, `/icons/newui/toolWindowTimer.svg`, `/icons/expui/toolWindowTimer@20x20.svg` **[check]**
- [ ] `objects/clock` <- `/modifiers/clock.svg` **[check]**
- [ ] `objects/database` <- `/icons/sql.svg`, `/icons/expui/sql.svg`, `/icons/newui/sql.svg`, `/expui/fileTypes/sql.svg` **[check]**
- [ ] `objects/key` <- `/modifiers/key.svg` **[check]**
- [ ] `objects/package-upgrade` <- `/images/intellij/python/pytools/frontend/expui/upgrade.svg` **[check]**
- [ ] `objects/plugin` <- `/icons/nodes/module.svg`, `/icons/expui/nodes/module.svg` **[check]** or: actions/code/module
- [ ] `objects/plugin` <- `/icons/plugin.svg` **[check]**
- [ ] `objects/plugin` <- `/modifiers/module.svg` **[check]** or: actions/code/module
- [ ] `objects/plugin` <- `/rider/welcome/plugin.svg`, `/rider/expui/welcome/plugin.svg` **[check]**
- [ ] `objects/project/add-project` <- `/icons/addProject.svg` **[check]**
- [ ] `objects/project/android-project` <- `/resharper/Xamarin/XamarinAndroid.svg`, `/resharper/expui/Xamarin/XamarinAndroid.svg` **[check]**
- [ ] `objects/project/project-unloaded` <- `/expui/nodes/unloadedProject.svg` **[check]**
- [ ] `objects/script` <- `/rider/schemaComparison/script.svg`, `/rider/expui/schemaComparison/script.svg` **[check]**
- [ ] `objects/stopwatch` <- `/actions/stopWatch.svg`, `/expui/actions/stopWatch.svg` **[check]**
- [ ] `objects/stopwatch` <- `/debugger/overhead.svg`, `/expui/debugger/overhead.svg`, `/expui/toolwindows/profiler.svg`, `/toolwindows/toolWindowProfiler.svg`, `/expui/toolwindows/profiler@20x20.svg` **[check]**
- [ ] `objects/stopwatch` <- `/icons/toolWindowIcon.svg` **[check]**
- [ ] `objects/stopwatch` <- `/rider/toolwindows/toolWindowDPA.svg`, `/rider/expui/toolwindows/toolWindowDPA.svg`, `/rider/expui/toolwindows/toolWindowDPA@20x20.svg` **[check]**
- [ ] `objects/tools` <- `/resharper/Ide/Tools.svg` **[check]**
- [ ] `objects/update` <- `/icons/ideUpdate.svg` **[check]**
- [ ] `objects/update` <- `/icons/spring_data/update.svg`, `/icons/newui/spring_data/update.svg` **[check]**
- [ ] `objects/update` <- `/rider/schemaComparison/update.svg`, `/rider/expui/schemaComparison/update.svg` **[check]**
- [ ] `objects/wand` <- `/icons/agents/junie.svg`, `/icons/agentSetup/clients/junie.svg` **[check]**
- [ ] `objects/wand` <- `/resharper/Common/Junie.svg`, `/resharper/expui/Common/Junie.svg` **[check]**
- [ ] `objects/wand` <- `/rider/gdScript/aiAssistant.svg`, `/rider/expui/gdScript/aiAssistant.svg` **[check]**
- [ ] `objects/wand-disabled` <- `/icons/previous/aiAssistantDisabled.svg`, `/icons/expui/previous/aiAssistantDisabled.svg` **[check]**
- [ ] `places/folder` <- `/icons/folder.svg`, `/icons/expui/folder.svg` **[check]**
- [ ] `places/folder` <- `/icons/folders/folder.svg` **[check]**
- [ ] `places/folder` <- `/resharper/DotProfiler/Folder.svg` **[check]**
- [ ] `places/home` <- `/expui/general/home.svg` **[check]**
- [ ] `places/home` <- `/javaee/home.svg`, `/expui/javaee/home.svg`, `/icons/javaee/home.svg`, `/icons/javaee/newui/home.svg` **[check]**
