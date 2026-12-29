#!/usr/bin/env python3
"""Make the missing icons of this theme in batches. The IDE's own icons and names are the only basis.

Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

Usage (from the repository root; BATCH is an ID such as D03 or A01):
    icon-batches.py build [--force]          write instructions/missing-icons.md from the installed IDEs
    icon-batches.py build --append           keep the list and its batches, and add new batches for the icons
                                             that are neither mapped nor listed yet
    icon-batches.py show  BATCH              lines of the batch that are still open
    icon-batches.py refs  BATCH -o SHEET.png picture of the IDE's own icons (reference only), each followed by
                                             the theme's image it would get
                                             and the sister's version where there is one
    icon-batches.py parts WORD... -o SHEET.png  picture of this theme's icons whose path contains a word
    icon-batches.py map   BATCH [--to NAME=IMAGE ...] [--skip NAME ...] [-n]
                                             add the mappings. A lines go to the image they name; D lines,
                                             [check] and [choose] lines only with --to. NAME is the first path
                                             (or, on an A line, any path) of the line and stands for the whole
                                             line; IMAGE is a path under images/ without .svg.
                                             Never changes an existing mapping. -n = dry run
    icon-batches.py done  BATCH              tick the lines whose paths are all mapped to images with a
                                             "Source: KDE-plasma-luna" line

IDEs are read from the JetBrains Toolbox folder, or from $JETBRAINS_APPS, and Android Studio from its snap
or from $ANDROID_STUDIO. The plugins installed in addition to theirs come last, from the data folders of all
versions in ~/.local/share/JetBrains and ~/.local/share/Google, or from $JETBRAINS_PLUGINS (separated by ':').
Needs: inkscape and Pillow for refs and parts. See instructions/batch-icons.md.
"""
import argparse, collections, hashlib, json, os, pathlib, re, subprocess, sys, tempfile, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
RES = ROOT / 'src/main/resources'
THEME = RES / 'theme/luna.theme.json'
LIST = ROOT / 'instructions/missing-icons.md'
SISTER = ROOT.parent / 'KDE-plasma-luna/icons-svg'
DRAW = ROOT / 'instructions/needs-drawing.json'  # {IDE path: why}: looked at, no existing icon fits, so it goes to D
APPS = pathlib.Path(os.environ.get('JETBRAINS_APPS', pathlib.Path.home() / '.local/share/JetBrains/Toolbox/apps'))
STUDIO = pathlib.Path(os.environ.get('ANDROID_STUDIO', '/snap/android-studio/current'))
PLUGINS = [pathlib.Path(p) for p in os.environ.get('JETBRAINS_PLUGINS', ':'.join(
    str(pathlib.Path.home() / '.local/share' / d) for d in ('JetBrains', 'Google'))).split(':') if p]
MAX_SIZE = 24          # px; larger pictures are illustrations
D_SIZE, A_SIZE = 45, 60  # most lines per batch
LAST_A = 9              # A01 to A09 are finished and no longer in the list; --append goes on after them

# Not listed, because a theme can't or mustn't replace them: (title, pattern on the path)
LEFT_OUT = [
    ('Pictures of web pages, which no theme can replace',
     r'^/(cloud_fix_webview|generate_ui_v2|DULPromo|trial|com/intellij/platform/whatsNew|ai-onboarding)/|/bundledSkills/'),
    ('Shadows, mouse pointers and Touch Bar', r'^/(ide/(shadow|roundShadow)|expui/windows/mouse|mac)/'),
    ('Parts of the chat bubbles in the AI Assistant plugin', r'^/icons/((selectedM|m)essageTail|separator|chat/emptyPlaceHolder)\.svg$'),
    ('Checkerboard texture behind transparent pictures', r'^/studio/icons/profiler/overlays/transparent-tile\.svg$'),
    ('Empty placeholder, a 4 px dot', r'^/nodes/nodePlaceholder\.svg$'),
    ('Colours of dotMemory\'s charts, for their legends', r'^/resharper/RiderDotMemorySvg/Chart(AllocatedInLoh|FullAllocations|GCTime|HeapGen[0-2]|LOHandPoh|SampledAllocations|TotalUsed|UnmanagedMemory)(Rider(Light|Dark)|Dark)?\.svg$'),
    ('Colours of dotTrace\'s charts, for their legends', r'^/resharper/DotTraceCore/Legend(BlockingGc|CpuUtilization|Current|Ready|UiFreeze|Waiting)\.svg$'),
    ('Blank icons of ReSharper, empty on purpose', r'^/resharper/(PsiServices/Empty|Common/(ErrorOff|TransparentNothing)|StructuralSearch/SeverityNone|DotProfiler/InactiveProcess|ExtensionManager/ExtensionBlank)\.svg$'),
    ('Colour swatches that ReSharper tints itself', r'^/resharper/ColorIconIdOwner/ColorIconSwatch(Opaque|Transparent)\.svg$'),
    ('Empty frame that ReSharper draws around its bulb', r'^/resharper/Bulb/BulbFrame\.svg$'),
    ('Dot pattern that ReSharper repeats in the title of its tool windows', r'^/resharper/ToolWindowPattern/Pattern(Unfocused)?\.svg$'),
    ('Legend samples of ReSharper\'s live charts', r'^/resharper/RealtimeChart/ConfiguratorLegend(Cpu|Memory|SS)\.svg$'),
    ('A path that several plugins use for different logos (Gemini, the Python plugin\'s rabbit)', r'^/icons/logo\.svg$'),
    ('Narrow separators, 2 to 5 px wide', r'^/(general/(divider|dropPlace)|ide/NavBarSeparator)\.svg$'),
]
# Logos: listed since 2026-12-29, before that left out like the ones above. (title, pattern on the path)
LOGOS = [
    ('Logos in the AI Assistant plugin: ACP, Air, Claude, Codex, Copilot, Gemini, Junie and OpenAI',
     r'^/icons/(expui/(acpAgents|claude|codex|copilot|gemini|junie|openai)|(claude|junie)Cloud|toolwindowLogo|Pixel-icon|migration/air)\.svg$'),
    ('Logos of Anaconda, Evo, Hatch, Hugging Face, pip, TensorFlow and uv in the Python plugin',
     r'^/(icons/(com\.python\.community\.impl\.huggingFace/(logo|toolWindowHuggingFace(@20x20)?)|dataframes/tensorFlow'
     r'|com/intellij/python/(community/impl/conda/expui/anaconda|hatch/expui/logo|sdk/ui/expui/(evo|logo|tools/(anaconda|pip)))'
     r'|com/jetbrains/pythonCore/python/(expui/)?(anaconda|tensorFlow))|images/intellij/python/community/impl/uv/common/expui/uv)\.svg$'),
    ('Logos of GitLab, Gradle, Gemini and Nx in plugins',
     r'^/(icons/(gitlabLogo|nx-console)|org/jetbrains/plugins/gitlab/gitLabLogo|studio/icons/(shell/filetree/gradle-file|studio-bot/gemini-logo))\.svg$'),
    ('Logos of Gemini and Gemma in Android Studio',
     r'^/(icons/(gemini/gemini-logo|agents-core/logo|gemini-logo|gemini_spark|gemma|bot-avatar-small|bot-toolwindow)|studio/icons/studio-bot/gemini-logo-monochrome)(@20x20)?\.svg$'),
    ('Logos of Firebase, Google, Google Assistant, Google Cloud, Google Play and its console, Gradle, Maven and TensorFlow in Android Studio',
     r'^/(firebase/firebase-icon|icons/(google-assistant|tool-calls/gradle|agents-core/tool-calls/gradle)|studio/icons/(common/google-cloud|avd/device-play-store|shell/filetree/(maven|tflite-file))|studio/illustrations/common/(firebase-icon|google-logo|play-console-icon|play-store))(@20x20)?\.svg$'),
    ('Logo of PyCharm in the Python plugin', r'^/icons/com/(jetbrains/pythonCore/python/pycharm|intellij/python/pyproject/expui/logo)\.svg$'),
    ('Logos of IDEs and editors',
     r'^/(artwork|ideIcons|visualStudio|vscode|windsurf|cursor)/|/icons/products/|^/(idea|gateway|rider/rider)[-_]\w+\.svg$'),
    ('Logos of databases, browsers, CI services, issue trackers and AI providers',
     r'^/(providers|xml/browsers|icons/ci)/|resharper/Browsers/|^/icons/(claude|codex\w*|copilot|cursor|gemini|mistral|openai|asana|assembla|bugzilla|fogbugz|forgejo|gitlab|jira|mantis|pivotal|redmine|sprintly|trac|trello|youtrack|lighthouse)\.svg$'),
    ('Logos of Godot and Xcode', r'^/((rider|resharper)/)?(expui/)?([Ii]cons/|toolbar/|toolwindows/|actions/)?(Godot(Disconnected)?|(OpenIn)?Xcode)(@20x20)?\.svg$'),
    ('Corner marks with logos: GitHub, JetBrains, JavaScript, Kotlin, Spring', r'^/(modifiers/(github|jetbrains|js|kotlin|spring)|icons/kotlinLayer)\.svg$'),
    ('Logo of CVS', r'^/nodes/cvs_(global|roots)\.svg$'),
    ('Folder with the GitHub logo', r'^/expui/nodes/folderGithub\.svg$'),
    ('Logo of JetBrains Toolbox', r'^/nodes/toolbox\.svg$'),
    ('Logo of Colima', r'^/icons/expui/colima\.svg$'),
    ('Logos of Podman and werf', r'^/icons/(expui/podman|(newui/)?werf)\.svg$'),
    ('Logos of Meson, PlatformIO, Cygwin, MinGW, Lauterbach, Visual C++, QNX, Qt, STM32CubeMX, vcpkg and west',
     r'^/icons/(cygwin|lauterbach|(logo|mod)PlatformIO|toolWindowPlatformIO|minGW|MSVC|qnx|vcpkg|west(ToolWindow)?|(expui/)?(meson(RC)?|toolWindowMeson|qtCMake|STM32CubeMX))(@20x20)?\.svg$'),
    ('Logos of Angular, Bun, Grunt, gulp, Mocha and V8',
     r'^/(com/jetbrains/nodejs/icons/(mocha|v8(_ToolWin)?)|icons/(angular2|bun|buildTools/(grunt/grunt(_toolwindow)?|gulp(16|_toolwindow))))\.svg$'),
    ('Logos of Bootstrap, Cucumber, Cypress, Figma, Flow, Foundation, htmx, Karma and React',
     r'^/(icons/(cucumberJS|cypress(@20x20)?|figma(-colorful)?(@20x20)?|flowjs/Flow16|htmx|karma2|logos/(Foundation|jsx_16|twitter-bootstrap-logo))|org/jetbrains/kotlin/idea/icons/wizard/react)\.svg$'),
    ('Logos of Express, Next.js, Node.js, Nuxt, Playwright, pnpm, Protractor, Vite, Vitest and Yarn',
     r'^/icons/(nextJsGen|nuxt|playwright|vite|protractor/protractor|testing/vitest/vitest|(expui/)?nodejs/(express|nodejs|pnpm|yarn))\.svg$'),
    ('Logos of asdf, Evo, Homebrew, NumPy, pandas, Poetry, Polars, pyenv and PyTorch',
     r'^/icons/(com/intellij/python/(community/system/providers/expui/(asdf|homebrew|pyenv)|pyproject/expui/model/preview/poetry)|intellij/python/community/impl/poetry/common/expui/poetry|com/jetbrains/pythonCore/python/(origami|numPy|pandas|polars)|dataframes/(numPy|pandas|polars|pyTorch)|evo)\.svg$'),
    ('Logos of Anaconda, Black, Hatch, Pipenv, Pyright, Ruff and uv',
     r'^/(icons/logo|icons/com/intellij/python/pyproject/expui/model/preview/uv|images/intellij/python/(hatch/common/expui/logo|black/common/expui/black|community/impl/(conda/common/expui/anaconda|pipenv/common/expui/pipenv)|pyright/common/expui/(based)?pyright|ruff/common/expui/ruff|uv/common/expui/uv))\.svg$'),
    ('Logos of Actix, Axum, dep and Google App Engine',
     r'^/icons/(actixRS|axum|dep|(expui/)?appEngine)\.svg$'),
    ("Logos of Cucumber and Node.js in Gherkin and Kotlin's project wizard",
     r'^/org/jetbrains/(plugins/cucumber/icons/(newui/)?cucumber|kotlin/idea/icons/(expui/)?wizard/nodejs)\.svg$'),
    ('Logos of Hibernate and Ktor in the Java plugins', r'^/icons/(hibernate|javaee/(newui/)?hibernate|inlayKtor)\.svg$'),
    ('Logos of Jakarta EE, Ktor, Lombok and Maven',
     r'^/(icons/(javaee/(newui/)?jakartaEE|ktor(Gutter)?|(expui/)?lombok|expui/maven|repositoryLibraryLogo)|images/(mavenProject|mavenRepoLocal|expui/build/mavenProject))\.svg$'),
    ('Logos of JBoss, Maven, Micronaut, MicroProfile, Project Reactor, Quarkus and Spring',
     r'^/(icons/(micronautLogo|microprofile|newui/micronaut(Logo|Inlay)|projectReactor|quarkus(Inlay)?|(expui/)?spring|(newui/)?spring-promo)|resources/jboss|images/(mavenIgnored|toolWindowMaven|executeMavenGoal|expui/(build/mavenGoal|toolwindow/maven(@20x20)?|fileTypes/mavenIgnored)))\.svg$'),
    ('Logo of Spring for Spring Boot and inlay hints', r'^/icons/(inlaySpring|SpringBoot|SpringInitializr|expui/springBoot|gutter/spring(Boot)?)\.svg$'),
    ('Logos of Godot, Pico and Unity for Unity development', r'^/resharper/Icons/TemplateGodot\.svg$|^(/expui)?/unityIcons/(common/unityToolWindow|devices/pico|Explorer/UnityAssets)(@20x20)?\.svg$'),
    ('Logos of Silverlight, Unity and Unreal Engine in the profilers', r'^/resharper/DotProfilerAppKind/((Remote)?(Silverlight(App|Min)|UnityAppMin)|UnrealEngine(2|Min)?)\.svg$'),
    ('Logo of dotTrace', r'^/resharper/DotTraceCore/DotTrace16\.svg$'),
    ('Logo of Mono', r'^/resharper/(expui/)?DotProfilerAppKind/(Remote)?MonoApp(Min)?\.svg$'),
    ('Logos of dotCover and dotMemory', r'^/resharper/(DotCover/OptionsGeneral|Options/DotCoverIntegration|DotCoverProduct/DotCover|DotMemoryPublic/DotMemory)\.svg$'),
    ('Logo of Flyway', r'^/icons/flyway\.svg$'),
    ('Logos of Tomcat and Vagrant', r'^/(runConfigurations/tomcat|icons/vagrant)\.svg$'),
    ('Logo of Azure DevOps', r'^/icons/AzureDevOps(ToolWindow|Warning)?(@20x20)?\.svg$'),
    ('Logo of Perforce', r'^/icons/perforceP4\.svg$'),
    ('Logos of GitHub and GitLab with a warning, or for a tool window', r'^/org/jetbrains/plugins/(github/githubWarning|gitlab/(expui/)?gitLab(ToolWindow(@20x20)?|Warning))\.svg$'),
    ('Logos of Bazel, GraphQL, Jupyter, Swift and Terraform as file types', r'^/(expui/fileTypes/(bazel|graphql|swiftLang|terraform)|(expui/)?fileTypes/jupyter|icons/org\.jetbrains\.plugins\.notebooks\.jupyter/(expui/)?jupyter)\.svg$'),
    ('Logos of CUDA, Closure, ESLint, Gradle, Jest, Prettier, Stylelint and Vue', r'^/(icons/(expui/)?(cuda|gradle(File)?(@20x20)?|toolWindowGradle|vue|jest/jest)|(icons/)?(expui/)?fileTypes/(cu|closure|eslint|gradle|jestSnapshot|prettier|stylelint|vue)|icons/expui/jest/jest)\.svg$'),
    ('Logo of Code With Me', r'^/(codeWithMe/cwmLogoToolbar|CodeWithMeProduct_20)\.svg$'),
    ('Logo of DataGrip', r'^/icons/datagrip\.svg$'),
    ('Logos of tSQLt and utPLSQL', r'^/icons/(tSQLt|utPLSQL)\.svg$'),
    ('Logos of AsyncAPI, Claude Code, Codex and Junie', r'^/icons/(agents/(claude-code|codex|junie)|agentSetup/clients/(claude|codex|junie)|asyncAPI)\.svg$'),
    ('Logo of OpenRewrite', r'^/icons/openRewrite\.svg$'),
    ('Logos of Qodana, Redoc and Swagger', r'^/(icons/(qodana|redoc|swagger)|resharper/Qodana/Qodana)\.svg$'),
    ('Logos of Tailwind CSS, JetBrains Toolbox (large) and JetBrains Client', r'^/(icons/(tailwind_16|toolbox_logo_large|toolboxWelcome|jetBrainsClient)|JetBrainsClient_16(_EAP)?)\.svg$'),
    ('Logos of Air, Claude (grey), Cursor, GitHub Copilot, VS Code and Windsurf', r'^/icons/(agentSetup/clients/(air|cursor|githubCopilot|vscode|windsurf)|air(@20x20)?|claudeGray)\.svg$'),
    ('Logos of JetBrains, Junie, Megachat and OpenCode', r'^/icons/((expui/)?jetBrains|jetBrainsGray|junie|junieGray|JunieIcon|megachat(@20x20)?|opencode(Gray)?)\.svg$|^/resharper/(expui/)?Common/Junie\.svg$'),
    ('Logo of dotUltimate', r'^/rider/(expui/)?general/dotUltimate(@20x20)?\.svg$'),
    ('Logos of Angular, Apple and Blazor in Rider', r'^/rider/(expui/)?(runConfigurations/xamarinApple|templates/Template(Angular|AppleApp|Blazor))\.svg$'),
    ('Logos of gRPC, React, Redux, ReSharper and Unreal Engine in Rider', r'^/(rider/(expui/)?(templates/Template(GRPC|ReactJS|Redux)|toolwindows/toolWindowUnreal|unreal/(newClass|connectionStatus)|wizard/resharper)|transferSettings/resharper|resharper/(Cpp/Unreal|HomeMode/UnrealEngineWhite40))\.svg$'),
    ('Logos of OpenRouter and Pi', r'^/icons/(openRouter|pi)\.svg$'),
    ('Logos of Spring, Hibernate, TestNG and Thymeleaf as tool windows and files', r'^/(icons/(expui/)?springToolWindow(@20x20)?|resources/(icons/(hibConsoleToolWindow|Thymeleaf)|testNG))\.svg$'),
    ('Logo of Google', r'^/icons/expui/google\.svg$'),
    ('Logos of JetBrains and ReSharper in Rider', r'^/resharper/(AIChat/(JBLogo16|ReSharper16x16)|Common/ReSharperLogo|FeaturesInternal/(QuickStart|TypeBrowser)ToolWindow|Services/ReSharperServices16x16|Options/EnvironmentGeneral|ReSharperAiui/AILogo16)\.svg$'),
    ('Logos of Jasmine, Mocha, Node.js, PhantomJS and QUnit in ReSharper', r'^/resharper/(UnitTesting)?JavaScript/(Jasmine|Mocha|NodeJS|PhantomJS|Qunit)\.svg$'),
    ('Logos of Noesis, .NET Aspire, Odin and Unity', r'^/(expui/)?(icons/(Logo/(expui/)?Noesis|(expui/)?(service|runConfig)Aspire)|rider/(expui/)?templates/TemplateAspire|resharper/(expui/)?(Logo/Unity|PsiSymbols/UnityHint|UnityGutter/(UnityLogo|Odin)|UnityFileType/FileUnity|Toolbar/UnityToolbar(Connected|Disconnected)?|InsightUnity/Insight(Odin|Unity)))(@20x20)?\.svg$'),
    ('Logo of OpenAPI', r'^/(icons/oas/openapi|icons/expui/openApi|webreferences/openapi|expui/webReferences/openApi)\.svg$'),
]
# Batches of drawings in order of priority: (title, pattern on path or "jar:" + plugin folder)
TOPICS = [
    ('Window buttons, check boxes and other controls', r'^/(themes/|linux/theme/|windows/|expui/windows/|com/intellij/ide/ui/laf/|icons/expUI/(light|dark)/)|^/icons/ide/(menuArrowSelected|nextStepInverted)\.svg$'),
    ('Logos of IDEs and JetBrains products', r'^/(artwork|ideIcons|visualStudio|vscode|windsurf|cursor)/|/icons/products/|^/(idea|gateway|rider/rider)[-_]\w+\.svg$|/(dotUltimate|dotMemory|dotCover|dotTrace16|datagrip|pycharm|JetBrainsClient)|[Jj]unie|jetBrains(Gray)?\.svg$'),
    ('Icons of GitHub Actions', r'^/icons/action/'),
    ('Godot engine node types', r'/godot_editor/'),
    ('Internal tools of the IDE developers', r'^/com/intellij/internal/'),
    ('Logos of tools, languages and services', '|'.join(f'(?:{p})' for _, p in LOGOS)),
    ('ReSharper: moving rings of the analysis icon', r'/SolutionAnalysis/Animation\w+\.svg$'),
    ('Promotion, surveys, first steps and single icons', r'^/(expui/(survey|meetNewUi)|icons/onboarding)/|/promo/|Promo\.svg$'
     r'|/question_?[bB]adge\.svg$|^/icons/(expui/)?(mew|devkit)\.svg$|^/(expui/fileTypes/(eclipse|jenkins)|vcs/vendors/github)\.svg$|^/intui/icons/bot-toolwindow|/gemma\.svg$|@\d+x\d+\.svg$'),
    ('Plugin JetBrains AI Assistant', r'jar:user:ml-llm'),
    ('Plugins Python, Plugin DevKit, Rider Android Support, and icons missed before',
     r'jar:user:|/environment-night\.svg$|/[Tt]scnFile\.svg$|/toolWindowCSharpPromo@20x20\.svg$'),
    ('Android Studio: main window, common icons and wizards', r'^/studio/icons/(shell|common|misc|wizards|templates|wear|cursors|gutter-icons|ide|menu|actions)/'),
    ('Android Studio: layout, navigation and Compose editors', r'^/studio/icons/(layout-editor|nav-editor|compose|translations-editor|motion-editor)/'),
    ('Android Studio: devices and emulator', r'^/studio/icons/(avd|emulator|device-\w+|devices?)/|jar:directaccess'),
    ('Android Studio: profiler, inspectors, logs and tests', r'^/studio/icons/(profiler|layout-inspector|database-inspector|app-quality-insights|app-inspection|logcat|test\w*|network-inspector|background-task-inspector)/|android-profilers'),
    ('Android Studio: Gemini', r'^/studio/icons/(studio-bot|assistant)/|jar:gemini'),
    ('Android Studio: other icons', r'^/studio/|jar:android'),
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

# These come after all others, whatever their place above: large sets for few users
LATE = ('Icons of GitHub Actions', 'Internal tools of the IDE developers', 'Godot engine node types')


def die(msg):
    sys.exit(msg)


def theme():
    return json.loads(THEME.read_text(encoding='utf-8'))['icons']


def image(name):
    return RES / f'images/{name}.svg'


def replaced(name):
    """Is this image here, brought from the sister or drawn here as a control?"""
    return image(name).is_file() and (name.startswith('theme/') or '<!-- Source: KDE-plasma-luna ' in image(name).read_text(encoding='utf-8'))


def sister_svg(name):
    """The sister's 16 px version if it has one, else its master."""
    f = SISTER / f'{name}.16.svg'
    return f if f.is_file() else SISTER / f'{name}.svg'


def jars():
    if not APPS.is_dir():
        die(f'no IDEs in {APPS}; set JETBRAINS_APPS')
    # newest build first, so that its version of an icon is the reference
    apps = []
    studio = [f for d in (STUDIO, STUDIO / 'android-studio') if (f := d / 'product-info.json').is_file()]
    for info in [*APPS.glob('*/product-info.json'), *studio]:
        d = json.loads(info.read_text(encoding='utf-8'))
        version = d['version']
        if version.startswith('AI-'):              # Android Studio gives its build number there
            version = re.sub(r'^\D+', '', d.get('dataDirectoryName', version))
        apps.append(([int(x) for x in re.findall(r'\d+', d['buildNumber'])], d['name'], version, info.parent))
    for build, name, version, path in sorted(apps, reverse=True):
        for jar in sorted(path.rglob('*.jar')):
            try:
                yield f'{name} {version}', jar.relative_to(path).as_posix(), zipfile.ZipFile(jar)
            except zipfile.BadZipFile:
                pass
    # plugins the user installed; "user:" in the path tells them from bundled ones
    data = [d for p in PLUGINS if p.is_dir() for d in p.iterdir() if re.search(r'\d{4}\.\d', d.name) and d.is_dir()]
    for d in sorted(data, key=lambda d: ([int(x) for x in re.findall(r'\d+', d.name)], d.name), reverse=True):
        for jar in sorted(d.rglob('*.jar')):
            path = jar.relative_to(d).as_posix().removeprefix('frontend/')
            if 'luna-theme' in path:               # this theme itself
                continue
            try:
                yield 'plugins installed in them', f'plugins/user:{path}', zipfile.ZipFile(jar)
            except zipfile.BadZipFile:
                pass


def norm(path):
    """Comparable name: no folder, extension, size suffix, case or separators."""
    n = re.sub(r'(@\d+x\d+)?\.svg$', '', path.rsplit('/', 1)[-1])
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
            if not n.endswith('.svg') or n.endswith(('_dark.svg', '_stroke.svg')) or '@' in re.sub(r'@\d+x\d+\.svg$', '', n):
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
        if not a.append:
            die(f'{LIST.name} exists. Building again renumbers the batches; use --append, or --force to start over')
    old = LIST.read_text(encoding='utf-8') if a.append else ''
    listed = set(re.findall(r'`(/[^`]+\.svg)`', old[old.find('\n## D01:'):])) if old else set()
    icons, pairs, ides, blank = scan()
    mapped = {k: v for k, v in theme().items() if not v.startswith('/images/theme/')}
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
        join(p, re.sub(r'@\d+x\d+(?=\.svg$)', '', p))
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
    big = 0
    checked = json.loads(DRAW.read_text(encoding='utf-8'))
    overlay = lambda new: any(checked.get(p) == 'overlay' for p in new)

    def to_draw(new):
        names = {norm(p) for p in new}
        plug = new + ['jar:' + icons[p]['jar'].split('/')[1] if icons[p]['jar'].startswith('plugins/') else icons[p]['jar'] for p in new]
        topic = next(i for i, (_, r) in enumerate(TOPICS) if any(re.search(r, p) for p in plug))
        draw[topic].append((new, sorted(set().union(*(sister[n] for n in names if n in sister)))))

    for g in groups.values():
        new = [p for p in g if p in icons and p not in mapped and p not in listed]
        if a.append:                                     # left out on purpose, also if looked at before; a twin is judged by its own path
            why = {p: next((t for t, r in LEFT_OUT if re.search(r, p)), None) for p in new}
            for p in new:
                if why[p]:
                    left[why[p]] += 1
            new = [p for p in new if not why[p]]
        no = [p for p in new if p in checked]
        parts = collections.defaultdict(list)            # twins by table can still show different pictures
        for p in no:
            parts[norm(p), checked[p] == 'overlay'].append(p)
        for part in parts.values():
            to_draw(part)
        new = [p for p in new if p not in checked]
        if not new:
            continue
        targets = collections.Counter(mapped[p][8:-4] for p in g if p in mapped)
        if targets:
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
        to_draw(new)

    # icons of one topic with the same name share a line
    for t, rows in draw.items():
        one = {}
        for new, sis in rows:
            k = norm(new[0]), overlay(new)          # an overlay is never the same picture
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

    used = {v[8:-4] for v in mapped.values()}
    spare = sorted(n for f in (RES / 'images').rglob('*.svg')
                   if not (n := f.relative_to(RES / 'images').as_posix()[:-4]).startswith('theme/') and n not in used)
    first = lambda kind: max([int(x) for x in re.findall(rf'^## {kind}(\d+):', old, re.M)] or [0])
    no = first('D')
    for i, (title, _) in sorted(enumerate(TOPICS), key=lambda x: LATE.index(x[1][0]) if x[1][0] in LATE else -1):
        parts = chunks(draw[i], D_SIZE) if draw[i] else []
        for j, rows in enumerate(parts):
            no += 1
            t = title + (f' ({j + 1} of {len(parts)})' if len(parts) > 1 else '')
            lines, names = [], 0
            for new, sis, more in rows:
                s = icons[new[0]]['size']
                px = '' if s == [16, 16] or not s[0] else f' ({s[0]:g}×{s[1]:g})'
                l = f'- [ ] `{new[0]}`{px}'
                if overlay(new):
                    l += ' **[overlay]**'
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
    an = cn = 0
    no = max(first('A'), LAST_A) if a.append else 0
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
    if a.append:
        append(old, table, body, left, ides, mapped, used, spare)
        return
    LIST.write_text(f'''# Icon work list

> Written with AI assistance (Claude Code, Claude Opus 5.6 / claude-opus-5-6); see AI-DISCLOSURE.md.

Work list for the clean slate. The icons inside the installed IDEs, their pictures
and their names, are the only basis; every icon is made in or brought from KDE-plasma-luna. Made by
`python3 instructions/icon-batches.py build` on {datetime.date.today()}, which compares
those icons with `luna.theme.json`. It does not update itself.

IDEs compared: {', '.join(ides)}.

| Batches | Icons | Designs to make in the sister | IDE paths |
|---|---|---|---|
| **D**: new picture for missing IDE icons | {dl} | {dl} | {dn} |
| **A**: only mappings, to be checked | 0 | 0 | {an + cn} |

Already done: {len(used)} icons for {len(mapped)} IDE paths. The number of D designs is an upper limit: many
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

No IDE path uses these {len(spare)} images now. Look here first when a D line needs a picture:

{chr(10).join(f'- {n}' for n in spare)}

## Left out

| What | IDE paths |
|---|---|
{chr(10).join(f'| {t} | {n} |' for t, n in left.items())}

Dark versions (`_dark.svg`) are not counted. {len(set(mapped) - set(icons))} paths in the theme are in none of these
IDEs, for example those of older versions; they do no harm.

## Batches

| Batch | Contents | Icons | IDE paths |
|---|---|---|---|
{chr(10).join(table)}

{chr(10).join(body)}''', encoding='utf-8')
    print(f'{LIST.relative_to(ROOT)}: {len(table)} batches; {dl} new icons; {dn} + {an + cn} paths; '
          f'{len(spare)} spare images; left out {sum(left.values())}')


def append(old, table, body, left, ides, mapped, used, spare):
    """Add new batches to the list; the batches in it stay as they are."""
    def sub(pattern, new, s):
        s, n = re.subn(pattern, lambda _: new, s, count=1, flags=re.M | re.S)
        return s if n else die(f'{LIST.name}: not found: {pattern}')

    head, rest = old.split('\n## Batches\n', 1)
    rows, sections = rest.split('\n\n## D01:', 1)
    head = sub(r'^IDEs compared: .*?$', f'IDEs compared: {", ".join(ides)}.', head)
    head = sub(r'^Already done: \d+ icons for \d+ IDE paths', f'Already done: {len(used)} icons for {len(mapped)} IDE paths', head)
    head = sub(r'^No IDE path uses these .*?(?=\n## Left out)', f'No IDE path uses these {len(spare)} images now. Look here first when a D line needs a picture:\n\n'
               + ''.join(f'- {n}\n' for n in spare), head)
    head = sub(r'^\| What \| IDE paths \|\n.*?(?=\n\n)', '| What | IDE paths |\n|---|---|\n' + '\n'.join(f'| {t} | {n} |' for t, n in left.items() if n), head)
    LIST.write_text(f'{head}\n## Batches\n{rows}\n' + '\n'.join(table) + f'\n\n## D01:{sections.rstrip()}\n\n' + '\n'.join(body), encoding='utf-8')
    print(f'{LIST.name}: {len(table)} batches added; {len(spare)} spare images; left out {sum(left.values())}')
    print('\n'.join(table))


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
            sis = re.search(r'; sister: ([^\s,]+)', l)
            out.append(dict(line=l, sister=sis and sis[1], done=m[1] == 'x', target=target and target[1], tag=tag and tag[1],
                            names=re.findall(r'`(/[^`]+\.svg)`', l)))
    return out


def show(a):
    for r in parse(a.batch):
        if not r['done']:
            print(r['line'])


def refs(a):
    want = {r['names'][0]: r for r in parse(a.batch) if not r['done']}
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
            q.add_argument('--append', action='store_true')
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
