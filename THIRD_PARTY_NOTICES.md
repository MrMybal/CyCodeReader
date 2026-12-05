# Third-party notices

CyCodeReader's original source, including the shared `editor/` library, is
licensed under the [MIT License](LICENSE) (`MIT`).
Copyright (c) 2026 Cyberalien; see [COPYRIGHT](COPYRIGHT).
Dependencies retain their own licenses and copyright notices.

| Component | License | Source |
|---|---|---|
| JetBrains Mono Regular 2.304 | SIL OFL 1.1 | https://github.com/JetBrains/JetBrainsMono/tree/v2.304 |
| CyCode Core | MIT | https://github.com/MrMybal/CyCode (core-source.lock.json) |
| Monocypher 4.0.3 | BSD-2-Clause OR CC0-1.0 | https://monocypher.org/ |
| CyInstaller 0.1.1 (separate installer/updater) | MIT | https://github.com/MrMybal/CyInstaller (cyinstaller-source.lock.json) |
| QuickJS-NG 0.18.0 | MIT | https://github.com/quickjs-ng/quickjs/tree/d7215b0ad3fc2c562e8317fd9bca058fd4863804 (embedded Code Mode) |
| libcurl | curl license | https://curl.se/ (SDK HTTP/HTTPS) |
| CyInsightLib 0.1.1 | MIT | https://github.com/MrMybal/CyInsightLib/tree/bc844721f2c1be0d037cc506be4f7d0d921329a4 (optional profiling) |
| CyUI | MIT | https://github.com/MrMybal/CyUI (editor/cyui-source.lock.json) |
| Dear ImGui | MIT | https://github.com/ocornut/imgui |
| TextEditor | MIT | https://github.com/goossens/ImGuiColorTextEdit (bundled by pinned CyUI) |
| Tree-sitter and Rust/Java/JS/TS/HTML/CSS grammars | MIT | https://github.com/tree-sitter |
| SDL3 | zlib | https://github.com/libsdl-org/SDL |
| nlohmann/json | MIT | https://github.com/nlohmann/json |
| CyMCPSDK 0.8.0 | MIT | Reviewed local SDK source snapshot; Core/Platform/Http/MCP/AI/ChatUI |

Notices are preserved in licenses/. Exact source revisions and SHA-256 archive
hashes are in dependencies.lock.json; the immutable CyUI Git revision is in
editor/cyui-source.lock.json; the native Core lock is core-source.lock.json.
The copyright holder also licenses the original CyCode Core code used by Reader
under MIT as part of the CyCode family license transition. This permission is
retained in licenses/CyCode-Core.txt and applies to the source revision recorded
in core-source.lock.json; the source revision itself is unchanged.

Monocypher retains its complete dual-licence notice in licenses/Monocypher.txt.
Downloads remain outside Git in runtime/.
editor/scripts/prepare_texteditor.py patches only a build-local widget copy;
original upstream sources and notices remain intact. Windows system fonts are
loaded when available and are not redistributed. Code views use the bundled,
unmodified JetBrains Mono Regular; the SIL OFL and copyright notice are retained
in licenses/JetBrainsMono-OFL.txt. Other interface text uses platform fallbacks.
Binary distribution still requires a complete transitive notice/package audit.


The expanded CyUI Code build includes selected Lexilla engines, Scintilla public
headers and generated SciTE keyword/property data under their common permissive
license. Exact source commits/checksums are in CyUI's
third_party/code-syntax.lock.json. No Scintilla editor or Notepad++ GPL code is
linked. Preserve licenses/Lexilla.txt, Scintilla.txt and SciTE-Properties.txt with
distributions using this build. The native ABI example is Reader source; it does
not wrap a Notepad++ plugin binary.


Local help uses [CyDoc](https://github.com/MrMybal/CyDoc), MIT, pinned by
`.CyDocBuild/cydoc.lock.json`. The exported help includes its MIT notice
and the Marked, PrismJS and esbuild notices in `Documentation/DocData/licenses/`.
Only image/gallery runtime modules are distributed; no Three.js runtime is included.

ChatUI also links MD4C (MIT); see licenses/MD4C.txt. CyMCPSDK Http uses cpp-httplib and PicoSHA2 (MIT); see licenses.

CyInstaller is built separately with its own pinned dependencies. Reader preserves the
CyInstaller MIT license in licenses/CyInstaller-MIT.txt and its compiled-engine
dependency notices in licenses/CyInstaller/. JetBrains Mono is covered by the
existing OFL notice. The engine uses a separate pinned CyUI build.

Code Mode links the interpreter core statically; no QuickJS CLI, Node.js or JavaScript runtime DLL is distributed. Preserve licenses/QuickJS-NG.txt and licenses/curl.txt. Optional profiling uses one shared CyInsightLib runtime per process and retains licenses/CyInsightLib.txt; captures start only at the application’s explicit request.
