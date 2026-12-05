<table width="100%">
  <tr>
    <td width="300" align="left" valign="top">
      <a href="https://mrmybal.github.io/CyCodeReader/">Website</a><br>
      <a href="https://mrmybal.github.io/CyCodeReader/Documentation.html#/en/overview">Documentation</a><br>
      <a href="https://github.com/MrMybal/CyCodeReader">GitHub</a><br><br>
      <sub>README</sub><br>
      <a href="README.md">English</a> · <a href="README.fr.md">Français</a>
    </td>
    <td width="400" align="center" valign="middle">
      <a href="https://mrmybal.github.io/CyCodeReader/"><img src="icons/CyCodeReader.png" alt="CyCodeReader" width="128"></a><br>
      <strong>CyCodeReader</strong>
    </td>
    <td width="300" align="right" valign="top">
      <p><sub>Application license</sub><br><a href="LICENSE"><strong>MIT</strong></a></p>
      <p><sub>Version</sub><br><a href="Docs/Releases/v0.1.12.md"><strong>0.1.12</strong></a><br><strong>BETA</strong></p>
      <p><a href="https://github.com/MrMybal/CyCodeReader/releases/download/v0.1.12/CyCodeReader-0.1.12-win-x64-setup.exe"><strong>Install CyCodeReader</strong></a><br><sub>Windows x64 · installer</sub><br><a href="https://github.com/MrMybal/CyCodeReader/releases/download/v0.1.12/CyCodeReader-0.1.12-win-x64-portable.zip">Portable ZIP</a></p>
    </td>
  </tr>
</table>

<h1 align="center">CyCodeReader</h1>

A native code and text editor for developers who want to open files directly,
edit with syntax highlighting, search live documents and compare revisions.
Built with CyUI, it runs independently of the CyCode IDE.

> **BETA · 0.1.12**
>
> CyMCPSDK **0.8.0** adds embedded **Code Mode**, categorized discovery, native
> paged result grep and a documentation index, enabled on demand by default.
> Windows and Linux distributions use **CyInstaller** for installed and portable
> updates. The complete bilingual manual uses **CyDoc 0.2.0**. Zig/ZON, native
> document guards and Free MCP profiles remain. Read the
> [release notes and limits](Docs/Releases/v0.1.12.md).
> Setup proposes **CyCodeReader** and accepts a custom folder. An occupied legacy
> destination must be freed through its verified uninstaller, preserving data;
> see [migration and data](Docs/Distribution.md#first-migration-and-recovery).

[![CyCodeReader with C++ syntax highlighting, tabs, toolbar and minimap](Docs/images/editor.png)](Docs/images/editor.png)

*Actual v0.1.1 application views rendered from ImGui draw data on sample documents.
The screenshots illustrate the interface; they do not establish desktop or
installer acceptance for the current release, and predate its code font and palette.*

## About CyCodeReader

Open files from the command line, the multi-file dialog or drag and drop. Work
with dockable tabs, move a document into a real native window on another display,
or launch another instance for a separate set of files. Python and a CyCode
checkout are not needed to edit text.

Search and replace in the active document or search every open buffer, including
untitled and unsaved text. Compare live tabs, a disk file or a saved baseline
without modifying either source. The bundled Git plugin adds file/selection
history and comparisons with HEAD, the index and other revisions; Git must be
installed in PATH. Reader does not provide the IDE's commit/build/debug workflow.

| Find and replace | Search open documents |
| :---: | :---: |
| [![Separate find/replace window with minimap match markers](Docs/images/find-replace.png)](Docs/images/find-replace.png) | [![Search results across live documents with a source preview](Docs/images/search-documents.png)](Docs/images/search-documents.png) |
| **Read-only comparison** | **Git file history** |
| [![Side-by-side syntax-colored comparison](Docs/images/compare.png)](Docs/images/compare.png) | [![Sample file revisions and the selected commit diff](Docs/images/git-history.png)](Docs/images/git-history.png) |

## Zig / ZON

Version 0.1.10 adds the common CyUI Zig/ZON profiles for `.zig`, `build.zig`,
`.zon` and `build.zig.zon`. Automatic detection honors plugin associations;
manual syntax choices are remembered by stable IDs for saved files and follow
edits and Save As. Editor/search previews and file/history comparisons share the
selected mode. Paged views reuse contextual UTF-8 spans up to 32 MiB.
See [syntax modes](Docs/SyntaxModes.md) and [sample files](examples/zig/README.md).
No ZLS, Zig compiler, debugger or semantic service is included.

## Native services in 0.1.10

Version 0.1.12 retains the 0.1.10 pins: Core `b902736b0edb9a76365a47778af8a223d50e5b83`, CyUI
`e8ccec0a96ed820fc46e86059e010efafcef687e` and CyMCPSDK 0.8.0
`721df761a146d599e3404718ea8414bb5b96b66d` (includes `34d4bca`).
The SDK is built from its local matching sources, with the exact official GitHub
revision as fallback. Local MCP defaults to **Free**: connect using the copied
address, without a token or an extra operation approval. Configurations without
an explicit profile use Free; existing profile choices are preserved.
Local controlled, Token only and Protected remain available in the MCP panel.
Profile changes apply after restarting Reader. The assistant's document-edit
permission remains separate and starts disabled.

Reader keeps one native document owner with source API 1. Argument schemas,
revision/read-only/disk guards and explicit saves remain active in every profile.
Local document-word suggestions, block indentation and selected-word occurrences
remain available. See [setup and operation coverage](Docs/MCP.md) and the
[release notes](Docs/Releases/v0.1.12.md).

The shared paged editor handles large UTF-8 files with asynchronous pages,
Undo/Redo, search and complete streamed saves. Its GUI profile and limits are
separate from ordinary-document automation; see [the large-file guide](Docs/PagedText.md).

## Features

- **Editing:** Undo/Redo, multiple cursors, folding, bracket matching, indentation,
  snippets, minimap, wrapping and whitespace controls; six themes and EN/FR UI.
- **Code readability:** bundled JetBrains Mono under SIL OFL 1.1; Ctrl + mouse
  wheel scales the hovered code view from 50 to 300%, including previews and diffs.
  Orange strings, green comments and vertical guides limited to code blocks.
- **Syntax:** 104 shared CyUI modes, including C/C++/Unreal, C#, Rust, Java,
  JavaScript/TypeScript, Zig/ZON, HTML/CSS, Python, Lua, JSON, Markdown, HLSL, GLSL and Verse.
  Log syntax distinguishes Error and Warning lines. Syntax works without language
  toolchains; semantic completion, compilation and UEFN integration are not included.
- **Find and compare:** literal find/replace, open-document results with previews,
  split/unified diffs, change navigation and local Git history.
- **File formats:** UTF-8/BOM, UTF-16 LE/BE BOM, explicit Windows-1252 and LF/CRLF/CR
  conversion. Saving is explicit; guarded atomic writes check external changes
  and refuse lossy encoding conversions. Ordinary documents are limited to 4 MiB; larger UTF-8 uses the paged profile.
- **Extensions:** manifests and native ABI 1 plugins contribute commands, typed
  options and syntax, including native syntax engines and comparison providers.
  Restart is required; native plugins run as trusted code in the process.
- **Automation and help:** native CyMCPSDK chat/CLI/MCP accesses the same live
  ordinary documents and revision guards; paged bridge support is pending. F1 opens the local illustrated CyDoc manual.
  The native console companion ships in `app/`; configure a provider for chat.

Search is literal with ASCII case folding. Recursive folder search, regex
replacement, macros, arbitrary external run commands, crash recovery, complete
session/Undo restoration and a plugin marketplace remain unavailable. Reader
plugins use their own ABI; Notepad++ and CyCode plugin binaries are not compatible.
See [capabilities and limits](https://mrmybal.github.io/CyCodeReader/Documentation.html#/en/limits).

| Shortcut | Action |
| --- | --- |
| Ctrl+N / Ctrl+O | New document / open files |
| Ctrl+S / Ctrl+Shift+S / Ctrl+Alt+S | Save / Save As / save all |
| Ctrl+W / Ctrl+Tab | Close / next document |
| Ctrl+F / Ctrl+H / F3 / Shift+F3 | Find / replace / next / previous match |
| Ctrl+Shift+F | Search every open document, including unsaved buffers |
| Ctrl+G | Go to line |
| Ctrl + mouse wheel | Enlarge / shrink text in the hovered code view |
| Ctrl+P / Ctrl+Shift+P | Open-file / action palette |

Searchable menus and panels have independent filters for names, paths, extensions
and plugin options. Ctrl+F targets a focused panel's filter; the editor keeps
document Find. Escape clears a filter. See the [keyboard guide](https://mrmybal.github.io/CyCodeReader/Documentation.html#/en/shortcuts).

---

## Installation

Version **0.1.12** supplies Windows 10/11 x64 and Ubuntu 24.04 x64 / glibc 2.39
packages. The graphical editor requires an **OpenGL 3.3** driver. Windows includes
app-local MSVC runtime DLLs; Linux uses the distribution's native X11/OpenGL and libcurl libraries.

| System | Install | Portable |
| --- | --- | --- |
| Windows x64 | [Offline EXE](https://github.com/MrMybal/CyCodeReader/releases/download/v0.1.12/CyCodeReader-0.1.12-win-x64-setup.exe) | [Complete ZIP](https://github.com/MrMybal/CyCodeReader/releases/download/v0.1.12/CyCodeReader-0.1.12-win-x64-portable.zip) |
| Linux x64 | [Offline .run](https://github.com/MrMybal/CyCodeReader/releases/download/v0.1.12/CyCodeReader-0.1.12-linux-x64-setup.run) · [.deb](https://github.com/MrMybal/CyCodeReader/releases/download/v0.1.12/CyCodeReader-0.1.12-linux-x64.deb) | [Complete ZIP](https://github.com/MrMybal/CyCodeReader/releases/download/v0.1.12/CyCodeReader-0.1.12-linux-x64-portable.zip) |

Extract the **entire** portable ZIP into a writable folder. Keep `_cyinstall/`,
`portable.flag` and `data/` with the executable when moving it. Each copy uses its
own engine and updates in place. Portable preferences stay in `data/reader` and
assistant profiles/jobs in `data/automation`.

[Release notes and SHA-256 checksums](https://github.com/MrMybal/CyCodeReader/releases/tag/v0.1.12) accompany every distribution.
Updates use **CyInstaller 0.1.1** at source `410d520`, with explicit GitHub mode:
the configured public GitHub repository, HTTPS and SHA-256 checks. This mode does
not provide an Ed25519 signature or Windows Authenticode signature. No key or
GitHub token is shipped. Use **Updates → Open CyInstaller**; normal save/cancel
prompts remain active before replacement and relaunch.

Setup proposes `%LOCALAPPDATA%/Programs/CyCodeReader` on Windows or
`~/.local/opt/CyCodeReader` for Linux `.run`; **Browse** accepts another writable
location. No installer suffix is appended and Program Files is not imposed.
Back up data and use the verified legacy uninstaller first if the canonical
folder is occupied. Existing suffixed installations stay in place: use a
controlled uninstall/reinstall to relocate them, preserving data, scope and trust.
Never rename installed folders or edit receipts. Installed Windows profiles keep
`%LOCALAPPDATA%/CyCodeReader`. Existing Ed25519/root policies are not downgraded.
See [distribution and migration](Docs/Distribution.md). Application binaries stay
at **0.1.12**; this correction changes packaging and bundled documentation only.

Open files and choose a syntax if needed. Git is optional for file history;
configure a provider for the built-in chat. Native MCP is included. No Python
runtime is needed. macOS has no published binary in this release.

Open `Documentation/Documentation.html` with its complete `DocData/` directory for
offline help: no server, CDN or network is required. The [online manual](https://mrmybal.github.io/CyCodeReader/Documentation.html#/en/overview)
keeps the last published export. The locally generated manual now uses **CyDoc
0.2.0** (`9837f81`), with a guided beginner path, symptom-led troubleshooting,
search filters, My space bookmarks/notes and accessible, enlargeable diagrams.
Manual content is complete in English and French. See the source guides for
[first steps](.CyDocBuild/manual/en/quickstart.md) and
[troubleshooting](.CyDocBuild/manual/en/troubleshooting.md). The offline export is included in the packages. The hosted manual keeps its last
deployment while GitHub Actions remains paused.

## Source, build and required libraries

<details>
<summary>Build CyCodeReader from source</summary>

Requirements: Python 3.11+, Git, CMake 3.24+, a C++20 compiler and, for documentation,
Node.js 22+ with npm. Windows uses Visual Studio 2022 C++; other source targets need
Ninja, OpenGL and the SDL3 platform development libraries.

```sh
git clone https://github.com/MrMybal/CyCodeReader.git
cd CyCodeReader
python scripts/fetch_dependencies.py
python scripts/build.py
```

Reader also resolves the native CyCode source API pinned in core-source.lock.json. Documents, encodings, live search, text plugins, processes and local transport are shared Core components. The standalone profile needs JSON only and keeps project/language services out of its build.

The resolver fetches the exact CyUI commit from its official repository. An
optional `--cyui PATH` must select a clean matching checkout; no upstream checkout
is reset. GUI modules are **Core, Code, CodeEditor, Commands, Inspector, Diagnostics,
Diff and DocumentViews**, with a single ImGui/TextEditor backend. Audio, Gallery, CEF and demos
are disabled. CyDoc independently selects **image/gallery** for the manual.

CyMCPSDK **Core/Platform/Http/MCP** is linked natively; the GUI also uses **AI/ChatUI** and CyUI **DocumentViews**. The local matching SDK checkout is preferred, with the published source revision pinned in [cymcp-source.lock.json](cymcp-source.lock.json). See [CLI/chat/MCP setup](Docs/MCP.md).

Windows output is `runtime/build-vs/Release`; other source builds use `runtime/build`.
Ordinary builds keep native tests disabled and do not launch the application.
`--core-only` builds document/snippet services without SDL/ImGui/CyUI; it does not
produce the GUI. Editing itself needs no Python runtime.

See the [development guide](Docs/Development.md) for build overrides, shared-editor
integration, packaging and the source-pinned CyMCPSDK build.
[Documentation generation](.CyDocBuild/README.md) uses the existing CyDoc toolchain.

Build the [local showcase](website/README.md) with `python website/build.py`.
Preview using `python website/preview.py --port 4388`, then open
`http://127.0.0.1:4388/`. The complete `dist/website/` folder contains the
presentation and its genuine offline HTML manual.

</details>

---

## License

**CyCodeReader, its original `editor/` library, documentation and examples use the
[MIT License](LICENSE) (`MIT`).** Copyright © 2026 Cyberalien;
see [COPYRIGHT](COPYRIGHT). Third-party components retain their own terms.

### Third-party libraries

| Library · source | License · terms | Use / scope |
| --- | --- | --- |
| [CyCode Core](https://github.com/MrMybal/CyCode) | [MIT](licenses/CyCode-Core.txt) | Shared native documents, text session/transport, processes and paged storage. |
| [Monocypher](https://monocypher.org/) | [BSD-2-Clause OR CC0-1.0](licenses/Monocypher.txt) | Native immutable payload validation. |
| [CyInstaller 0.1.1](https://github.com/MrMybal/CyInstaller) | [MIT](licenses/CyInstaller-MIT.txt) | Separate distribution tools; [locked source](cyinstaller-source.lock.json). |
| [CyUI](https://github.com/MrMybal/CyUI) | [MIT](licenses/CyUI.txt) | Modular native interface, code editor, searchable commands, diagnostics and comparisons. |
| [Dear ImGui](https://github.com/ocornut/imgui) · [TextEditor](https://github.com/goossens/ImGuiColorTextEdit) | [MIT](licenses/DearImGui.txt) · [MIT](licenses/TextEditor.txt) | Native widgets and the single editor backend supplied through CyUI. |
| [SDL3](https://github.com/libsdl-org/SDL) | [zlib](licenses/SDL3.txt) | Native windows, input and rendering integration. |
| [nlohmann/json](https://github.com/nlohmann/json) | [MIT](licenses/nlohmann-json.txt) | Native JSON models, plugin manifests and bridge messages. |
| [Tree-sitter](https://github.com/tree-sitter/tree-sitter) | [MIT](licenses/tree-sitter.txt) | Incremental parsing in the shared editor. |
| [Tree-sitter grammars](https://github.com/tree-sitter) | [Rust](licenses/tree-sitter-rust.txt), [Java](licenses/tree-sitter-java.txt), [JavaScript](licenses/tree-sitter-javascript.txt), [TypeScript](licenses/tree-sitter-typescript.txt), [HTML](licenses/tree-sitter-html.txt), [CSS](licenses/tree-sitter-css.txt) · MIT | Language parsers; preserve each grammar’s notice. |
| [Lexilla / Scintilla](https://github.com/ScintillaOrg/lexilla) · [SciTE](https://www.scintilla.org/SciTE.html) | [Lexilla](licenses/Lexilla.txt), [Scintilla](licenses/Scintilla.txt), [SciTE](licenses/SciTE-Properties.txt) | Permissive notices for syntax lexers, public headers and keyword data; no Scintilla editor or Notepad++ plugin binary is linked. |
| [CyMCPSDK 0.8.0](https://github.com/MrMybal/CyMCPSDK) | [MIT](licenses/CyMCPSDK.txt) | Current-source native chat/CLI/MCP; source revision 721df76. |
| [MD4C](https://github.com/mity/md4c) · [cpp-httplib](https://github.com/yhirose/cpp-httplib) · [PicoSHA2](https://github.com/okdshin/PicoSHA2) | [MIT](licenses/MD4C.txt) · [MIT](licenses/cpp-httplib.txt) · [MIT](licenses/PicoSHA2.txt) | Chat Markdown, SDK loopback HTTP and hashing. |
| [CyDoc](https://github.com/MrMybal/CyDoc) | [MIT](https://github.com/MrMybal/CyDoc/blob/6ddf9a582defb2f11fbb3f992afef6f98dcadc93/LICENSE) | Bundled offline reader with image/gallery modules; no Three.js runtime. |
| [marked](https://github.com/markedjs/marked) | [MIT](https://github.com/markedjs/marked/blob/v17.0.1/LICENSE.md) | Build-time Markdown compilation. |
| [PrismJS](https://github.com/PrismJS/prism) | [MIT](https://github.com/PrismJS/prism/blob/v1.30.0/LICENSE) | Build-time documentation highlighting. |
| [esbuild](https://github.com/evanw/esbuild) | [MIT](https://github.com/evanw/esbuild/blob/v0.25.12/LICENSE.md) | Documentation bundling at build time. |

Revisions and hashes are recorded in [dependencies.lock.json](dependencies.lock.json),
[the CyUI lock](editor/cyui-source.lock.json) and [the CyDoc lock](.CyDocBuild/cydoc.lock.json).
Retain the [third-party notices](THIRD_PARTY_NOTICES.md) and `licenses/`; this table
does not replace the complete texts. CyDoc, marked, PrismJS and esbuild notices
also ship in `Documentation/DocData/licenses/`. Retain the MIT copyright and
permission notices when redistributing the original code. Published releases
keep the license notices supplied with those packages; the source license
change does not replace existing release assets.

## References and links

- [Product website](https://mrmybal.github.io/CyCodeReader/).

- [English documentation](https://mrmybal.github.io/CyCodeReader/Documentation.html#/en/overview) · [Documentation française](https://mrmybal.github.io/CyCodeReader/Documentation.html#/fr/overview).
- [Release notes](Docs/Releases/v0.1.12.md) · [Downloads](https://github.com/MrMybal/CyCodeReader/releases).
- [Source repository](https://github.com/MrMybal/CyCodeReader) · [Issue tracker](https://github.com/MrMybal/CyCodeReader/issues).
- [CyCode Core](https://github.com/MrMybal/CyCode) — the shared native document/project engine.
- [CyCodeIDE](https://github.com/MrMybal/CyCodeIDE) — the IDE consuming Core and this same graphical `editor/` library.

<details>
<summary><strong>AI Usage</strong></summary>

- [Start here: project instructions](AGENTS.md) — ownership, dependency and platform rules.
- [Build and shared-editor integration](Docs/Development.md) · [Architecture](Docs/Architecture.md).
- [Reader plugins](Docs/Plugins.md) · [Comparison providers](Docs/Comparison.md) · [SDK/MCP contracts](Docs/MCP.md).
- [Showcase and static publication](website/README.md) — EN/FR content, previews and GitHub Pages composition.
- [Documentation toolchain](.CyDocBuild/README.md) — generate and ship the complete offline reader.

</details>
