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

### 2026-12-27 — mappings of R01 to R08 checked against the IDE's own icons — mapping, new-mark changed

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "We should not use my prior created icons as base for this clean slate approach", "This only applies to icons created in this repo". The maintainer chose to redo all of it from the IDE's meaning.
- **Why:** no artwork of the old icons was reused, but their mappings had decided which picture an IDE icon gets, and the R and N batches were a list of them.
- **Check:** all 1,562 mappings, in 753 groups of twins. For 577 groups the IDE's own icon was looked at next to ours. The other 176 belong to IDEs that aren't installed and were judged by their names only.
- **Result:** 1,333 mappings: 1,260 unchanged, 73 moved to a picture that fits better, 229 removed because no picture here fits. The removed ones show the IDE's icon until a D batch makes them; 56 of them are in no installed IDE and therefore not in the work list.
- **new-mark:** moved from the top right, its place in the old theme, to the bottom right, where the IDE has it. The other eight corner marks are in the IDE's corner.
- **Spare images:** 16 are used by no IDE path now. They are kept for the D batches and listed in missing-icons.md.
- **Work list and tool:** the R and N batches are gone, `icon-batches.py` no longer reads the old theme from git, `sister-matches.json` is deleted, and the D and A batches are numbered anew.
- **Verification:** every target exists; `check-icon.py --ai` for new-mark before the outer shadow: 0 errors. Not tried in a running IDE.
- **Moved:**
  - `actions/clock/history` → `actions/edit/search`: `/actions/searchWithHistory.svg`, `/expui/inline/searchHistory.svg`, `/inline/searchHistory.svg`
  - `actions/code/class` → `actions/code/abstract-class`: `/org/jetbrains/kotlin/idea/icons/abstractClassKotlin.svg`, `/org/jetbrains/kotlin/idea/icons/expui/abstractClassKotlin.svg`
  - `actions/code/class` → `actions/window/view-list-tree`: `/studio/icons/shell/tool-windows/component-tree.svg`
  - `actions/code/class` → `mime/schema`: `/icons/schema.svg`, `/icons/expui/schema.svg`, `/icons/newui/schema.svg`
  - `actions/code/watch` → `actions/symbols/eye`: `/icons/tools/read.svg`
  - `actions/draw/color-picker` → `objects/stopwatch`: `/resharper/DotTraceCore/UtrProfile.svg`, `/resharper/expui/DotTraceCore/UtrProfile.svg`
  - `actions/edit/redo` → `actions/navigation/move-forward`: `/diff/arrowRight.svg`
  - `actions/favourites/favourites` → `actions/tag/tag`: `/icons/new/currentBranchFavoriteLabel.svg`, `/icons/review/branchCurrent.svg`, `/icons/currentBranchFavoriteLabel.svg`
  - `actions/file/document-preview` → `actions/window/view-right`: `/actions/previewDetails.svg`, `/expui/general/previewVertically.svg`
  - `actions/localization/character-set` → `actions/text/grammar-inspection`: `/general/inspectionsTypos.svg`, `/expui/general/inspections/inspectionsTypos.svg`
  - `actions/refresh/refresh-arrows` → `objects/update`: `/plugins/updated.svg`
  - `actions/symbols/cancel` → `actions/edit/undo`: `/actions/inlineDropFrame.svg`
  - `actions/symbols/error` → `actions/symbols/warning`: `/toolwindows/toolWindowProblems.svg`, `/toolwindows/toolWindowProblemsEmpty.svg`, `/toolwindows/problems.svg`, `/expui/toolwindows/problems.svg`, `/expui/toolwindows/problems@20x20.svg`
  - `actions/symbols/help` → `actions/symbols/question`: `/general/questionDialog.svg`, `/expui/general/questionDialog.svg`
  - `actions/test/coverage` → `mime/document`: `/toolwindows/documentation.svg`
  - `actions/text/add-to-dictionary` → `actions/text/grammar-inspection`: `/icons/newui/addToDictionary.svg`, `/icons/spellcheck.svg`
  - `actions/text/data-comment` → `mime/xml`: `/resharper/PsiXml/XmlNode.svg`, `/resharper/PsiXaml/XamlPredefinedObjectElement.svg`, `/resharper/expui/PsiXml/XmlNode.svg`, `/resharper/expui/PsiXaml/XamlPredefinedObjectElement.svg`
  - `actions/window/split-vertically` → `actions/window/view-right-new`: `/actions/splitVertically.svg`, `/expui/diff/sideBySide.svg`, `/expui/general/splitVertically.svg`
  - `actions/window/view-right-new` → `actions/window/split-vertically`: `/actions/splitHorizontally.svg`, `/expui/general/splitHorizontally.svg`
  - `actions/window/window` → `actions/window/window-maximize`: `/actions/moveToWindow.svg`
  - `actions/window/window-maximize` → `actions/window/window-minimize`: `/general/openInToolWindow.svg`, `/expui/general/openInToolWindow.svg`
  - `devices/cellphone` → `devices/virtual-cellphone`: `/studio/icons/layout-editor/toolbar/virtual-devices.svg`
  - `devices/keyboard` → `actions/edit/edit`: `/icons/chat/editMode.svg`, `/icons/expui/chat/editMode.svg`
  - `mime/archive` → `actions/file/store-document`: `/expui/vcs/shelve.svg`, `/vcs/Shelve.svg`
  - `mime/core-dump` → `actions/video/camera`: `/actions/dump.svg`, `/expui/run/dumpThreads.svg`
  - `mime/file` → `mime/unknown-file`: `/fileTypes/unknown.svg`, `/expui/fileTypes/unknown.svg`
  - `mime/image-file` → `mime/resource-file`: `/resharper/LiveTemplatesResx/Resx.svg`, `/resharper/expui/LiveTemplatesResx/Resx.svg`
  - `mime/library` → `mime/archive`: `/nodes/ppJar.svg`
  - `mime/unknown-file` → `actions/symbols/question`: `/resharper/ProjectModel/Unknown.svg`, `/resharper/UnitTesting/StatusUnknown.svg`, `/nodes/unknown.svg`, `/expui/nodes/unknown.svg`, `/resharper/expui/ProjectModel/Unknown.svg`, `/resharper/expui/UnitTesting/StatusUnknown.svg`
  - `network/globe` → `actions/localization/character-set`: `/studio/icons/layout-editor/toolbar/language.svg`
  - `objects/book` → `mime/library`: `/nodes/ppLib.svg`
  - `places/folder` → `places/document-folder`: `/expui/nodes/sourceRoot.svg`, `/nodes/sourceRoot.svg`
  - `places/folder` → `places/folder-opened`: `/expui/inline/browse.svg`, `/resharper/Ide/FolderOpened.svg`, `/inline/browse.svg`, `/general/openDisk.svg`, `/general/openDiskHover.svg`, `/resharper/expui/Ide/FolderOpened.svg`
  - `places/folder` → `places/resources-folder`: `/rider/nodes/folderResources.svg`
- **Removed, by the picture they had:**
  - `actions/alignment/align-horizontal-baseline`: `/studio/icons/layout-editor/toolbar/barrier-horizontal.svg`
  - `actions/alignment/align-vertical-baseline`: `/studio/icons/layout-editor/toolbar/barrier-vertical.svg`
  - `actions/build/build`: `/icons/gradle.svg`, `/icons/expui/gradle.svg`, `/icons/toolWindowGradle.svg`, `/icons/expui/gradle@20x20.svg`, `/rider/roslyn/RoslynStatus.svg`
  - `actions/clock/history`: `/studio/icons/emulator/toolbar/snapshots.svg`
  - `actions/clock/recent`: `/resharper/DotProfiler/TempStorage.svg`, `/resharper/expui/DotProfiler/TempStorage.svg`
  - `actions/code/brackets`: `/ide/localScope.svg`, `/expui/ide/localScope.svg`, `/ide/localScopeAction.svg`
  - `actions/code/event`: `/icons/chat/mode/codeGeneration.svg`, `/studio/icons/layout-editor/palette/request-focus.svg`
  - `actions/code/git`: `/org/jetbrains/plugins/gitlab/gitLabToolWindow.svg`, `/org/jetbrains/plugins/gitlab/expui/gitLabToolWindow.svg`, `/org/jetbrains/plugins/gitlab/expui/gitLabToolWindow@20x20.svg`
  - `actions/code/internal`: `/expui/toolwindows/messages.svg`, `/toolwindows/messages.svg`, `/toolwindows/toolWindowMessages.svg`, `/expui/toolwindows/messages@20x20.svg`
  - `actions/code/module`: `/rider/templates/TemplateAspire.svg`, `/rider/expui/templates/TemplateAspire.svg`, `/icons/serviceAspire.svg`, `/icons/runConfigAspire.svg`, `/icons/expui/serviceAspire.svg`, `/icons/expui/runConfigAspire.svg`
  - `actions/code/package`: `/expui/actions/deploy.svg`, `/actions/deploy.svg`, `/nodes/deploy.svg`
  - `actions/code/struct`: `/studio/icons/layout-editor/palette/flow.svg`
  - `actions/code/text-box`: `/studio/icons/layout-editor/palette/image-button.svg`
  - `actions/code/threads`: `/rider/debugger/tasks.svg`, `/rider/expui/debugger/tasks.svg`
  - `actions/code/variable`: `/org/jetbrains/kotlin/idea/icons/objectKotlin.svg`, `/org/jetbrains/kotlin/idea/icons/expui/objectKotlin.svg`
  - `actions/edit/search`: `/actions/replace.svg`, `/expui/actions/replace.svg`
  - `actions/favourites/favourites-add`: `/icons/Like.svg`, `/icons/expui/Like.svg`
  - `actions/favourites/favourites-remove`: `/icons/Dislike.svg`, `/icons/expui/Dislike.svg`, `/icons/DislikeSelected.svg`, `/icons/expui/DislikeSelected.svg`
  - `actions/file/add-file`: `/resharper/ServicesNavigation/UsageInstanceCreation.svg`, `/resharper/expui/ServicesNavigation/UsageInstanceCreation.svg`
  - `actions/file/export`: `/resharper/ServicesNavigation/UsageRead.svg`, `/resharper/expui/ServicesNavigation/UsageRead.svg`
  - `actions/folder/import`: `/resharper/ServicesNavigation/UsageWrite.svg`, `/resharper/expui/ServicesNavigation/UsageWrite.svg`, `/studio/icons/layout-editor/palette/include.svg`
  - `actions/folder/new-folder`: `/actions/generatedFolder.svg`, `/expui/nodes/generatedSource.svg`, `/modules/generatedSourceRoot.svg`, `/nodes/generatedSource.svg`, `/expui/nodes/generated.svg`, `/expui/actions/generated.svg`, `/modules/generatedFolder.svg`
  - `actions/layout/service-layout`: `/studio/icons/layout-editor/palette/nav-host-fragment.svg`, `/studio/icons/layout-editor/palette/coordinator-layout.svg`
  - `actions/map/coordinate`: `/studio/icons/layout-editor/palette/constraint-set.svg`, `/studio/icons/layout-editor/toolbar/infer-constraints.svg`
  - `actions/network/connected`: `/icons/toolWindowEndpoints.svg`, `/icons/endpointsAction.svg`, `/icons/expui/endpoints.svg`, `/icons/expui/endpoints@20x20.svg`
  - `actions/refresh/refresh`: `/rider/debugger/hotReload.svg`, `/rider/expui/debugger/hotReload.svg`
  - `actions/run/run`: `/actions/startDebugger.svg`, `/resharper/Common/Debug.svg`, `/toolwindows/toolWindowDebugger.svg`, `/icons/chat/send.svg`, `/general/startDebugger.svg`, `/icons/expui/chat/send.svg`, `/expui/run/debug.svg`, `/resharper/expui/Common/Debug.svg`, `/expui/toolwindows/debug.svg`, `/expui/toolwindows/debug@20x20.svg`
  - `actions/selection/cursor`: `/general/locate.svg`, `/studio/icons/layout-editor/toolbar/pan-tool.svg`, `/expui/general/locate.svg`
  - `actions/selection/select-all`: `/studio/icons/layout-editor/palette/constraint-layout.svg`
  - `actions/shop/cart`: `/icons/chat/model/ruby.svg`, `/studio/icons/layout-editor/palette/ad-view.svg`
  - `actions/step/step-over`: `/expui/inline/newLine.svg`, `/actions/searchNewLine.svg`, `/actions/searchNewLineHover.svg`, `/inline/newLine.svg`
  - `actions/symbols/eye`: `/general/tbHidden.svg`, `/actions/toggleVisibility.svg`, `/actions/showCode.svg`, `/expui/actions/toggleVisibility.svg`
  - `actions/symbols/help`: `/resharper/Bulb/GhostBulb.svg`, `/resharper/expui/Bulb/GhostBulb.svg`
  - `actions/system/activities`: `/icons/task.svg`, `/studio/icons/shell/filetree/activity.svg`
  - `actions/user/user`: `/icons/agent.svg`
  - `actions/user/users`: `/codeWithMe/cwmLogoToolbar.svg`
  - `actions/view/preview`: `/studio/icons/layout-editor/toolbar/theme-button.svg`
  - `actions/window/view-right-new`: `/expui/general/previewHorizontally.svg`, `/general/previewHorizontally.svg`, `/actions/previewDetailsVertically.svg`
  - `actions/window/window-disabled`: `/icons/chat/context/autoContextOff.svg`
  - `actions/window/window-maximize`: `/studio/icons/layout-editor/palette/view-switcher.svg`
  - `apps/learn`: `/icons/skills.svg`, `/icons/skills@32x32.svg`
  - `apps/services`: `/expui/webReferences/openApi.svg`, `/webReferences/openApi.svg`, `/icons/oas/openapi.svg`, `/icons/expui/openApi.svg`, `/webreferences/openapi.svg`
  - `apps/visual-studio`: `/toolbar/Xcode.svg`, `/icons/AzureDevOpsToolWindow.svg`, `/icons/main.svg`, `/icons/AzureDevOpsToolWindow@20x20.svg`
  - `devices/cpu`: `/icons/chat/model/brain.svg`
  - `devices/dram`: `/resharper/DpaCore/Loh.svg`, `/resharper/DpaCore/Soh.svg`, `/resharper/expui/DpaCore/Loh.svg`, `/resharper/expui/DpaCore/Soh.svg`
  - `devices/server`: `/scope/production.svg`, `/expui/nodes/mcpServerWidget.svg`, `/nodes/mcpServerWidget.svg`
  - `emblems/checkmark`: `/icons/markUnread.svg`, `/studio/icons/avd/status-decorator-online.svg`
  - `mime/config-file`: `/fileTypes/css.svg`, `/fileTypes/yaml.svg`, `/icons/toml-file.svg`, `/icons/newui/toml.svg`, `/expui/fileTypes/css.svg`, `/expui/fileTypes/yaml.svg`, `/images/intellij/python/community/impl/conda/common/expui/yaml.svg`, `/expui/fileTypes/toml.svg`
  - `mime/document`: `/nodes/template.svg`, `/icons/MarkdownPlugin.svg`, `/icons/dockerRegistry.svg`, `/expui/fileTypes/markdown.svg`, `/icons/expui/dockerRegistry.svg`, `/fileTypes/markdown.svg`, `/expui/nodes/template.svg`, `/icons/expui/markdown.svg`
  - `mime/file`: `/fileTypes/custom.svg`, `/expui/fileTypes/groovy.svg`, `/fileTypes/groovy.svg`, `/icons/groovy/groovyFile.svg`, `/icons/groovy/groovy_16x16.svg`, `/icons/groovy/newui/groovy.svg`, `/icons/groovy/groovy_outsideSources.svg`
  - `mime/html`: `/com/intellij/ws/rest/client/icons/expui/httpRequestsFiletype.svg`, `/icons/httpRequestsFiletype.svg`, `/icons/expui/httpRequestsFiletype.svg`, `/com/intellij/ws/rest/client/icons/httpRequestsFiletype.svg`, `/com/intellij/ws/rest/client/icons/http_requests_filetype.svg`
  - `mime/iso-file`: `/icons/expui/imagesList.svg`, `/icons/imagesList.svg`, `/icons/workloads.svg`, `/icons/ImagesList_2.svg`, `/icons/newui/workloads.svg`
  - `mime/json`: `/resharper/ServicesNavigation/UsageMethodParameterDeclaration.svg`, `/resharper/expui/ServicesNavigation/UsageMethodParameterDeclaration.svg`
  - `mime/list-file`: `/actions/report.svg`, `/expui/actions/report.svg`, `/resharper/ServicesNavigation/UsagePropertyTypeDeclaration.svg`, `/resharper/expui/ServicesNavigation/UsagePropertyTypeDeclaration.svg`
  - `mime/makefile`: `/icons/gradleFile.svg`
  - `mime/razor-file`: `/nodes/annotationtype.svg`, `/org/jetbrains/kotlin/idea/icons/annotationKotlin.svg`, `/expui/nodes/annotation.svg`, `/org/jetbrains/kotlin/idea/icons/expui/annotationKotlin.svg`
  - `mime/schema`: `/resharper/ServicesNavigation/UsageExtendedType.svg`, `/resharper/expui/ServicesNavigation/UsageExtendedType.svg`
  - `mime/script-file`: `/fileTypes/javaScript.svg`, `/icons/fileTypes/TypeScriptFile.svg`, `/icons/fileTypes/TypeScriptTest.svg`, `/icons/typescript/TypeScript_Compiler.svg`, `/icons/com/jetbrains/pythonCore/python/pythonConsoleToolWindow.svg`, `/fileTypes/TypeScriptFile.svg`, `/expui/fileTypes/javaScript.svg`, `/icons/JavaScript_debug_configuration.svg`, `/icons/expui/javaScriptDebugConfiguration.svg`, `/org/jetbrains/kotlin/idea/icons/wizard/js.svg`, `/org/jetbrains/kotlin/idea/icons/expui/wizard/js.svg`, `/expui/fileTypes/typeScript.svg`, `/icons/expui/fileTypes/typeScript.svg`, `/icons/expui/fileTypes/tsTest.svg`, `/icons/expui/typescript/toolWindowTypeScript.svg`, `/icons/expui/typescript/toolWindowTypeScript@20x20.svg`, `/icons/com/jetbrains/pythonCore/python/expui/pythonConsoleToolWindow.svg`, `/icons/com/jetbrains/pythonCore/python/expui/pythonConsoleToolWindow@20x20.svg`
  - `mime/symbol-file`: `/resharper/ServicesNavigation/UsageFieldTypeDeclaration.svg`, `/resharper/expui/ServicesNavigation/UsageFieldTypeDeclaration.svg`
  - `mime/xml`: `/resharper/ServicesNavigation/UsageTypeArgument.svg`, `/resharper/expui/ServicesNavigation/UsageTypeArgument.svg`
  - `objects/compass`: `/studio/icons/shell/tool-windows/app-quality-insights.svg`
  - `objects/plugin`: `/nodes/Module.svg`, `/expui/nodes/module.svg`, `/expui/nodes/module8x8.svg`, `/nodes/module.svg`, `/nodes/module8x8.svg`, `/studio/icons/shell/filetree/android-module.svg`, `/actions/moduleDirectory.svg`
  - `objects/script`: `/fileTypes/manifest.svg`, `/studio/icons/shell/filetree/manifest-file.svg`, `/expui/fileTypes/manifest.svg`
  - `objects/stopwatch`: `/resharper/DpaCore/ToolWindowIcon.svg`, `/resharper/expui/DpaCore/ToolWindowIcon.svg`, `/toolWindowDPA.svg`, `/studio/illustrations/common/disconnect-profiler.svg`
  - `objects/tools`: `/nodes/toolbox.svg`, `/studio/icons/layout-editor/toolbar/android-api.svg`
  - `objects/update`: `/rider/runConfigurations/IISApplication.svg`, `/rider/expui/runConfigurations/IISApplication.svg`
  - `objects/wand`: `/icons/air.svg`, `/icons/junie.svg`, `/icons/air@20x20.svg`, `/icons/junieGray.svg`, `/icons/claudeGray.svg`, `/intui/icons/bot-toolwindow.svg`, `/icons/agentSetup/clients/air.svg`
  - `places/folder`: `/rider/fileTypes/folderGit.svg`, `/rider/expui/fileTypes/folderGit.svg`, `/resharper/CodeCompletion/Abbreviation.svg`, `/resharper/ExternalSources/HeadersRoot.svg`, `/resharper/AssemblyExplorer/FolderReferencesOpened.svg`, `/unityIcons/Explorer/FolderGit.svg`, `/expui/unityIcons/Explorer/FolderGit.svg`, `/resharper/DotCover/CoverageTreeNodeSolutionFolder.svg`, `/resharper/AssemblyExplorer/FolderReferencesClosed.svg`

### 2026-12-27 — internal shadows of external-link and seven page icons — changed

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "external-link.svg has 2 shadows, document-left.svg and right has non-soft light inner shadow for some reason"
- **external-link:** the sister's 16 px drawing already has a pale blue shadow under the arrow; the agent had added a blurred one in R07. That one is removed.
- **Page icons:** `actions/file/document-left`, `document-right`, `add-list`, `edit-scheme`, `actions/clock/recent` and `actions/refresh/refresh-scheduled` had the blurred black shadow, which the sister's rule 8 asks for in generated `actions/` icons. They now have the crisp one of the `mime/` icons, dropped to the left because the object sticks out on the right. `actions/file/document-edit` had none, although the sister's master has one; it has the same now.
- **Rule:** in this repository the crisp shadow applies to every file page, see AGENTS.md. The sister's rule is unchanged.
- **Tool:** `lift()` in `icon_port.py` has the option `page` for pages that aren't in the usual place.
- **Verification:** all icons with an internal shadow, a page or the pale blue were compared with the sister's files. `check-icon.py --ai` before the outer shadow: 0 errors for all eight. Viewed in Inkscape and in jsvg, the SVG engine of the IDE. Not tried in a running IDE.

### 2026-12-27 — R08: 36 device, window, alignment, layout, transform and audio icons — new, mapping

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "do R08"
- **Concept:** the pictures of KDE-plasma-luna, unchanged in meaning.
- **Based on:** the sister's files listed under SVG; nothing from the old icons.
- **SVG:** in `src/main/resources/images/`, made with `instructions/icon_port.py`:
  - `actions/alignment/align-horizontal-baseline` <- `actions/alignment/align-horizontal-baseline`
  - `actions/alignment/align-horizontal-center` <- `actions/alignment/align-horizontal-center`
  - `actions/alignment/align-horizontal-left` <- `actions/alignment/align-horizontal-left`
  - `actions/alignment/align-horizontal-node` <- `actions/alignment/align-horizontal-node`
  - `actions/alignment/align-horizontal-right-out` <- `actions/alignment/align-horizontal-right-out`
  - `actions/alignment/align-horizontal-right` <- `actions/alignment/align-horizontal-right`
  - `actions/alignment/align-horizontal-top-out` <- `actions/alignment/align-vertical-top-out`
  - `actions/alignment/align-vertical-baseline` <- `actions/alignment/align-vertical-baseline`
  - `actions/alignment/align-vertical-bottom` <- `actions/alignment/align-vertical-bottom`
  - `actions/alignment/align-vertical-center` <- `actions/alignment/align-vertical-center`
  - `actions/alignment/align-vertical-node` <- `actions/alignment/align-vertical-node`
  - `actions/alignment/align-vertical-top` <- `actions/alignment/align-vertical-top`
  - `actions/draw/color-mode-invert-image` <- `actions/draw/color-mode-invert-image.16`
  - `actions/draw/draw-path` <- `actions/draw/draw-path.16`
  - `actions/favourites/favourites-add` <- `actions/favourites/favourites-add.16`
  - `actions/favourites/favourites-remove` <- `actions/favourites/favourites-remove.16`
  - `actions/folder/folder-share` <- `places/folder-publicshare.16`
  - `actions/layout/checkbox` <- `actions/gnumeric/gnumeric-object-checkbox.16`
  - `actions/layout/service-layout` <- `apps/process-system`
  - `actions/map/coordinate` <- `actions/draw/coordinate-axes`
  - `actions/menu/dropdown` <- `actions/menu/dropdown`
  - `actions/shop/cart` <- `actions/shop/cart.16`
  - `actions/system/shutdown` <- `actions/system/system-shutdown`
  - `actions/tab/tab` <- `actions/tab/tab.16`
  - `actions/transform/rotate-left` <- `actions/draw/object-rotate-left.16`
  - `actions/transform/rotate-right` <- `actions/draw/object-rotate-right.16`
  - `actions/video/camera` <- `devices/camera-photo`
  - `actions/view/preview` <- `actions/view/preview.16`
  - `actions/window/view-right-close` <- `actions/window/view-right-close.16`
  - `actions/window/view-right` <- `actions/window/view-sidetree.16`
  - `actions/window/window-disabled` <- `actions/window/window-blocked.16`
  - `devices/peripherals` <- `actions/window/dialog-input-devices.16`
  - `devices/virtual-cellphone` <- `devices/virtual-cellphone`
  - `network/pair-wireless` <- `network/pair-wireless`
  - `preferences/sound` <- `devices/sound-h.16`
  - `status/audio/sound-medium` <- `devices/sound-m.16`
  - The sister has no `.16.svg` of 19 of them. The 12 alignment icons among these are 16 px drawings already, but 11 to 14 px long.
  - Redrawn on whole pixels at 15 px, same picture: the lines of the 12 alignment icons (letters and arrows are the sister's), the line and nodes of `draw-path` (pen and nodes are the sister's) and all of `coordinate`, whose letters x, y, z are larger than in the master, where they would be 2 px high.
  - `color-mode-invert-image` and `preview` are enlarged from 14 to 15 px.
- **Shadow:** one outer shadow per icon; none for the 12 alignment icons, `draw-path` and `coordinate` (sister's section 7.3; the sister's `draw-path` has none at 16 px either). Internal shadows, blurred, where the sister has them: `folder-share`, `view-right-close`, `service-layout`.
- **Mappings:** 56, all paths of R08. They belong to IDEs that are not installed here, mostly Android Studio, so their own pictures could not be viewed; the choice of picture is that of the old theme.
- **Verification:** `check-icon.py --ai` before the outer shadow: 0 errors for all 36. Viewed at 16 and 64 px in Inkscape and in jsvg, the SVG engine of the IDE. All targets exist. Not tried in a running IDE.
- **Deviations:** the white ring of `shutdown` is 1 px instead of 1.25 px, the limit at 16 px.
- **Open issues:** `/icons/chat/model/ruby.svg` shows the shopping cart, as in the old theme; the name suggests something else.

### 2026-12-27 — class, abstract-class, build: no shadow on their lines — changed

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "Lets fix existing icons here that are affected by the shadow updated guidelines"
- **Rule:** the sister's section 7.3 now decides per shape: lines and plain letters have no shadow, solid objects beside them keep theirs.
- **Change:** the outer shadow lies only under the solid parts; the drawings are the same. Without shadow: the connecting lines of `actions/code/class` and `actions/code/abstract-class`, the letter A of the latter, and the three line arrows of `actions/build/build`.
- **Checked and left as they are:** all 221 icons with an outer shadow were viewed at 16 and 48 px. In the others the lines lie on a background or belong to a solid object (cables, speed lines, sound waves). The 22 icons without a shadow stay so: at 16 px their solid parts would blur the lines beside them (rule B).
- **Verification:** `check-icon.py --ai` before the outer shadow: 0 errors for all three. Compared at 16 px with the former version and with no shadow at all; viewed in jsvg, the SVG engine of the IDE. Not tried in a running IDE.
- **Open issues:** the sister's own PNGs `code-class` and `run-build` still have the shadow under the lines; not changed, because they are outside this task.

### 2026-12-27 — R07: 35 tag, clock, zoom, selection, sort, project, database, menu, file and device icons — new, mapping

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "do R07"
- **Concept:** the pictures of KDE-plasma-luna, unchanged in meaning.
- **Based on:** the sister's files listed under SVG; nothing from the old icons.
- **SVG:** in `src/main/resources/images/`, made with `instructions/icon_port.py`:
  - `actions/call/call-start` <- `actions/call/call-start`
  - `actions/clock/history` <- `actions/clock/history.16`
  - `actions/clock/recent` <- `actions/file/document-recent`, `mime/document.16`
  - `actions/database/database-changes` <- `actions/vcs/vcs-diff-cvs-cervisia.16`
  - `actions/draw/color-picker` <- `actions/draw/color-picker.16`
  - `actions/draw/grid` <- `actions/draw/grid.16`
  - `actions/im/chat` <- `actions/comment/comment`
  - `actions/layout/fit-content` <- `actions/zoom/zoom-expand.16`
  - `actions/localization/character-set` <- `actions/localization/character-set.16`
  - `actions/menu/menu-more` <- `actions/menu/menu.16`
  - `actions/navigation/external-link` <- `actions/network/link.16`
  - `actions/save/save-all` <- `actions/save/save-all`
  - `actions/selection/cursor` <- `actions/selection/arrow.16`
  - `actions/selection/select-all` <- `actions/selection/select-all.16`
  - `actions/selection/select-none` <- `actions/selection/select-none.16`
  - `actions/sort/sort-alphabetically` <- `actions/sort/sort-2`
  - `actions/sort/sort` <- `actions/sort/sort.16`
  - `actions/system/activities` <- `actions/system/activities`
  - `actions/tab/tab-new` <- `actions/tab/new-tab`
  - `actions/table/table` <- `actions/table/table.16`
  - `actions/tag/tag-delete` <- `actions/tag/tag-delete`
  - `actions/tag/tag` <- `actions/tag/tag.16`
  - `actions/virtual-machine/virtual-machines` <- `apps/virtual-machine-manager`
  - `actions/zoom/zoom-in` <- `actions/zoom/zoom-in`
  - `actions/zoom/zoom-original` <- `actions/zoom/zoom-original`
  - `actions/zoom/zoom-out` <- `actions/zoom/zoom-out`
  - `devices/cpu` <- `devices/cpu.16`
  - `devices/keyboard` <- `devices/keyboard`
  - `mime/font-file` <- `mime/font-file-ttf.16`
  - `objects/calendar` <- `objects/calendar`
  - `objects/project/cpp-project` <- `mime/cpp-project-file`
  - `objects/project/database-project` <- `mime/database-project`
  - `preferences/localization` <- `preferences/localization`
  - `preferences/preferences` <- `preferences/preferences`
  - `status/notification/notification-new` <- `actions/notification/notification-active`
  - The sister has no 16 px version of 19 of them; these are the master, scaled, except `recent`, which puts the master's clock on the 16 px page of `mime/document`.
  - `color-picker` is enlarged and `external-link` reduced to 15 px.
- **Shadow:** one outer shadow per icon, with two exceptions after the sister's section 7.3: `sort-alphabetically` has none, as in the sister's 16 px PNG `sort-name`; in `select-all` and `select-none` the dashed frame has none and the pointer has one, as in the sister's `edit-select-all-layers`. Internal shadows, blurred, where the sister has them: `tag-delete`, `recent`, `zoom-in`, `zoom-out`, `select-none`, `cpp-project`, `database-changes`, `preferences`, `tab-new`, `virtual-machines`, `external-link`.
- **Mappings:** 118, all paths of R07 except one: `/org/jetbrains/kotlin/idea/icons/expui/kotlin.svg`, the Kotlin file icon, showed the to-do list of `activities` in the old theme. It is moved to the line of `mime/kotlin-file` in the work list.
- **Verification:** `check-icon.py --ai` before the outer shadow: 0 errors for all 35. Viewed at 16 and 64 px in Inkscape and in jsvg, the SVG engine of the IDE. All targets exist. Not tried in a running IDE.
- **Deviations:** the white lines of `activities` are 1 px instead of 1.5 px, the limit at 16 px.
- **Tool:** `icon_port.py` has the function `line` for lines beside solid objects, and no longer leaves the attribute `data-inner` in the shadow. Older icons still have it; it has no effect.

### 2026-12-27 — 21 line icons of R01 to R06 without outer shadow — changed

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "It seems we also ignore rules about no shadows on icons with simple lines/black lines. for instance the step-out.svg has shadows when it should not. If the rule does not exist in the sister repo, add it there"
- **Reason:** the rule exists in the sister (section 7.3, "Leave the shadow out where it makes the icon blurry"), so nothing was added there. The agent had overlooked it here.
- **Change:** the outer shadow is removed, the drawings are the same: `actions/code/brackets`, `actions/code/branch`, `actions/code/git`, `actions/code/keyword`, `actions/code/regex`, `actions/code/thread`, `actions/code/watch`, `actions/favourites/rating-off`, `actions/step/run-to-caret`, `actions/step/step-out`, `actions/step/step-over`, `actions/step/trace-into`, `actions/symbols/commit`, `actions/symbols/remove`, `actions/text/grammar-inspection`, `actions/text/text-wrap`, `actions/vcs/cherry-pick`, `actions/vcs/merge`, `actions/vcs/pull-request`, `apps/dot-net`, `emblems/abstract-modifier`. The entries of R01 to R06 below describe them with a shadow.
- **How they were chosen:** by the typical cases of section 7.3, a measurement of how much shadow lies in the gaps at 16 px, the sister's PNGs (`text-wrap` has no shadow there) and the old icons of this theme (`keyword`, `regex`, `step-out`, `step-over`, `trace-into`, `grammar-inspection` and `dot-net` had none).
- **Tool:** `icon_port.py` has the function `no_shadow` for this.
- **Verification:** all 21 viewed at 16 and 64 px in jsvg, the SVG engine of the IDE. All targets exist. Not tried in a running IDE.

### 2026-12-27 — R06: 36 window, refresh, network, tool, text, user, run and version control icons — new, mapping

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "do R06"
- **Concept:** the pictures of KDE-plasma-luna, unchanged in meaning.
- **Based on:** the sister's files listed under SVG; nothing from the old icons.
- **SVG:** in `src/main/resources/images/`, made with `instructions/icon_port.py`:
  - `actions/build/build` <- `actions/code/build.16`
  - `actions/favourites/favourites` <- `actions/favourites/favourites.16`
  - `actions/favourites/rating-off` <- `actions/favourites/unrated.16`
  - `actions/network/connected` <- `network/connect-internet`
  - `actions/network/disconnect` <- `network/disconnect-internet`
  - `actions/network/download` <- `actions/network/edit-download.16`
  - `actions/network/upload` <- `actions/network/upload.16`
  - `actions/refresh/refresh-arrows` <- `actions/refresh/refresh`
  - `actions/refresh/refresh-scheduled` <- `actions/refresh/auto-reload`, `actions/refresh/refresh-page.16`
  - `actions/refresh/refresh` <- `actions/refresh/refresh-page.16`
  - `actions/run/run` <- `actions/code/run`
  - `actions/security/lock` <- `actions/security/lock.16`
  - `actions/security/unlock` <- `actions/security/unlock.16`
  - `actions/step/run-to-caret` <- `actions/navigation/bbox-next.16`
  - `actions/step/step-out` <- `actions/code/step-out`, `actions/code/step-over.16`
  - `actions/step/step-over` <- `actions/code/step-over.16`
  - `actions/step/trace-into` <- `actions/code/step-into`, `actions/code/step-over.16`
  - `actions/text/add-to-dictionary` <- `actions/text/add-to-dictionary`
  - `actions/text/data-comment` <- `actions/code/xml-node`
  - `actions/text/grammar-inspection` <- `actions/text/grammar-inspection`
  - `actions/text/text-wrap` <- `actions/text/text-wrap.16`
  - `actions/tools/configure` <- `actions/tools/configure`
  - `actions/tools/pin` <- `actions/tools/pin`
  - `actions/user/user` <- `actions/user/user`
  - `actions/user/users` <- `actions/user/users`
  - `actions/vcs/cherry-pick` <- `actions/code/cherry-pick`
  - `actions/vcs/fetch` <- `actions/code/fetch.16`
  - `actions/vcs/merge` <- `actions/code/merge-2.16`
  - `actions/vcs/pull-request` <- `actions/code/pull-request.16`
  - `actions/window/window-maximize` <- `actions/window/window-maximize.16`
  - `actions/window/window-minimize` <- `actions/window/window-minimize.16`
  - `network/browser` <- `network/browser`
  - `network/globe` <- `network/globe-light`
  - `network/network` <- `status/network/network-connected`
  - `objects/chart/line-chart` <- `actions/graphs/graph-line.16`
  - `objects/chart/pie` <- `objects/pie-chart.16`
  - The sister has no 16 px version of 15 of them; these are the master, scaled, except: `refresh-scheduled` puts the master's clock on the 16 px page of `refresh-page`, and `step-out` and `trace-into` have the master's arrow with the 16 px text lines of `step-over`.
  - `network` is made from the master although there is a 16 px version, because that one has dark screens and the master lit ones.
  - `step-over` is moved up 1 px into the content box. `grammar-inspection` is 16 px wide in the sister and reduced to 15 px.
- **Shadow:** one outer shadow per icon. Internal shadows, blurred, where the sister has them: `refresh-scheduled`, `add-to-dictionary`.
- **Mappings:** 251, all paths of R06.
- **Verification:** `check-icon.py --ai` before the outer shadow: 0 errors for all 36. Viewed at 16 and 64 px in Inkscape and in jsvg, the SVG engine of the IDE. All targets exist. Not tried in a running IDE.
- **Deviations:** outlines thinner than 0.3 px in the sister are 0.3 px here.
- **Tool:** in `icon_port.py`, `x.svg` in the list of sources names the master although a 16 px version exists.

### 2026-12-27 — R05: 33 navigation, device, folder, player, test and window icons — new, mapping; 2 icons changed

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "do R05"
- **Concept:** the pictures of KDE-plasma-luna, unchanged in meaning.
- **Based on:** the sister's files listed under SVG; nothing from the old icons.
- **SVG:** in `src/main/resources/images/`, made with `instructions/icon_port.py`:
  - `actions/folder/folder-move` <- `actions/folder/move-file`
  - `actions/folder/folder-open` <- `actions/folder/folder-open-2.16`
  - `actions/folder/folders` <- `actions/folder/folders`
  - `actions/folder/import` <- `actions/file/document-import.16`
  - `actions/folder/new-folder` <- `actions/folder/folder-new.16`
  - `actions/navigation/exit` <- `actions/navigation/exit`
  - `actions/navigation/expand` <- `actions/navigation/expand`
  - `actions/navigation/move-back` <- `actions/navigation/go-previous.16`
  - `actions/navigation/move-down` <- `actions/navigation/go-down.16`
  - `actions/navigation/move-forward` <- `actions/navigation/go-next.16`
  - `actions/navigation/move-up` <- `actions/navigation/go-up.16`
  - `actions/navigation/scroll-sync` <- `actions/window/synchronize-scrolling`
  - `actions/player/pause` <- `actions/player/pause.16`
  - `actions/player/play-first` <- `actions/player/skip-backwards.16`
  - `actions/player/skip-forward` <- `actions/player/skip-forward.16`
  - `actions/player/start` <- `actions/player/start.16`
  - `actions/player/stop` <- `actions/player/stop.16`
  - `actions/test/coverage` <- `preferences/security.16`
  - `actions/test/unit-test` <- `actions/code/unit-test.16`
  - `actions/window/split-vertically` <- `actions/window/split-vertically.16`
  - `actions/window/swap-panels` <- `actions/window/swap-panels.16`
  - `actions/window/view-list-tree` <- `actions/window/view-list-tree.16`
  - `actions/window/view-right-new` <- `actions/window/view-right-new.16`
  - `actions/window/window` <- `actions/window/window.16`
  - `devices/cellphone` <- `devices/cellphone`
  - `devices/dram` <- `devices/dram`
  - `devices/hard-disk` <- `devices/hard-disk`
  - `devices/hardware` <- `devices/hardware.16`
  - `devices/microphone` <- `devices/microphone.16`
  - `devices/mouse` <- `devices/mouse`
  - `devices/power-save` <- `preferences/preferences-system-power-management.16`
  - `devices/server-stopped` <- `status/virtual-machine/state_shutoff`
  - `devices/server` <- `devices/server`
  - The sister has no 16 px version of eleven of them; these are the master, scaled: `exit`, `expand`, `scroll-sync`, `cellphone`, `dram`, `hard-disk`, `mouse`, `server`, `server-stopped`, `folder-move`, `folders`.
  - The four `move-*` icons are 16 px wide in the sister and are reduced to 15 px. `microphone` and `unit-test` are fitted to 15 px.
- **Changed:** `actions/code/thread` (R02) and `actions/navigation/collapse` (R04). `icon_port.py` had cut their lines to 1 px; they have the sister's width again.
- **Shadow:** one outer shadow per icon. Internal shadows, blurred, where the sister has them: `server-stopped`, `split-vertically`, `view-right-new`.
- **Mappings:** 205, all paths of R05. `split-horizontally` is merged into `view-right-new`, and `view-tree` into `view-list-tree`. Also `/progress/pause.svg` -> `actions/player/pause`, which was open since R01.
- **Verification:** `check-icon.py --ai` before the outer shadow: 0 errors for all 35. Viewed at 16 and 64 px in Inkscape and in jsvg, the SVG engine of the IDE. All targets exist. Not tried in a running IDE.
- **Deviations:** very simple icons with lines over 1 px carry the stroke-exception line (guide 6.4): `exit`, `expand`, `collapse`, `move-back`, `move-down`, `move-forward`, `move-up`, `pause`, `play-first`, `skip-forward`, `thread`. Outlines thinner than 0.3 px in the sister are 0.3 px here.
- **Tool:** `icon_port.py` has the option `glyph` for this exception.

### 2026-12-27 — Shadows of 39 layered icons of R01 to R04 — changed

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "is there a reason we did not follow the inner shadow rules for the mime icons?", then: "Yes, this repos rules are an extension to sisters. The Values.txt is about outside shadows that are required to exist for the jetbrain theme specifically"
- **Reason:** the agent had written into AGENTS.md that the sister's internal shadows are left out and that every object gets the shadow of `Values.txt`. That was wrong: `Values.txt` is for the outer shadow of the whole icon only.
- **Change:** one outer shadow per icon, and the sister's internal shadows inside it, where the sister's icon has one in any size. The pictures, sources and mappings are the same. The entries of R01 to R04 below describe the shadows before this change.
  - On a file page (9, all in `mime/`): `html`, `image-file`, `iso-file`, `library`, `script-file`, `signature-file`, `symbol-file`, `unknown-file`, `virtual-machine-file`. `library` and `unknown-file` have none in soft light in the sister and match the others here, agreed with the maintainer.
  - Blurred (14): `actions/code/constructor`, `actions/code/delegate`, `actions/code/extension-method`, `actions/code/solution`, `actions/edit/caret-add`, `actions/edit/paste`, `actions/edit/rename`, `actions/file/add-list`, `actions/file/document-left`, `actions/file/document-right`, `actions/file/edit-scheme`, `actions/file/store-document`, `mime/resource-file`, `objects/update`
  - Only the outer shadow, as the sister has no internal one (16): `actions/code/enum`, `actions/code/enum-member`, `actions/edit/copy`, `actions/file/add-file`, `actions/file/document-analyze`, `actions/file/document-edit`, `actions/file/document-preview`, `actions/file/export`, `actions/file/patch`, `apps/remote-desktop`, `apps/services`, `mime/certificate`, `mime/config-file`, `places/desktop`, `places/folder-android`, `places/folder-windows`. In `certificate` the sister's is soft light on white, which can't be seen.
- **Deviations:** jsvg, the SVG engine of the IDE, ignores `mix-blend-mode` and draws solid black. So soft light is imitated with the squared gradient of the page. Compared with the sister's `html` and `application-x-smb-workgroup`, the mean colour difference inside the page is below 1 of 255.
- **Tool:** `icon_port.py` draws both kinds of shadow: `lift()` and `inner=`.
- **Verification:** `check-icon.py --ai` before the outer shadow: 0 errors for all 139. The other 100 icons look the same as before. All 39 viewed in Inkscape and jsvg. Not tried in a running IDE.

### 2026-12-27 — R04: 35 editing, app, file, emblem and navigation icons — new, mapping

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "do R04"
- **Concept:** the pictures of KDE-plasma-luna, unchanged in meaning.
- **Based on:** the sister's files listed under SVG; nothing from the old icons.
- **SVG:** in `src/main/resources/images/`, made with `instructions/icon_port.py`:
  - `actions/edit/undo` <- `actions/edit/edit-undo`
  - `actions/file/add-file` <- `actions/file/filenew.16`
  - `actions/file/add-list` <- `actions/file/list-new`, `actions/file/list.16`
  - `actions/file/diff` <- `actions/vcs/vcs-diff.16`
  - `actions/file/document-analyze` <- `actions/file/file-search.16`
  - `actions/file/document-edit` <- `actions/file/document-edit`, `mime/document.16`
  - `actions/file/document-left` <- `actions/code/scroll-to-source`, `mime/document.16`
  - `actions/file/document-preview` <- `actions/file/document-preview.16`
  - `actions/file/document-right` <- `actions/code/scroll-from-source`, `mime/document.16`
  - `actions/file/edit-scheme` <- `actions/window/dialog-xml-editor.16`
  - `actions/file/export` <- `actions/file/export-document.16`
  - `actions/file/patch` <- `actions/file/diff.16`
  - `actions/file/print` <- `devices/printer.16`
  - `actions/file/store-document` <- `actions/archive/archive-insert-directory.16`
  - `actions/navigation/collapse` <- `actions/navigation/collapse`
  - `actions/navigation/down-right` <- `actions/navigation/down-right`
  - `apps/application` <- `objects/window-xp.16`
  - `apps/calculator` <- `apps/calculator`
  - `apps/console` <- `apps/console.16`
  - `apps/dot-net` <- `logos/dotnet-wordmark`
  - `apps/execute-program` <- `actions/tools/run-dialog.16`
  - `apps/learn` <- `objects/wizard`
  - `apps/remote-desktop` <- `apps/remote-desktop`
  - `apps/services` <- `apps/services`
  - `apps/visual-studio` <- `apps/visual-studio`
  - `emblems/abstract-modifier` <- `actions/code/abstract`
  - `emblems/base-class` <- `actions/code/base`
  - `emblems/checkmark` <- `emblems/checkmark.16`
  - `emblems/error-mark` <- `actions/symbols/error`
  - `emblems/internal-mark` <- `actions/code/internal.16`
  - `emblems/pin-mark` <- `actions/tools/pin`
  - `emblems/private-modifier` <- `actions/security/lock.16`
  - `emblems/shortcut` <- `emblems/shortcut.16`
  - `emblems/static-mark` <- `actions/code/static.16`
  - `emblems/warning-mark` <- `actions/symbols/warning`
  - The sister has no 16 px version of 18 of them. Most are the master, scaled. `add-list`, `document-edit`, `document-left` and `document-right` put the master's star, pencil or arrow on the sister's 16 px page. `dot-net` leaves out the word "Microsoft" and the trademark sign, which can't be read at this size.
- **Shadow:** built in, one per object: 0.030625 × (width + height). Objects in front have their own. The sister's internal shadows in `error-mark`, `add-list`, `document-left`, `document-right` and `store-document` are left out.
- **Mappings:** 164, all paths of R04.
- **Verification:** `check-icon.py --ai` before the shadow: 0 errors for all 35. Viewed at 16 and 64 px in Inkscape and in jsvg, the SVG engine of the IDE. All targets exist. Not tried in a running IDE.
- **Deviations:** eight overlay badges carry the size-exception line and have about the place and size of the old marks: `abstract-modifier`, `error-mark`, `internal-mark`, `pin-mark`, `private-modifier`, `shortcut`, `static-mark`, `warning-mark`. `base-class` isn't a badge, so it is 15 px, larger than in the sister. Outlines thinner than 0.3 px in the sister are 0.3 px here.
- **Tool:** `icon_port.py` has a new function `named`, for sister files whose elements have no ids.

### 2026-12-27 — R03: 35 object, folder and editing icons — new, mapping

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "do R03"
- **Concept:** the pictures of KDE-plasma-luna, unchanged in meaning.
- **Based on:** the sister's files listed under SVG; nothing from the old icons.
- **SVG:** in `src/main/resources/images/`, made with `instructions/icon_port.py`:
  - `actions/edit/caret-add` <- `actions/text/add-multicaret`
  - `actions/edit/clean` <- `actions/edit/clean`
  - `actions/edit/copy` <- `actions/edit/copy.16`
  - `actions/edit/cut` <- `actions/edit/cut.16`
  - `actions/edit/delete` <- `places/trash-empty.16`
  - `actions/edit/edit` <- `actions/draw/pencil.16`
  - `actions/edit/filter` <- `actions/edit/filter.16`
  - `actions/edit/paste` <- `actions/edit/paste.16`
  - `actions/edit/redo` <- `actions/edit/edit-redo`
  - `actions/edit/rename` <- `actions/edit/rename.16`
  - `actions/edit/reset` <- `actions/edit/edit-reset`
  - `actions/edit/search` <- `actions/edit/search`
  - `objects/book` <- `objects/book.16`
  - `objects/chessboard` <- `actions/video/composite-track.16`
  - `objects/clock` <- `objects/clock.16`
  - `objects/compass` <- `objects/compass.16`
  - `objects/database` <- `objects/database.16`
  - `objects/key` <- `objects/key`
  - `objects/plugin` <- `objects/plugin.16`
  - `objects/script` <- `objects/script.16`
  - `objects/stopwatch` <- `actions/chronometer/chronometer`
  - `objects/tools` <- `objects/tools.16`
  - `objects/update` <- `apps/updates-2`
  - `objects/wand` <- `objects/wand.16`
  - `places/desktop` <- `places/desktop`
  - `places/document-folder` <- `places/my-documents.16`
  - `places/folder-android` <- `places/folder-android.16`
  - `places/folder-globe` <- `places/downloads.16`
  - `places/folder-opened` <- `places/folder-opened.16`
  - `places/folder-windows` <- `places/folder-windows.16`
  - `places/folder` <- `places/folder-closed.16`
  - `places/home` <- `places/home`
  - `places/library-folder` <- `places/library-folder`
  - `places/package-folder` <- `places/folder-flatpak.16`
  - `places/resources-folder` <- `places/my-pictures-2.16`
  - The sister has no 16 px version of ten of them; these are the master, scaled: `key`, `stopwatch`, `update`, `home`, `desktop`, `caret-add`, `clean`, `redo`, `reset`, `search`.
  - `chessboard` and `edit` are enlarged to the full 15 px.
- **Shadow:** built in, one per object: 0.030625 × (width + height). A second object in front has its own in `update`, `desktop`, `folder-android`, `folder-windows`, `caret-add`, `copy`, `paste` and `rename`. The sister's internal shadows in `update`, `caret-add` and `paste` are left out.
- **Mappings:** 257, all paths of R03. `web-folder` is merged into `folder-globe`.
- **Verification:** `check-icon.py --ai` before the shadow: 0 errors for all 35. Viewed at 16 and 64 px in Inkscape and in jsvg, the SVG engine of the IDE. All targets exist. Not tried in a running IDE.
- **Deviations:** outlines thinner than 0.3 px in the sister are 0.3 px here.
- **Tool:** `icon_port.py` has a new function `split`, for a master with an object in front.

### 2026-12-27 — R02: 35 code and symbol icons — new, mapping

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "do R02"
- **Concept:** the pictures of KDE-plasma-luna, unchanged in meaning.
- **Based on:** the sister's files listed under SVG; nothing from the old icons.
- **SVG:** in `src/main/resources/images/`, made with `instructions/icon_port.py`:
  - `actions/code/enum-member` <- `actions/code/enum-member`, `actions/code/enum.16`, `actions/code/member.16`
  - `actions/code/enum` <- `actions/code/enum.16`
  - `actions/code/event` <- `actions/code/event.16`
  - `actions/code/extension-method` <- `actions/code/extension-method`, `actions/code/code-function.16`
  - `actions/code/function` <- `actions/code/code-function.16`
  - `actions/code/git` <- `actions/code/git.16`
  - `actions/code/interface` <- `actions/code/interface.16`
  - `actions/code/internal` <- `actions/code/internal.16`
  - `actions/code/keyword` <- `actions/code/keyword.16`
  - `actions/code/member` <- `actions/code/member.16`
  - `actions/code/module` <- `actions/code/module.16`
  - `actions/code/package` <- `objects/software`
  - `actions/code/project` <- `actions/code/project.16`
  - `actions/code/regex` <- `actions/code/regex.16`
  - `actions/code/solution` <- `actions/code/solution`, `actions/code/project.16`
  - `actions/code/struct` <- `actions/code/package.16`
  - `actions/code/text-box` <- `actions/code/text-box.16`
  - `actions/code/thread` <- `actions/code/thread.16`
  - `actions/code/threads` <- `actions/code/threads.16`
  - `actions/code/variable` <- `actions/code/code-variable`
  - `actions/code/watch` <- `actions/code/watch.16`
  - `actions/symbols/add` <- `actions/symbols/add.16`
  - `actions/symbols/cancel` <- `actions/symbols/cancel`
  - `actions/symbols/commit` <- `actions/symbols/approved`
  - `actions/symbols/create` <- `emblems/new`
  - `actions/symbols/error` <- `actions/symbols/error`
  - `actions/symbols/eye` <- `actions/view/view-visible`
  - `actions/symbols/help` <- `actions/symbols/help`
  - `actions/symbols/information` <- `actions/symbols/information`
  - `actions/symbols/new-mark` <- `emblems/new`
  - `actions/symbols/note` <- `emblems/info`
  - `actions/symbols/question` <- `actions/symbols/question`
  - `actions/symbols/remove-inline` <- `actions/symbols/remove.16`
  - `actions/symbols/remove` <- `actions/edit/delete`
  - `actions/symbols/warning` <- `actions/symbols/warning`
  - The sister has no 16 px version of 17 of them. 14 are the master, scaled. `solution`, `enum-member` and `extension-method` combine parts of the sister's 16 px icons with parts of the master; `extension-method` has the 16 px cube of `code-function` in the master's violet.
  - `keyword`, `module`, `regex`, `struct`, `function`, `add` and `remove-inline` are enlarged to the full 15 px.
- **Shadow:** built in, one per object: 0.030625 × (width + height). The sister's internal shadows in `error`, `help`, `extension-method` and `solution` are left out.
- **Mappings:** 259, all paths of R02.
- **Verification:** `check-icon.py --ai` before the shadow: 0 errors for all 35. Viewed at 16 and 64 px in Inkscape and in jsvg, the SVG engine of the IDE. All targets exist. Not tried in a running IDE.
- **Deviations:** `new-mark` is an overlay badge, 8 px in the top right corner like the old mark, and carries the size-exception line. Outlines thinner than 0.3 px in the sister, such as the people in `member`, are 0.3 px here.
- **Tool:** `icon_port.py` can now mark overlay badges (`badge=`).

### 2026-12-27 — R01: 34 file-type and code icons — new, mapping

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "do R01"
- **Concept:** the pictures of KDE-plasma-luna, unchanged in meaning.
- **Based on:** the sister's files listed under SVG; nothing from the old icons.
- **SVG:** in `src/main/resources/images/`, made with `instructions/icon_port.py`:
  - `actions/code/abstract-class` <- `actions/code/code-abstract-class.16`
  - `actions/code/anonymous-method` <- `actions/code/anonymous-method`, `actions/code/code-function.16`
  - `actions/code/brackets` <- `actions/code/code-context`
  - `actions/code/branch` <- `actions/code/branch.16`
  - `actions/code/class` <- `actions/code/code-class.16`
  - `actions/code/constant` <- `actions/code/constant.16`
  - `actions/code/constructor` <- `actions/code/constructor`, `actions/code/code-function.16`
  - `actions/code/delegate` <- `actions/code/delegate`, `actions/code/code-function.16`
  - `mime/archive` <- `mime/archive`
  - `mime/c` <- `mime/c-source-file.16`
  - `mime/certificate` <- `mime/certificate`
  - `mime/config-file` <- `mime/config-file.16`
  - `mime/core-dump` <- `mime/binary.16`
  - `mime/csharp` <- `mime/cs-source-file.16`
  - `mime/document` <- `mime/document.16`
  - `mime/file` <- `mime/file.16`
  - `mime/h` <- `mime/header-file.16`
  - `mime/html` <- `mime/html.16`
  - `mime/image-file` <- `mime/image.16`
  - `mime/iso-file` <- `mime/iso-file.16`
  - `mime/json` <- `mime/json.16`
  - `mime/library` <- `mime/library.16`
  - `mime/list-file` <- `actions/file/list.16`
  - `mime/makefile` <- `mime/application-x-m4.16`
  - `mime/razor-file` <- `actions/code/annotation.16`
  - `mime/resource-file` <- `mime/resource-file`, `actions/window/window.16`, `actions/view/preview.16`, `mime/document.16`
  - `mime/schema` <- `mime/schema.16`
  - `mime/script-file` <- `mime/script-file.16`
  - `mime/signature-file` <- `mime/signature.16`
  - `mime/symbol-file` <- `mime/symbol-file`, `mime/file.16`
  - `mime/text-file` <- `mime/text-file.16`
  - `mime/unknown-file` <- `network/cookie`, `mime/document.16`
  - `mime/virtual-machine-file` <- `mime/application-x-smb-workgroup.16`
  - `mime/xml` <- `mime/xml.16`
  - The sister has no 16 px version of nine of them, so these were laid out here: `archive` and `brackets` are the master, scaled; `symbol-file`, `unknown-file` and `resource-file` put parts of the master on the sister's 16 px page or window; `anonymous-method`, `constructor` and `delegate` use the 16 px cube of `code-function` in the master's colours; `certificate` is redrawn with fewer lines, with the master's seal.
  - `text-file`, `config-file` and `anonymous-method` are enlarged to the full 15 px.
- **Shadow:** built in, one per object: 0.030625 × (width + height). The sister's internal shadows are left out.
- **Mappings:** 251, all paths of R01 except `/progress/pause.svg`. `settings-file` is merged into `config-file`.
- **Verification:** `check-icon.py --ai` before the shadow: 0 errors for all 34. Viewed at 16 and 64 px in Inkscape and in jsvg, the SVG engine of the IDE. All targets exist. Not tried in a running IDE.
- **Deviations:** strokes of 1 px in the sister's file page, and of 0.3 to 0.5 px in small parts.
- **Open issues:** `/progress/pause.svg` was mapped to the class icon, which can't be meant; map it to the pause icon when that is brought over. Until then the `class` line of R01 stays open.

### 2026-12-27 — all 585 old icons — deleted, mapping

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "Lets start a clean slate with the new rules in mind. We will replace all icons here", then "Lets remove all old from here, we should start clear".
- **Concept:** every icon is made anew through KDE-plasma-luna, in the batches of `missing-icons.md`.
- **Based on:** none
- **SVG:** deleted every SVG in `src/main/resources/images/` except the two in `theme/`, which aren't icons. The files are in commit `51e9832`.
- **Shadow:** none
- **Mappings:** all 1,485 lines of `icons` in `luna.theme.json` removed.
- **Verification:** the IDE paths in the work list are the same as before the removal; nothing else in the theme file changed.
- **Deviations:** none
- **Open issues:** until the batches are done, the IDE shows its own icons.

### 2026-12-27 — 24 duplicates — deleted, mapping

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "we still have duplicates, like add.svg, add-inline.svg, add-inline-hover.svg"
- **Concept:** one file per picture. Lighter hover copies, inline copies and older versions use the main icon.
- **Based on:** existing icons; no picture was changed.
- **SVG:** deleted, as `kept` <- `removed`:
  - `actions/symbols/add` <- `actions/symbols/add-inline`, `actions/symbols/add-inline-hover`
  - `actions/refresh/refresh` <- `actions/refresh/refresh-inline`, `actions/refresh/refresh-inline-hover`
  - `actions/edit/edit` <- `actions/edit/edit-hover`
  - `actions/edit/copy` <- `actions/edit/copy-inline`, `actions/edit/copy-inline-hover`
  - `actions/tools/configure` <- `actions/tools/gear`, `actions/tools/gear-hover`
  - `actions/tag/tag-delete` <- `actions/tag/tag-delete-hover`
  - `actions/code/variable` <- `actions/code/variable-hover`
  - `actions/code/regex` <- `actions/code/regex-hovered`
  - `actions/text/text` <- `actions/text/match-case`, `actions/text/match-case-hover`, `actions/text/match-case-selected`
  - `actions/draw/color-picker` <- `actions/profile/profile-sampling`
  - `actions/window/swap-panels` <- `actions/window/change-view`
  - `actions/network/disconnect` <- `actions/network/not-connected`
  - `actions/step/step-over` <- `actions/step/trace-over`
  - `actions/player/start` <- `actions/player/play-forward`
  - `actions/player/skip-forward` <- `actions/player/play-last`
  - `actions/favourites/favourites` <- `actions/favourites/rating-on`
  - `objects/plugin` <- `objects/plugin-logo`
  - `actions/test/unit-test` <- `actions/test/unit-test-gem`
- **Shadow:** unchanged
- **Mappings:** the 30 lines of the removed files point to the kept ones.
- **Verification:** all icons compared pairwise by shape and colour, similar pairs viewed; every other mapping is unchanged and all targets exist. Not tried in a running IDE.
- **Deviations:** none
- **Open issues:** these icons no longer change their picture on hover. `close-hover` stays, because its grey button is a different picture. `unit-test-gem`, redrawn earlier the same day, is among the removed files.

### 2026-12-27 — 27 old 256 px icons redrawn at 16 px (batch 1: test, run, profile, group, code, debug) — modified

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "Before start generating, lets fix existing ones", then "Go ahead" on the plan to redraw the remaining 256 px icons in batches.
- **Concept:** each icon keeps the idea and layout of its 256 px version, with fewer details so that it reads at 16 px. The pink cubes and boxes became red, like the maintainer's own 16 px `function`, `class`, `module` and `struct`.
- **Based on:** 16 px parts of this theme: `unit-test`, `unit-test-fixture`, `coverage`, `run`, `stop`, `reset`, `clock`, `dram`, `window`, `group`, `class`, `module`, `struct`, `function`, `text`, `file`, `shortcut`, `error-mark`; the play button from KDE-plasma-luna `actions/player/start.16`. Drawn from scratch: speed lines, stack pages, curved arrows, the bag of `delegate`, the arrow of `extension-method`, the cards and people of `enum-member`.
- **SVG:** in `src/main/resources/images/`:
  - `actions/code/`: `anonymous-method`, `extension-method`, `delegate`, `enum-member`
  - `actions/debug/`: `parallel-stacks`, `set-next-statement`, `show-current-frame`
  - `actions/group/`: `group-by-class`, `group-by-file`, `group-by-method`, `group-by-module`, `group-by-package`, `group-by-prefix`, `group-by-test`
  - `actions/player/`: `restart`
  - `actions/profile/`: `profile-run`, `profile-memory`, `profile-attach-window`
  - `actions/run/`: `run-with-coverage`
  - `actions/test/`: `unit-test-run`, `unit-test-run-all`, `unit-test-run-failed`, `unit-test-rerun`, `unit-test-stop`, `unit-test-continuous`, `unit-test-coverage`, `unit-test-gem`
- **Shadow:** built in, one per object, 0.030625 × (width + height) of the object; opacity 0.75, offset 0.5/0.5. The silhouette is a black copy of the object's shapes in one group, not one joined path.
- **Mappings:** none
- **Verification:** `check-icon.py --ai` before the shadow: 0 errors for all 27. Compared with the old versions at 16 and 64 px, and drawn with jsvg, the SVG engine of the IDE (Rider's copy), at both sizes. Not tried in a running IDE.
- **Deviations:** some small parts have strokes of 0.3 to 0.4 px, because they are scaled down.
- **Open issues:** `class-pink`, `constructor-pink` and `method` are still 256 px; nothing uses them.

### 2026-12-27 — 41 icons without a size, number-text-box — modified

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "Before start generating, lets fix existing ones", then "Go ahead" on the small fixes.
- **Concept:** unchanged.
- **Based on:** the icons themselves.
- **SVG:** added `width="16" height="16"` to:
  - `actions/code/`: `interface-lollipop`
  - `actions/debug/`: `breakpoint-disabled`, `breakpoint-verified`, `breakpoint`, `breakpoints-mute`, `breakpoints-view`, `evaluate-expression`
  - `actions/file/`: `add-file`, `add-list`, `documents`, `edit-scheme`, `list-changes`, `list-undo`
  - `actions/folder/`: `add-to-folder`, `new-folder`
  - `actions/symbols/`: `new-mark`
  - `actions/text/`: `data-comment`, `string-format-value`, `string-value`
  - `actions/window/`: `window-inspect-code`, `window-inspect`
  - `mime/`: `cmake-file`, `cpp`, `csharp`, `data-schema`, `font-file`, `h`, `html`, `ignore-file`, `json`, `makefile`, `script-file`, `xml`
  - `objects/`: `assembly-reference`, `assembly`, `script`
  - `objects/project/`: `csharp-project`, `project-in-progress`, `project-structure`, `project-unloaded`
  - `places/`: `assembly-folder`
  - Removed a screenshot of the Visual Studio toolbox, embedded outside the visible area, from `actions/layout/number-text-box`.
- **Shadow:** unchanged
- **Mappings:** none
- **Verification:** rendered at 64 px before and after: no pixel differs.
- **Deviations:** none
- **Open issues:** none

### 2026-12-27 — 611 icons — renamed, mapping, 10 deleted

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "Lets reorganize and remove duplicates first", then "Use topic folders" (the layout of KDE-plasma-luna).
- **Concept:** one topic folder per icon, names that describe the picture.
- **Based on:** the folders of the sister's `icons-svg/`.
- **SVG:** moved with `git mv`, contents unchanged, so no AI marker was added.
  - Deleted 10 more older versions, as `kept` <- `removed` (old names): `class` <- `icons/schema`; `dotNetExecutable` <- `rider/runConfigurations/dotNetExecutable`; `excecute-program` <- `rider/runConfigurations/launchSettings`; `filter` <- `general/activeFilter`; `folder-open` <- `actions/menu-open`; `internal` <- `PsiSymbols/Internal`; `internal-mark` <- `PsiSymbols/ModifiersInternal`; `property` <- `PsiSymbols/Property`; `table` <- `icons/table`; `window-minimize` <- `general/hideToolWindow`
  - `actions/alignment/`: `align-horizontal-baseline`, `align-horizontal-center`, `align-horizontal-left`, `align-horizontal-node`, `align-horizontal-right`, `align-horizontal-right-out`, `align-horizontal-top-out`, `align-vertical-baseline`, `align-vertical-bottom`, `align-vertical-center`, `align-vertical-node`, `align-vertical-top`
  - `actions/build/`: `build`, `build-module`, `build-script`, `build-selected`, `build-startup`, `build-sync`, `clean-project`, `rider/actions/cancelCompile` as `build-cancel`
  - `actions/call/`: `call-start`
  - `actions/clock/`: `history`, `recent`
  - `actions/code/`: `PsiSymbols/AnonymousMethod` as `anonymous-method`, `PsiSymbols/Class` as `class-pink`, `PsiSymbols/Constructor` as `constructor-pink`, `PsiSymbols/Delegate` as `delegate`, `PsiSymbols/EnumMember` as `enum-member`, `PsiSymbols/ExtensionMethod` as `extension-method`, `PsiSymbols/Interface` as `interface-lollipop`, `PsiSymbols/Method` as `method`, `abstract-class`, `add-interface`, `add-to-watch`, `analyze-dependency`, `brackets`, `branch`, `callee`, `caller`, `class`, `class-reference`, `code-completion`, `code-review`, `configurable-project`, `constant`, `constructor`, `destructor`, `enum`, `event`, `external-function`, `function`, `function-reference`, `generate-code`, `generated-property`, `git`, `interface`, `interface-error`, `interface-implement`, `interface-implemented`, `internal`, `keyword`, `macro`, `member`, `module`, `number`, `override`, `overrides`, `package`, `project`, `property`, `read-property`, `rect-brackets`, `refactor`, `regex`, `regex-hovered`, `solution`, `solution-filter`, `struct`, `text-box`, `thread`, `thread-active`, `thread-suspended`, `threads`, `variable`, `variable-hover`, `variable-view`, `watch`, `watch-class`, `write-property`
  - `actions/database/`: `database-changes`, `database-command`, `database-connect`, `database-records`, `database-time`, `icons/editData` as `table-edit`, `icons/manageDataSources` as `database-configure`
  - `actions/debug/`: `attach-to-process`, `breakpoint`, `breakpoint-disabled`, `breakpoint-verified`, `debugger/evaluateExpression` as `evaluate-expression`, `debugger/muteBreakpoints` as `breakpoints-mute`, `debugger/showCurrentFrame` as `show-current-frame`, `debugger/viewBreakpoints` as `breakpoints-view`, `detach`, `resharper/Debugger/SetNextStatement` as `set-next-statement`, `rider/debugger/parallelStacks` as `parallel-stacks`, `toolwindows/toolWindowStacktrace` as `stack-trace`
  - `actions/draw/`: `color-mode-invert-image`, `color-picker`, `draw-path`, `draw-path-disabled`, `grid`, `palette`
  - `actions/edit/`: `actions/AddMulticaret` as `caret-add`, `actions/CheckMulticaret` as `caret-check`, `actions/edit`, `actions/findBackward` as `find-backward`, `actions/findEntireFile` as `find-entire-file`, `actions/findForward` as `find-forward`, `actions/menu-cut` as `cut`, `actions/menu-paste` as `paste`, `clean`, `copy`, `delete`, `filter`, `general/inlineCopy` as `copy-inline`, `general/inlineCopyHover` as `copy-inline-hover`, `general/inline_edit_hovered` as `edit-hover`, `redo`, `rename`, `reset`, `resharper/Common/AddMissing` as `search-add`, `search`, `undo`
  - `actions/favourites/`: `favourites`, `favourites-add`, `favourites-remove`, `ide/feedbackRating` as `rating-off`, `ide/feedbackRatingOn` as `rating-on`
  - `actions/file/`: `actions/addList` as `add-list`, `actions/diagramDiff` as `diff-diagram`, `actions/diff`, `actions/diffWithClipboard` as `diff-clipboard`, `actions/dynamicUsages` as `list-undo`, `actions/editScheme` as `edit-scheme`, `actions/inSelection` as `document-selection`, `actions/intentionBulb` as `documents`, `actions/listChanges` as `list-changes`, `add-file`, `document-edit`, `document-preview`, `export`, `general/autoscrollFromSource` as `document-right`, `general/autoscrollToSource` as `document-left`, `general/print`, `patch`, `pull-file`, `resharper/PsiFeaturesUnsorted/FuncZoneAnalyze` as `document-analyze`, `send-to-editor`, `store-document`
  - `actions/folder/`: `actions/share` as `folder-share`, `add-to-folder`, `edit-folder`, `folder-open`, `folders`, `import`, `new-folder`, `resharper/Common/Move` as `folder-move`
  - `actions/group/`: `actions/GroupByClass` as `group-by-class`, `actions/GroupByFile` as `group-by-file`, `actions/GroupByModule` as `group-by-module`, `actions/GroupByPackage` as `group-by-package`, `actions/GroupByPrefix` as `group-by-prefix`, `actions/groupByMethod` as `group-by-method`, `actions/groupByTestProduction` as `group-by-test`, `group`
  - `actions/im/`: `chat`, `computer-chat`
  - `actions/layers/`: `add-layer`, `edit-layer`, `layer-layout`, `layers`
  - `actions/layout/`: `button`, `checkbox`, `create-horizontal-chain`, `form-component`, `fragments`, `frame-layout`, `frame-layout-semi`, `general/fitContent` as `fit-content`, `horizontal-chain`, `horizontal-chain-expand`, `horizontal-guide`, `horizontal-layout`, `horizontal-scroll-pane`, `horizontal-space`, `horizontal-split`, `image-button`, `label`, `layout-inspector`, `masked-text-box`, `multi-text-box`, `multi-text-box-autocomplete`, `number-text-box`, `progress-bar`, `radio`, `recycle-layout`, `resharper/Common/FlagChecked` as `flag-checked`, `resharper/Common/FlagUnchecked` as `flag-unchecked`, `resharper/WinForms/UserControl` as `user-control-window`, `scroll-layout`, `seek-bar`, `service-layout`, `status-bar`, `tab-item`, `text-box-autocomplete`, `tool-window`, `toolbar`, `user-control`, `vertical-guide`, `vertical-layout`, `vertical-scroll-pane`, `vertical-space`, `vertical-split`
  - `actions/localization/`: `character-set`
  - `actions/map/`: `coordinate`, `create-coordinate`, `delete-coordinate`
  - `actions/menu/`: `actions/more` as `menu-more`, `dropdown`, `general/dropdown` as `dropdown-arrow`
  - `actions/misc/`: `wait`
  - `actions/navigation/`: `actions/arrowCollapse` as `tree-collapse`, `actions/arrowExpand` as `tree-expand`, `actions/collapseall` as `tree-collapse-all`, `actions/exit`, `actions/expandall` as `tree-expand-all`, `actions/findAndShowNextMatches` as `arrow-down`, `actions/findAndShowPrevMatches` as `arrow-up`, `actions/synchronizeScrolling` as `scroll-sync`, `collapse`, `down-right`, `expand`, `expand-horizontal`, `expand-left`, `expand-right`, `expand-vertical`, `external-link`, `hierarchy`, `move-back`, `move-down`, `move-forward`, `move-up`, `scroll-down`, `scroll-middle`, `scroll-up`
  - `actions/network/`: `disconnect`, `download`, `globe-add`, `icons/connected`, `icons/not_connected` as `not-connected`, `upload`
  - `actions/player/`: `actions/play_back` as `play-back`, `actions/play_first` as `play-first`, `actions/play_forward` as `play-forward`, `actions/play_last` as `play-last`, `actions/restart`, `actions/resume`, `pause`, `record`, `skip-forward`, `start`, `stop`
  - `actions/profile/`: `actions/profile` as `profile-run`, `actions/startMemoryProfile` as `profile-memory`, `icons/ProfileAttach` as `profile-attach-window`, `profile-all`, `profile-attach`, `profile-cpu`, `profile-sampling`
  - `actions/refresh/`: `actions/buildAutoReloadChanges` as `refresh-scheduled`, `general/inlineRefresh` as `refresh-inline`, `general/inlineRefreshHover` as `refresh-inline-hover`, `plugins/updated` as `refresh-arrows`, `refresh`
  - `actions/run/`: `execute`, `general/runWithCoverage` as `run-with-coverage`, `rerun`, `rider/runConfigurations/multiRun` as `run-multiple`, `run`, `run-all`, `run-configuration`, `run-error`
  - `actions/save/`: `actions/menu-saveall` as `save-all`, `save`, `save-project`
  - `actions/security/`: `lock`, `unlock`
  - `actions/selection/`: `cursor`, `select-all`, `select-none`
  - `actions/shop/`: `cart`
  - `actions/sort/`: `icons/IntelliSort` as `sort-alphabetically`, `sort`
  - `actions/step/`: `actions/runToCursor` as `run-to-caret`, `actions/smartStepInto` as `smart-step-into`, `actions/stepOut` as `step-out`, `actions/traceInto` as `trace-into`, `actions/traceOver` as `trace-over`, `icons/actions/force_run_to_cursor` as `force-run-to-caret`, `icons/actions/force_step_over` as `force-step-over`, `run-to-cursor`, `step-over`
  - `actions/symbols/`: `actions/checkout`, `actions/close`, `actions/closeHovered` as `close-hover`, `actions/commit`, `actions/new` as `new-mark`, `add`, `cancel`, `error`, `eye`, `general/inlineAdd` as `add-inline`, `general/inlineAddHover` as `add-inline-hover`, `general/inspectionsErrorEmpty` as `error-empty`, `general/inspectionsMixed` as `error-warning`, `general/inspectionsOKEmpty` as `ok-empty`, `general/inspectionsWarningEmpty` as `warning-empty`, `general/note`, `general/remove` as `remove-inline`, `help`, `help-disabled`, `help-suggestion`, `help.semi` as `help-semi`, `information`, `question`, `remove`, `resharper/Common/Create` as `create`, `warning`
  - `actions/system/`: `activities`, `device-settings`, `install`, `shutdown`
  - `actions/tab/`: `actions/openNewTab` as `tab-new`, `tab`
  - `actions/table/`: `column`, `column-index`, `column-index-unique`, `column-key`, `table`, `table-select`
  - `actions/tag/`: `actions/deleteTag` as `tag-delete`, `actions/deleteTagHover` as `tag-delete-hover`, `tag`
  - `actions/test/`: `continuous-cover`, `cover-all`, `coverage`, `icons/toolwindowUnitTestCoverage` as `unit-test-coverage`, `not-covered`, `resharper/UnitTesting/RunAll` as `unit-test-run-all`, `resharper/UnitTesting/RunTest` as `unit-test-run`, `resharper/UnitTesting/StopTest` as `unit-test-stop`, `resharper/UnitTestingCoverage/ContinuousTestingModeRunAll` as `unit-test-continuous`, `rider/toolWindows/toolWindowUnitTesting` as `unit-test-gem`, `rider/unitTesting/RunFailedTests` as `unit-test-run-failed`, `rider/unitTesting/reRun` as `unit-test-rerun`, `unit-test`, `unit-test-fixture`, `unit-test-on`
  - `actions/text/`: `actions/highlighting` as `text-highlight`, `actions/matchCase` as `match-case`, `actions/matchCaseHover` as `match-case-hover`, `actions/matchCaseSelected` as `match-case-selected`, `add-to-dictionary`, `grammar-inspection`, `resharper/PsiResx/ResxDataComment` as `data-comment`, `resharper/PsiResx/ResxStringFormatValue` as `string-format-value`, `resharper/PsiResx/ResxStringValue` as `string-value`, `text`, `text-wrap`
  - `actions/tools/`: `ProjectModel/TargetFramework` as `gears`, `configure`, `ide/notification/gear`, `ide/notification/gearHover` as `gear-hover`, `pin`, `tool`, `unpinned`
  - `actions/transform/`: `rotate-left`, `rotate-right`
  - `actions/user/`: `user`, `users`
  - `actions/vcs/`: `icons/cherryPick` as `cherry-pick`, `vcs/fetch`, `vcs/merge`, `vcs/pull-request`
  - `actions/video/`: `camera`, `video`
  - `actions/view/`: `general/layoutEditorOnly` as `view-editor`, `general/layoutEditorPreview` as `view-editor-preview`, `general/layoutPreviewOnly` as `view-preview`, `preview`
  - `actions/virtual-machine/`: `icons/dockerCompose` as `virtual-machine-services`, `virtual-machines`, `virtual-machines-running`, `virtual-machines-stopped`
  - `actions/window/`: `actions/changeView` as `change-view`, `actions/showAsTree` as `view-tree`, `actions/splitHorizontally` as `split-horizontally`, `actions/splitVertically` as `split-vertically`, `actions/swapPanels` as `swap-panels`, `code-window`, `computer-code-window`, `debugger/restoreLayout` as `restore-layout`, `object-explorer`, `rider/toolWindows/toolWindowILViewer` as `window-inspect-code`, `rider/toolWindows/toolWindowSolutionExplorer` as `window-inspect`, `user-code-window`, `view-bottom`, `view-list-tree`, `view-right`, `view-right-close`, `view-right-new`, `window`, `window-bottom-right`, `window-disabled`, `window-enabled`, `window-left-bottom`, `window-left-top`, `window-maximize`, `window-minimize`, `window-overview`, `window-right-bottom`, `window-right-top`, `window-top-left`, `window-top-right`
  - `actions/zoom/`: `general/actualZoom` as `zoom-actual`, `zoom-in`, `zoom-original`, `zoom-out`
  - `apps/`: `application`, `calculator`, `console`, `dot-net`, `dotNetExecutable` as `dot-net-executable`, `editor`, `excecute-program` as `execute-program`, `icons/CMakeToolWindow` as `cmake`, `icons/OpenTerminal_13x13` as `terminal`, `learn`, `remote-desktop`, `scope/scratches` as `console-scheduled`, `services`, `visual-studio`, `web-browser`, `word`
  - `devices/`: `cancel-pair`, `cellphone`, `cpu`, `dram`, `general/inspectionsPowerSaveMode` as `power-save`, `general/mouse`, `hard-disk`, `hardware`, `keyboard`, `microphone`, `monitor`, `multiple-devices`, `peripherials` as `peripherals`, `server`, `server-running`, `server-stopped`, `temp-storage`, `virtual-cellphone`
  - `emblems/`: `ProjectModel/ShortcutOverlay` as `shortcut-overlay`, `PsiSymbols/BaseClass` as `base-class`, `PsiSymbols/ModifiersAbstract` as `abstract-modifier`, `PsiSymbols/ModifiersPrivate` as `private-modifier`, `PsiSymbols/ModifiersProtected` as `protected-modifier`, `PsiSymbols/ModifiersStatic` as `static-modifier`, `PsiSymbols/ModifiersVirtual` as `virtual-modifier`, `checkmark`, `error-mark`, `general/warningDecorator` as `warning-mark`, `internal-mark`, `pin-mark`, `protected` as `protected-mark`, `protected-internal-mark`, `reference`, `shortcut`, `static-mark`
  - `mime/`: `ProjectModel/Certificate` as `certificate`, `ProjectModel/MissingFile` as `missing-file`, `ProjectModel/ProjectPropertiesFile` as `properties-file`, `ProjectModel/ProjectTargetFile` as `target-file`, `ProjectModel/Unknown` as `unknown-file`, `android-file`, `archive`, `c`, `class-file`, `config-file`, `core-dump`, `cpp`, `csharp`, `data-flow`, `data-schema`, `document`, `file`, `fileTypes/shell` as `script-file`, `fileTypes/text` as `text-file`, `font-file`, `h`, `html`, `icons/CMake` as `cmake-file`, `ide/configFile` as `settings-file`, `iso-file`, `java-file`, `json`, `kotlin-file`, `library`, `list-file`, `makefile`, `razor-file`, `resharper/LiveTemplatesResx/Resx` as `image-file`, `resharper/PsiResx/ResxFile` as `resource-file`, `schema`, `signature-file`, `symbol-file`, `vcs/ignore_file` as `ignore-file`, `virtual-machine-file`, `windows-file`, `xml`
  - `network/`: `browser`, `globe`, `network`, `pair-wireless`
  - `objects/`: `ProjectModel/Assembly-16` as `assembly`, `ProjectModel/AssemblyReference-16` as `assembly-reference`, `ProjectModel/FrameworkRef` as `framework-reference`, `ProjectModel/FrameworkRefIssue` as `framework-reference-issue`, `ProjectModel/FrameworkRefLock` as `framework-reference-lock`, `actions/dependencyAnalyzer` as `assembly-analyze`, `book`, `calendar`, `chessboard`, `clock`, `compass`, `database`, `icons/aiAssistantDisabled` as `wand-disabled`, `icons/toolWindowDatabase` as `database-plain`, `key`, `nodes/ideaModule` as `plugin-module`, `nodes/pluginJB` as `plugin-jetbrains`, `nodes/pluginRestart` as `plugin-restart`, `nodes/pluginnotinstalled` as `plugin-not-installed`, `nodes/pluginobsolete` as `plugin-obsolete`, `plugin`, `plugins/pluginLogo` as `plugin-logo`, `remove-package`, `rider/nuget/upgrade` as `package-upgrade`, `script`, `stopwatch`, `tools`, `update`, `wand`
  - `objects/chart/`: `line-chart`, `pie`
  - `objects/project/`: `ProjectModel/CppProject` as `cpp-project`, `ProjectModel/CsharpProj` as `csharp-project-window`, `ProjectModel/DatabaseProject` as `database-project`, `ProjectModel/ProjectInProgress` as `project-in-progress`, `ProjectModel/ProjectProperties` as `project-properties`, `ProjectModel/ProjectTarget` as `project-target`, `ProjectModel/SharedProject` as `project-shared`, `ProjectModel/UnloadedProject` as `project-unloaded`, `add-project`, `android-project`, `csharp-project`, `general/projectStructure` as `project-structure`
  - `places/`: `ProjectModel/Assemblies` as `assembly-folder-open`, `ProjectModel/Assemblies-16` as `assembly-folder`, `ProjectModel/FolderWWWRootClosed` as `folder-globe`, `ProjectModel/FrameworkFolder` as `framework-folder`, `ProjectModel/MissingFolder` as `missing-folder`, `ProjectModel/SDKs` as `tools-folder`, `config-folder`, `desktop`, `document-folder`, `folder`, `folder-android`, `folder-apple`, `folder-opened`, `folder-windows`, `home`, `icons/serverObjectsGroup` as `server-folder`, `library-folder`, `modules/excludeRoot` as `folder-excluded`, `nodes/bookmarkGroup` as `folder-favourites`, `project-folder`, `resharper/AssemblyExplorer/NugetFolderClosed` as `package-folder`, `resources-folder`, `service-folder`, `test-folder`, `web-folder`
  - `preferences/`: `general/localization`, `preferences`, `sound`
  - `status/audio/`: `sound-medium`
  - `status/notification/`: `toolwindows/notificationsNew` as `notification-new`
  - `theme/`: `actions/rect-single-color`, `background`
- **Shadow:** none, no image changed
- **Mappings:** all 1485 point to the new paths; no IDE path was added or removed.
- **Verification:** the image behind each of the 1485 IDE paths rendered before and after this and the duplicate removal, and compared by pixels: 1332 the same, 153 changed, all of them replaced by the redraws listed here and in the entry below. Not checked in a running IDE.
- **Deviations:** nine icons are in a more specific folder than in the sister repository, see "Folders" in AGENTS.md.
- **Open issues:** 29 images have no mapping.

### 2026-12-27 — 231 duplicate images — deleted, mapping

- **Agent:** Claude Code / Claude Opus 5.6 (claude-opus-5-6)
- **Requested by / request:** maintainer (klapeto): "Lets reorganize and remove duplicates first". This entry covers the duplicates only.
- **Concept:** one file per picture. No image was drawn or edited.
- **Based on:** all 852 SVGs rendered at 64 px and compared by pixels, then near matches judged by eye.
- **SVG:** deleted 231 files, listed as `kept` <- `removed`, without `.svg`.
  - Same picture (67): `ProjectModel/FolderWWWRootClosed` <- `ProjectModel/FolderWWWRootOpened`; `actions/GroupByModule` <- `actions/GroupByModuleGroup`; `actions/arrowCollapse` <- `ide/collapse`, `ide/collapseHover`, `ide/notification/collapse`, `ide/notification/collapseHover`; `actions/arrowExpand` <- `ide/expand`, `ide/expandHover`, `ide/notification/expand`, `ide/notification/expandHover`; `actions/close` <- `actions/closeDarkGrey`, `ide/notification/close`; `actions/closeHovered` <- `ide/notification/closeHover`; `actions/commit` <- `toolwindows/toolWindowCommit`; `actions/dynamicUsages` <- `resharper/Common/Inline`; `actions/edit` <- `general/inline_edit`, `resharper/Common/Edit`; `actions/findAndShowNextMatches` <- `actions/findAndShowNextMatchesSmall`; `actions/findAndShowPrevMatches` <- `actions/findAndShowPrevMatchesSmall`; `actions/intentionBulb` <- `actions/intentionBulbGrey`; `actions/more` <- `general/windowsMenu`; `actions/runToCursor` <- `resharper/Debugger/RunToCursor`; `actions/smartStepInto` <- `debugger/smartStepInto`; `actions/traceInto` <- `resharper/Debugger/ForceStepInto`, `resharper/Debugger/TraceInto`; `column` <- `table-index`; `dot-net` <- `ProjectModel/DotNetCore`, `resharper/Common/DotNet`, `rider/runConfigurations/dotNetProject`; `fileTypes/shell` <- `fileTypes/TypeScriptFile`, `fileTypes/javaScript`, `icons/com/jetbrains/pythonCore/python/pythonConsoleToolWindow`, `icons/fileTypes/TypeScriptFile`, `icons/fileTypes/TypeScriptTest`, `icons/shFile`, `icons/typescript/TypeScript_Compiler`; `general/activeFilter` <- `general/filter`; `general/inlineRefresh` <- `actions/refresh`; `general/localization` <- `general/localizationSettings`; `group` <- `actions/groupBy`; `icons/IntelliSort` <- `objectBrowser/sorted`; `icons/actions/force_run_to_cursor` <- `resharper/Debugger/ForceRunToCursor`; `icons/connected` <- `icons/toolWindowEndpoints`, `toolwindows/toolWindowEndpoints`; `icons/dockerCompose` <- `icons/kubernetes_Y`; `icons/toolwindowUnitTestCoverage` <- `toolwindow/coverage`; `ide/feedbackRating` <- `ide/feedbackRatingFocused`; `ide/feedbackRatingOn` <- `ide/feedbackRatingFocusedOn`, `ide/feedbackRatingOnFocused`; `ide/notification/gearHover` <- `general/gearHover`; `information` <- `toolwindow/messages`; `move-back` <- `actions/back`; `move-down` <- `actions/moveDown`, `actions/nextOccurence`; `move-forward` <- `actions/forward`; `move-up` <- `actions/moveUp`, `actions/previousOccurence`; `nodes/pluginobsolete` <- `plugins/pluginLogoDisabled`; `razor-file` <- `annotation-file`; `resharper/LiveTemplatesResx/Resx` <- `fileTypes/image`, `icons/ImagesFileType`, `resharper/LiveTemplatesResx/ResX`; `resharper/PsiResx/ResxDataComment` <- `resharper/PsiXaml/XamlPredefinedObjectElement`, `resharper/PsiXml/XmlNode`; `rider/toolWindows/toolWindowUnitTesting` <- `resharper/UnitTesting/StatusAll`; `rider/unitTesting/RunFailedTests` <- `runConfigurations/rerunFailedTests`; `toolwindows/notificationsNew` <- `toolwindows/notificationsNewImportant`
  - Older version replaced by the maintainer's redraw or preferred copy (164): `ProjectModel/Assembly-16` <- `ProjectModel/Assembly`; `ProjectModel/AssemblyReference-16` <- `ProjectModel/AssemblyReference`; `ProjectModel/Unknown` <- `resharper/UnitTesting/StatusUnknown`; `add` <- `general/add`; `add-to-dictionary` <- `actions/addToDictionary`; `book` <- `nodes/ppLib`; `brackets` <- `PsiSymbols/Namespace`, `ide/localScope`; `branch` <- `toolwindows/toolWindowChanges`, `vcs/branch`; `build` <- `actions/compile`, `toolwindows/toolWindowBuild`; `c` <- `fileTypes/c`; `character-set` <- `general/inspectionsTypos`, `resharper/Services118n/Localization`; `checkmark` <- `actions/checked`, `actions/checked_selected`, `general/inspectionsOK`; `config-file` <- `fileTypes/config`, `fileTypes/css`, `fileTypes/editorConfig`, `fileTypes/properties`, `fileTypes/yaml`; `configure` <- `general/gear`, `general/gearPlain`, `general/settings`; `console` <- `icons/ssh`; `constant` <- `PsiSymbols/Const`, `PsiSymbols/LocalConst`; `cpp` <- `icons/fileTypes/cpp`; `csharp` <- `PsiCSharp/Csharp`, `resharper/LiveTemplatesCSharp/ScopeCS`; `csharp-project` <- `ProjectModel/CsharpProj-16`; `cursor` <- `general/locate`; `desktop` <- `nodes/desktop`; `document` <- `icons/MarkdownPlugin`; `document-preview` <- `actions/preview`, `actions/previewDetails`; `download` <- `actions/download`, `plugins/downloads`, `rider/nuget/restore`; `enum` <- `PsiSymbols/Enum`; `error` <- `general/balloonError`, `general/error`, `general/errorDialog`, `general/inspectionsError`, `general/notificationError`, `general/showError`, `ide/fatalError`, `ide/fatalError-read`, `plugins/modifierInvalid`, `resharper/Debugger/EncError`, `resharper/UnitTesting/StatusFailed`, `toolwindows/inspectionsErrorEmpty`, `toolwindows/toolWindowProblems`, `toolwindows/toolWindowProblemsEmpty`; `expand` <- `actions/inlayDropTriangle`; `eye` <- `actions/show`, `actions/toggleVisibility`, `general/inspectionsEye`, `general/tbHidden`; `favourites` <- `nodes/favorite`, `plugins/rating`, `toolwindows/toolWindowBookmarks`; `file` <- `fileTypes/any_type`, `fileTypes/custom`, `fileTypes/unknown`; `globe` <- `actions/inlayGlobe`, `general/web`; `h` <- `icons/fileTypes/h`; `hard-disk` <- `toolwindows/toolwindowFileSystem`; `hardware` <- `icons/dts`; `help` <- `actions/help`, `general/contextHelp`, `general/questionDialog`; `history` <- `vcs/history`, `vcs/historyInline`; `home` <- `nodes/homeFolder`; `html` <- `fileTypes/html`, `fileTypes/xhtml`; `information` <- `general/balloon`, `general/balloonInformation`, `general/information`, `general/informationDialog`, `general/notificationInfo`, `general/showInfos`, `toolwindows/notifications`; `json` <- `fileTypes/json`; `key` <- `icons/blueKey`; `keyword` <- `PsiSymbols/Keyword`; `learn` <- `img/featureTrainerToolWindow`; `library-folder` <- `nodes/libraryFolder`; `list-file` <- `actions/listFiles`, `toolwindows/toolWindowTodo`, `vcs/changelist`; `lock` <- `ide/readonly`; `makefile` <- `icons/makefile`; `package` <- `ProjectModel/NuGet`, `icons/npm_13`; `palette` <- `actions/colors`; `pause` <- `actions/pause`; `pin` <- `general/pin`, `general/pin_tab`; `plugin` <- `icons/devContainers`, `nodes/module`, `nodes/module8x8`, `nodes/plugin`; `preferences` <- `general/preferences`; `project` <- `ProjectModel/Project`, `ProjectModel/project-16`, `general/projectTab`, `nodes/project`, `toolwindows/toolWindowProject`; `project-folder` <- `ProjectModel/Projects`; `redo` <- `actions/redo`; `reset` <- `actions/resetView`, `actions/rollback`, `general/reset`; `resources-folder` <- `modules/resourcesRoot`, `rider/nodes/FolderResources`; `run` <- `actions/startDebugger`; `select-all` <- `actions/selectall`; `services` <- `toolwindows/toolWindowServices`; `solution` <- `rider/fileTypes/solution`; `stop` <- `actions/suspend`; `store-document` <- `vcs/shelveSilent`; `tag` <- `actions/annotate`, `resharper/PsiResx/ResxMetadata`, `vcs/currentBranchLabel`; `tools` <- `ProjectModel/SdkModule`, `general/externalTools`; `undo` <- `actions/undo`; `unit-test` <- `icons/GoogleTest`; `unlock` <- `ide/readwrite`; `update` <- `ide/notification/pluginUpdate`, `ide/notification/updates`; `upload` <- `rider/actions/publish`, `vcs/push`; `user` <- `ProjectModel/LayerSolutionPersonal`, `general/user`, `icons/review/defaultAvatar`, `vcs/author`; `users` <- `ProjectModel/LayerSolutionShared`, `icons/cwmAccess`; `variable` <- `PsiSymbols/Field`, `general/inlineVariables`; `variable-hover` <- `general/inlineVariablesHover`; `virtual-machines` <- `icons/docker`; `visual-studio` <- `icons/main`, `main`; `wand` <- `icons/aiAssistantToolWindow`; `warning` <- `general/balloonWarning`, `general/balloonWarning12`, `general/inspectionsWarning`, `general/notificationWarning`, `general/showWarning`, `general/warning`, `general/warningDialog`, `resharper/Common/Warning`; `xml` <- `fileTypes/xml`, `resharper/PsiXaml/XamlFile`, `resharper/PsiXml/XmlFile`; `zoom-in` <- `general/zoomIn`; `zoom-out` <- `general/zoomout`
- **Shadow:** none, no image changed
- **Mappings:** every mapping to a removed file now points to the kept one; no IDE path was added or removed.
- **Verification:** all mapping targets exist, compared with exact case; before/after sheet of the replaced versions viewed. Not checked in a running IDE.
- **Deviations:** none
- **Correction during the task:** 24 old files were symlinks. Two were first kept while their targets were removed; the artwork of `fileTypes/javaScript` and `fileTypes/image` was restored as `fileTypes/shell` and `resharper/LiveTemplatesResx/Resx`. No symlinks are left.
- **Open issues:** old versions that form a set with an old partner were kept (add/gear/rating hover and off states, `play_*`, step and connection icons). Images no mapping uses were kept unless they were duplicates.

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
