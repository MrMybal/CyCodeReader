# Validation

## 0.1.12 SDK integration — 2026-12-05

Production Reader builds use CyMCPSDK 0.8.0 `721df76` (including the parallel HTTP timeout fix), Core `b29fdd9`, source API 1 and the unchanged CyUI pin. Windows and native Ubuntu 24.04 WSL builds compile the embedded QuickJS-NG Code Mode. The native-only Windows and Linux builds omit the interpreter and reject an explicit runtime request to enable it.

The production CLI acceptance runs independent synthetic profiles concurrently and exercises five/six bootstrap tools, paged discovery, category counts/filters, selective schemas, documentation metadata and lazy/chunked CyDoc reads, custom formats, native grep/context/cursors without replay, UTF-8/Unicode, protected read/edit/owner controls, concurrent HTTP calls, API chains, parallel VMs/Promise.all, cancellation and no mutation replay after errors. Both Windows and Linux pass the Code Mode matrix. The native-only Windows/Linux matrices and seven existing CLI/MCP workflows on both platforms also pass. No provider login, paid inference, visible desktop acceptance or Android Reader runtime is implied.

The optional instrumented Windows CLI links one shared CyInsightLib 0.1.1 runtime. An app-owned session outlives services and workers; static host/SDK names are recorded. The UTF-8 capture-path check passes, and synthetic argument/script/link/result sentinels are absent from capture bytes. Normal release builds leave instrumentation off and open no capture. This check is not an exhaustive audit of every third-party trace path.

The actual Windows/Linux setup and portable payloads pass isolated default/custom Unicode destination checks, upgrade from 0.1.11, installed CLI fingerprint/default-documentation checks, verification and data-preserving uninstall. Archives, Debian metadata, embedded setup payloads and update hashes are checked. Gitleaks reports no findings in the source snapshot or extracted Windows/Linux deliverables, including executable strings. No graphical startup is performed in this matrix.

Packaging and final release verification records remain private under runtime/records/release-0.1.12; they are not shipped in the application or used as evidence for unexecuted platform checks.

## 0.1.11 installation-folder packaging correction — 2026-11-29

CyInstaller main integration instructions at `d0d6ae2` correct the earlier
migration example. The manifest now uses the real CyCodeReader name for shortcuts
and inherits `{programs}/{app.name}`, preserving the user-install parent and
`allow_custom_dir: true`. App ID, source, scope, signing mode and user-data paths
are unchanged. The existing official engine pin remains `410d520`.

The application is not recompiled: all 20 Windows application EXE/DLL hashes and
all four Linux ELF hashes in the generated payloads match the previously validated
0.1.11 release. Only packaging metadata and bundled documentation change. CMake
installation/staging and CyInstaller release tools reuse the existing builds.
The five source/data packaging checks pass. The complete EN/FR manual retains its
page IDs/anchors and adds installation-location/existing-install guidance: 124
localised pages and 936 routes; DOM and local showcase checks pass.

Isolated Windows and Linux .run acceptance covers default and custom Unicode
paths, actual normal Reader startup/closure, managed update/relaunch and startup
confirmation, uninstall retaining preferences/data, and rejection of an occupied
canonical directory without inventing a suffix. The old suffixed installation
keeps its recorded root through an update; controlled uninstall/reinstall moves
to the canonical location while preserving its profile, scope and trust. Windows
shortcut paths and uninstall DisplayName use CyCodeReader. Moved portable archives
verify/update while preserving data. Private 0.1.12 transaction fixtures contain
unchanged 0.1.11 application code and are never published.

Linux acceptance uses Xvfb/Mesa and private PID/mount namespaces with temporary
filesystems; package production stays on the native Linux filesystem to preserve
Unix modes. The real .deb is installed and reinstalled at the same application
version with APT inside a private COW root; native registration/verification,
normal-user Reader startup/closure and data-preserving removal pass. Its system
package root is unchanged; custom folder choice belongs to the .run installer.
No host package state, existing user installation or receipt is rewritten. The
owner explicitly requested this packaging acceptance; the general antivirus
restrictions remain. No workflow is dispatched or enabled.

## CyInstaller 0.1.11 release — 2026-11-29

The release uses official CyInstaller 0.1.0 source `410d520` and separately
verified Windows/Linux engine archives. The explicit distribution mode is
GitHub/HTTPS/SHA-256, without a publisher key or signature file. Core `b902736`,
CyUI `e8ccec0` (Zig/ZON) and CyMCPSDK `e562c73` remain source-locked. No upstream
checkout or antivirus setting is changed. The owner's current release request
explicitly authorizes isolated installer/update and native application acceptance;
it does not remove the repository's general native-execution suspension.

Windows x64 MSVC and Ubuntu 24.04 x64 GCC 13.3 production Release builds use tests
OFF and public updates ON. Linux is built on WSL's native filesystem, with source
paths remapped and the same verified offline help export. No macOS binary is built.
Distribution and packaging source checks cover production metadata, architecture,
GitHub mode, engine receipts, path ownership and generated portable artifacts.
The opt-in headless Distribution, UpdatesUI and SyntaxModes fixtures cover adapter
results/cancellation, accepted save/cancel close flows, EN/FR themes/DPI, syntax
preferences, comparisons and contextual UTF-8 fragments.

The seven actual CLI/MCP scenarios pass on Windows and Linux: exposed operations,
Free access and explicit protected access, live revisions/disk guards, resources
and expiry, durable job quotas/recovery without replay, native bridge ownership
and read-only SQLite import. Hidden graphical ChatUI acceptance uses a synthetic
loopback provider: live buffer edits, GUI selection/Undo/Redo, read-only denial,
streaming/cancellation, restored private history, allowed/denied remote tools,
bounded context, attachments, model discovery and surfaced provider errors.
It does not validate any external AI vendor. Scripted asynchronous operations
wait for the controller to become idle while the UI keeps polling/rendering;
fixed frame delays alone are not used as completion signals. Linux chat fixture
storage may use tmpfs; separate CLI tests exercise filesystem job persistence.

Actual Windows offline setup, Linux .run setup and generated portable archives
exercise distinct installed/A/B copies, UTF-8 paths, movement and invocation from
a different working directory. Corrupted payloads are refused. Download/apply,
normal Reader closure, actual CyInstaller GUI completion, relaunch with
`--cy-updated-from`, application startup confirmation, verification and rollback
after another move are exercised. User data and unrelated copies are preserved.
The private 0.1.12 transaction fixture contains the current Reader binary; it is
not a future compiled application or a public release.

The real Debian package is installed by APT and verified inside an isolated
copy-on-write root with the native engine and real dpkg maintainer scripts.
The editor runs as the normal user under Xvfb/Mesa, closes normally and preserves
preferences and a Unicode document. This avoids changing the existing host APT
state after an unrelated interrupted package operation. No publisher APT source
is configured. Linux graphical checks cover X11 with Mesa, not every compositor,
driver, display arrangement or desktop authorization agent.

CyDoc 0.2.0 exports 124 complete EN/FR pages with 932 checked routes. Integrity,
translation, anchors, DOM learning paths/search/notes, diagrams, gallery and six
themes are checked. README/download metadata and the local showcase are updated;
GitHub Actions remains disabled, so hosted Pages is not redeployed. Full tab and
Undo-session restoration across an update is not implemented: save files first.
Physical IME, high-DPI/multiple-monitor desktop coverage and vendor AI/network
conditions remain separate acceptance work. Private logs and fixture data are
kept outside Git and release assets.

## Core/IDE source alignment — 2026-11-13

Reader working sources pin published Core 0541cd0c438bcca507da232e9e1caa2156596910, with native/common
source API 1 and existing CyUI 0ba1ba663b4b2bf46d066a32829bc91ea2743cba. At review
time IDE main is 1ca2f26d56d7b5dc0dbf4db92e3a08be06ca8e89 and independently
pins Core 8b8b7cefef47272871afe7774999f8b838ba1ab1. Reader does not rewrite the
IDE checkout or lock. Relative to Reader's f5e6261 baseline, consumed module
changes are Process pipe draining and Tools discovery; project indexing/MCP
features remain in their owning Core profile. Reader still builds no Engine.

Fresh graphical and headless Windows x64 Release production builds pass in
runtime/build-core-0541cd0-vs and runtime/build-core-0541cd0-headless-vs, tests
OFF and public updates ON. Graph inspection confirms one native Document,
LargeText and Process implementation, one TextEditor and one ImGui; no native
test target. The ten pre-existing modified/new files, including assistance
corrections, were snapshotted and retained byte-for-byte before this validation
entry was prepended. The first simultaneous configurations contended for the
dependency Git index; the graphical configuration was then rerun against the
resolved clean explicit Core. No lock file was deleted or checkout reset.

Source checks parse 33 Python/17 JSON files; five mocked resolver and three
distribution-policy checks pass. Assistance, completion, snippet and paged
fixtures pass MSVC /Zs only, with no native fixture linked or run. The complete
EN/FR manual passes integrity and DOM checks: 78 pages, 490 routes. UTF-8 and
Git whitespace checks pass. No application, CLI, helper, installer or native
test is launched. GUI, install/update and platform runtime acceptance remain
suspended according to AGENTS.md. GitHub Actions is untouched; no push, tag or
release is performed. Public 0.1.7 packages and their original Core pin remain
unchanged. This is an unreleased local source alignment.

## Ordinary editor assistance correction — 2026-11-12

Unreleased working sources add default document-word completion, selection
occurrence display and Allman-style C/C++/Unreal/C# block indentation on Enter.
The default provider is replaced by a host's explicit completion callback; it
does not claim project semantic/member/import completion. Full-document format
passes are not added. The public 0.1.7 packages remain unchanged.

The Windows x64 Release production build passes with BUILD_TESTING=OFF. One
native TextEditor and one ImGui remain in the graph. No CyUI source/lock or
workflow is modified. The new assistance fixture and the existing completion
and snippet fixtures pass MSVC /Zs; none is linked or executed. Prepared cases
cover repeated-word ranking, reset invalidation, comment/string exclusion,
keyword vocabulary, spaces/tabs, exact caret/Undo/Redo, initializer/comment
guards, Unicode whole-identifier occurrences and independence from Find marks.

Source checks parse 33 Python and 17 JSON files. Bilingual manual verification
passes for 78 pages and 490 routes; DOM checks pass without a browser/server.
Git whitespace and UTF-8 checks pass. No native application, helper, CLI,
installer or native test is executed under the existing antivirus suspension.
Actual keyboard-popup, visual highlight/theme/DPI and block-format behaviour
remain runtime acceptance work; this evidence is compiler/data only.

## 0.1.7 public package publication — 2026-11-11

The owner authorized push and binary publication after the local preparation
below. The production executable is unchanged; the release manual removes its
preparation label and is regenerated into both packages. Windows x64 Release,
public updates ON and BUILD_TESTING=OFF remain the release profile. Package
inventory, complete offline EN/FR manual, SHA-256 sums, source/payload secret scans
and GitHub asset digests are checked for publication. README/showcase source
links target 0.1.7; the online showcase is not deployed by this publication.

GitHub Actions stays manually disabled. The source commit/tag and release assets
are published directly, without a workflow run. The published numeric version
uses prerelease=false for /releases/latest; application maturity remains BETA.
No application, helper, CLI, installer or native test is executed. Desktop,
install/update, IDE backend runtime, Linux and macOS acceptance remain unverified
under the existing antivirus suspension.

## 0.1.7 local preparation — 2026-11-11

Core is pinned to f5e6261bf8acf22d0b3241622ed4294322724fb9 and CyUI to
0ba1ba663b4b2bf46d066a32829bc91ea2743cba, both checked against their published
main revisions at preparation time. Source API 1 and the single native owner
remain. The shared editor also detects the first CRLF past a page boundary and keeps
the widget drawing while a native proposal is pending so queued typing is retained.
The embedding CMake path validates and reuses the host Core owner; its standalone
resolver remains exact. These three IDE-coordinated changes were reviewed here.
The shared backend contract documents authoritative commit receipts,
notification warnings, ambiguous RPC reconciliation and guarded native history.
Reader does not link Engine or claim execution of the IDE backend.

Windows x64 Release production builds pass for the graphical and headless
profiles in runtime/build-0.1.7-vs and runtime/build-0.1.7-core-vs. Both use
BUILD_TESTING=OFF and public updates ON; no generated executable is launched.
The graph contains one native document/paged/process implementation and one
ImGui/TextEditor, with no Engine or native test target. The portable ZIP and
per-user installer are compiled locally in dist/0.1.7, with SHA256SUMS.txt;
archive contents, managed paths, notices, fonts and documentation are verified.
The installer is compiled with ISCC, never installed or executed.

Source checks parse 32 Python and 17 JSON files. Five mocked resolver checks and
three distribution-policy checks pass. Eleven existing/native fixture sources
pass MSVC /Zs only; no fixture is linked or executed. The bilingual CyDoc manual
passes integrity, translation, route and DOM checks. The local showcase passes
its data/link/resource checks and keeps real public 0.1.6 download links while
describing 0.1.7 as in preparation. UTF-8 and Git whitespace checks pass; the
reviewed source snapshot has no Gitleaks findings.

GUI, clipboard, installation, update/restart, IDE backend runtime, Linux and macOS
acceptance remain unexecuted under the existing antivirus suspension. No app,
helper, CLI, installer or native test is run. No installation is changed, no
tag or release is created and no workflow is modified or run. Source publication
for IDE pinning is separate from these local packages.
Public downloads remain 0.1.6. See [release notes](Releases/v0.1.7.md) and
[paged-text limits](PagedText.md).

## Native Core and shared paged editor integration — 2026-11-11

Unreleased working sources on Reader main use owner-approved Core
`a02375f355f8f33e3b21c30e0dbc05924f5c28d7` and CyUI
`0ba1ba663b4b2bf46d066a32829bc91ea2743cba`. This supersedes the original
handoff's 1e06e65 Core pin. The existing codex/core-common worktree was inspected
and its services consolidation was merged into main without changing branches
or touching its pre-existing AGENTS.md edit. Reader's 0.1.6 updater fix remains.

Windows x64 Release production compilation uses BUILD_TESTING=OFF, development
CyUI overrides OFF and public updates OFF. The executable is
`runtime/build-core-paged-vs/Release/CyCodeReader.exe`; the complete compilation
log is `runtime/build-core-paged-vs/build.log`. No installer/release is published
and no existing installation is modified. The native headless profile also builds
production targets with no graphical dependency or project Engine.

Actual source/data checks: 32 Python files and 17 JSON files parse; five mocked
Core resolver policy checks and three packaging policy checks pass. MSVC /Zs
checks eleven fixture sources, including the new paged editor fixture, existing
editor/experience/comparison/filtering/module checks and updater/distribution
parser cases. They are not linked as tests or executed. The local CyDoc export
has 78 localised pages and 488 validated routes with complete EN/FR; its DOM
checks pass without a browser/server or native application. Build-graph inspection
confirms one native document/paged/process implementation, one ImGui and one
TextEditor, no Engine and no native test target. UTF-8 source checks pass.

The shared injectable PagedTextBackend contract compiles, with byte continuations,
UTF-16 selections, prepare/apply acknowledgements, native Undo/Redo, full saves and
checkpoints; IDE Engine-backend execution is not established by this Reader build.
The standalone 96 MiB, long-line, BOM/mixed-newline/Unicode, cross-page edit,
stale-page, read-only, conflict, Undo/Redo and complete-save fixtures are prepared
and syntax-checked only. Interactive clipboard/cut failures, cancelled typing,
themes/density/DPI, installation/update, Linux and macOS remain unexecuted under
the antivirus suspension. No native app, helper, CLI, installer or test is run.
GitHub Actions remains untouched and disabled; nothing is pushed or tagged.

See [PagedText.md](PagedText.md) for the exact native standalone session/recovery
and shared streaming-syntax gaps, operation budgets and current paged limitations.


## Windows update handoff correction — 2026-11-11

An installed 0.1.4 report recorded Invalid update arguments. Its downloaded
0.1.5 installer matches the published SHA-256 exactly. Source analysis identifies
the unescaped trailing directory separator returned by SDL_GetBasePath: it
escapes the closing quote and consumes subsequent helper arguments. Failure
happens before package application; source user paths are not part of this report.

The production handoff now shares native-process Windows argument quoting and
validates its paths/digest/parent before launching. The existing distribution
fixture adds twelve compiler-evaluated checks on the actual quote helper, plus
Windows parser round-trip bodies covering trailing separators, spaces, Unicode,
UNC/root paths and intact digest/parent tokens. The native fixture is checked by
MSVC /Zs only; its Windows parser, installer, helper/restart and filesystem bodies
are not linked or run. Production Release compilation keeps BUILD_TESTING=OFF.
Full installed/portable online handoff and platform acceptance remain pending
under the antivirus suspension. No application or installer is launched.

## Release 0.1.5 preparation — 2026-11-11

The Windows x64 public Release build now uses the clean published CyUI
6173630ad5eb1e585eee1a0e7d3617285563e774 source lock, development overrides OFF,
public update checks ON and BUILD_TESTING=OFF. It incorporates the earlier
search/presentation/shutdown work below. Core supplies the font; native Code,
CodeEditor and Diff supply zoom and syntax palette roles. Reader retains its
build-local search/snippet/semantic compatibility hooks.

The per-user installer and complete stored portable ZIP are prepared locally,
with the paired English/French manual, original notices and verified SHA-256
checksums. Source/data, packaging policy and documentation/showcase checks are
separate from native acceptance. No application, installer, updater or native
test is launched. Closure timing, actual wheel/font/DPI rendering, network
updates, clean-machine installation and Linux/macOS remain unverified.
GitHub Actions stay suspended during source/tag/release publication.

## Prompt window closure — 2026-11-11

The native shell now hides main and detached windows before Reader waits for
its owned workers, also during exception unwinding, and avoids another render
after exit is accepted. SDK/update cancellation starts only after the existing
dirty-document guards accept closure; cancellation also starts immediately on
destruction. The SDK's previous unconditional two-second delay is removed.
Worker joins, preference persistence and update handoff remain owned by the
existing shutdown path; no worker is detached or abandoned.

Windows x64 Release production compilation and source/data checks pass with
BUILD_TESTING=OFF. The existing offline update-UI fixture now specifies that
dirty/cancelled closure keeps services running and accepted/repeated closure
signals both cancellations. Its body is checked by MSVC /Zs only, without
linking or running a native test. Actual closure timing, in-flight network/plugin
work, detached-window visibility, exception/SDK process-tree behavior and
Linux/macOS acceptance remain unverified during the antivirus suspension.
No application, native test or GitHub Actions workflow was launched.

## Search preview, editor font and text zoom — 2026-11-11

Windows x64 Release Reader builds against the unchanged locked CyUI revision,
with BUILD_TESTING=OFF. Source syntax/data checks pass. The bundled unmodified
JetBrains Mono 2.304 file matches its recorded SHA-256, and its OFL notice is
deployed alongside the binary. The package/update allowlist accepts only the
specific bundled font path. CyUI and its downloaded backend stay unchanged;
font/zoom and brace-only scope guides use the existing build-local adapter.

Global previews now carry query/options/theme-bound display spans. Global tab
marks ignore stale local selection scope. Existing opt-in Experience sources
add preview invalidation, source/Undo preservation and Ctrl+wheel/read-only/
view-isolation/bounds contracts; Distribution sources cover the exact font path.
These fixture bodies are syntax checked only, without building or running native
test executables. Visual search/zoom/guides, actual wheel/trackpad events, font
rendering, runtime package updates, detached windows and Linux/macOS remain
unverified under the existing antivirus suspension. No GUI or Actions was run.

## Shared Core extraction — 2026-11-08

Reader 671c588b924f9da2655843f64615b6b6bc7076e6 pins Core
84e4c7831afeab27406a958a957db23fe005eae8. All 17 native/service/view CTests pass
on Windows x64, Ubuntu x64 and macOS arm64, and the separate seven-case headless
graph also passes. Exact run:
https://github.com/MrMybal/CyCodeReader/actions/runs/42493128377

The suite exercises actual shared documents/codecs, data/native plugins, revision
and disk guards, real CLI/loopback EOF cleanup, Git environment isolation,
comparison/history, editor Undo/Redo, syntax, snippets, filtering and CyUI views.
Catalogue assertions now match the pinned 102 built-in modes including Verse.
Snippet completion follows the actual backend chord; tests cover default/custom
chords and macOS physical-to-logical modifier mapping. JSON/string conversions
and translated varargs were corrected for portable C++ behavior.

Windows production Reader and minimal native component builds also pass locally,
with tests OFF. No native app, CLI, updater, debugger or test executable was run
locally. Source/data checks, local compilation and runner execution are separate
evidence. Headless view loops do not prove OS windows, GPU drivers, IME, actual
multi-monitor behavior or every distribution package. Original active Reader
sources remain untouched; these changes are on codex/core-common.

## Shared Verse syntax — 2026-11-06

Windows x64 Release Reader compiles against the exact committed CyUI Verse
revision, with native tests OFF. Both Reader and CyCode use the shared native
scanner and catalogue. The actual scanner passed 32 compiler-evaluated assertions;
catalogue/plugin/editor test bodies were checked by MSVC /Zs only, not executed.
Reader source checks passed (24 Python and 14 JSON files); its paired EN/FR
manual regenerated with validated anchors, assets, translations and references.
No GUI, SDK/MCP or native test executable was launched. Runtime plugin/Undo,
UI/theme/DPI and Linux/macOS acceptance remain pending. Verse compilation and
an official UEFN language-service integration are not included.

## File comparison and native Git plugin — 2026-11-03

Windows x64 / MSVC 2022 Release compilation and all **15 CTests passed** with the
locked CyUI revision. The actual CyUI Diff module is selected; no library checkout
or vendored editor source was changed. A separate core-only build passed **6/6
CTests** without SDL/ImGui/CyUI. The existing real CyToolsCore HTTP/official MCP
client acceptance test also passed with the updated native CLI and the existing
ABI 1 sample plugins.

The native Git DLL passed **8 independent local-repository scenarios**: distinct
HEAD/index/disk/unsaved buffers, Unicode/spaces/literal pathspecs, untracked and
staged-deleted files, unborn repositories, linked worktrees/nested repositories,
detached HEAD, real conflicting branches/index stages, UTF-16/Windows-1252,
binary/oversized refusal, ambient Git directory/index isolation, missing Git and
disabled external filter/fsmonitor execution. Index and working-file bytes remain
unchanged by plugin calls. Git 2.45.1.windows.1 was exercised locally.

The real ImGui Reader comparison view is exercised without SDL video or OS
windows: two unsaved tabs, saved baseline versus an external disk edit, selected
file/picker cancellation, line additions/removals, source closure, stale results,
refresh, read-only documents, the common Core plugin API, menu filtering in French
and native library lifetime pinning after owner destruction. Both diff layouts
render in Graphite/light-grey, EN/FR and 100/200% DPI. The standard module tests
retain their six-theme/density/DPI and branding checks.

See Comparison.md and Plugins.md for use, bounds and callback ownership. No GUI
application/installer was launched, no user repository/index was modified, and
no fetch/push/private-release request was performed. Commits/merges/worktrees in
the tests belong exclusively to temporary fixtures. Full desktop interaction
and Linux/macOS execution remain unverified under the existing protection issue.

## Application branding — 2026-11-03

The supplied PNG/ICO artwork is integrated without changing the original files.
Windows Release compilation and all **13 CTests passed**. The module test decodes
the real logo with SDL's PNG loader, checks transparent/visible pixels and draws
the branded Reader views in six themes, two densities and 100/150/200% DPI without
initializing SDL video or opening OS windows.
Offline PE resource inspection confirms that CyCodeReader, its updater and the
compiled installer contain the original application icon's **10 resolutions**,
with matching frame payloads. The rebuilt portable ZIP contains all four supplied
PNG/ICO files byte for byte; its manifest, CRCs and release SHA-256 sums pass.
Setup's small wizard image uses the same transparent PNG. The GitHub README uses
a relative image reference, so it renders from the repository without an external
image host. The application/installer were not launched, and no push was made.
Desktop/installer pixel acceptance remains pending with the existing protection
investigation; the offline checks above do not establish that acceptance.

## Public distribution preparation — 2026-11-03

Windows x64 / MSVC 2022 Release compilation passed with the clean locked CyUI
revision and the existing checksum-pinned dependency cache. All **13 CTests
passed**, including two independent offline distribution checks and a real
ImGui update-panel test without SDL initialization or native OS windows.
The latter covers English/French, graphite/light-grey, 100/200% DPI, unchanged
unsaved documents, guarded closure and cancellation of the update handoff.
Native distribution checks exercise numeric versions, exact edition/asset
selection, absent/malformed SHA-256 metadata, untrusted API URLs, traversal,
Windows device names, case collisions, corrupt/compressed archives, manifest
mismatch, real instance locks, actual filesystem rollback, managed-file removal
and preservation of preferences/custom plugins. No GitHub request is involved.

The Windows portable ZIP and per-user installer compiled successfully. The
packager verifies installed resources, app-local MSVC DLLs, ZIP CRCs/manifest,
file allowlists and final SHA-256 sums. The installer was compiled with the
official digitally signed Inno Setup 6.7.4 compiler deployed in portable mode;
the Reader installer/application was not launched or installed.
`CYCODE_READER_PUBLIC_UPDATES` is **OFF** in these preparation binaries. No local
GitHub token, credential read or private-release test is implemented/performed.
See Distribution.md for enabling the public build and the exact release names.

Online download/redirect behavior, hosted release CI, installed upgrade/uninstall,
full desktop interaction, code signing and clean-machine acceptance remain
unverified. Full update acceptance will be performed with successive public
releases after the repository becomes public. The locked CyUI source must also
be reachable by the release runner. No repository visibility change, commit,
push, release publication or security-setting change was performed here.

## Separation milestone (before modular migration)

This repository was extracted from the locally developed CyCodeReader and the
actual shared editor library in CyCode. Historical Windows desktop acceptance
covered editing/undo/redo, save guards, six themes, two independent processes and
real detached native windows, with OS hidden flags checked. That history does not
establish graphical acceptance of the newly separated build.

Current Windows x64 checks passed:

- Gitleaks scanned all 92 publishable source files, including initial untracked
  sources: zero leaks. Runtime environments, downloaded sources, SDK wheels,
  credentials, reports and binary outputs are excluded from Git.
- Independent Reader build from its own checkout and own hash-pinned dependency
  cache, with CyUI supplied separately. No CyCode source checkout is a build input.
- All eight GUI-enabled CTests passed without an OS window. They include file
  save/conflict/encoding guards, actual native/data plugin loading and commands,
  typed options, native revisions/search, snippet behavior, shared syntax/colors,
  and the real-widget Reader integration for plugin keyword/type/comment roles,
  native edit synchronization, one-step undo and unsynchronized-edit refusal.
- The core-only build and all three CTests passed without CyUI/SDL. UTF-8/BOM,
  UTF-16 LE/BE with surrogate pairs, strict Windows-1252 conversion, no-op byte
  preservation, pending encoding/newline metadata and malformed/lossy refusal
  are exercised by native document tests.
- A real shared CyToolsCore 0.10.1 HTTP service and two official MCP 1.30.0 clients
  passed schema, live document, native/data plugin, encoding metadata, read/write
  permission, private-job isolation, stale revision, explicit save, dirty-close
  and disk-conflict acceptance. Unicode Windows CLI file arguments are exercised.
  The private SDK wheel hash is verified by setup_sdk.py; it is not published.
- CMake portable install deployed the executable, locales, SDK facade/manifest,
  native plugin/library manifests and license notices into a private test folder.
  The executable was not launched. This is a resource/package smoke check, not
  full desktop or clean-machine acceptance.
- CyCode compiles against the extracted editor module; its 36 native and 20
  official MCP regression tests passed. Reader's document test now belongs to
  this repository and is no longer counted in CyCode.

No GUI launch or protection-setting change is performed by
the build script. The existing protection-related GUI investigation remains open;
no old quarantined CyCode binary is restored. Linux/macOS execution and a public
binary installer/package remain unverified.

Reader has no language-server completion, project semantic colors, debugger, full Git repository workflows,
folder-wide search, macro recorder, remote extension marketplace or unsaved-document
crash recovery. The new native Git plugin supplies read-only file comparisons,
not repository management. Plugin languages currently use C++/JSON lexical bases; arbitrary
external parser engines and per-plugin UI panels remain pending. Native plugins
are trusted in-process code and cannot be forcibly cancelled or sandboxed. Full
Notepad++ feature coverage and the newly expanded desktop visual flow remain pending.


## Modular CyUI migration — 2026-11-02

The application now resolves official CyUI commit
10e3646482dc8ac587556f475fe2054a88ec5c9e, independently of the local library checkout.
The UI was built from a fresh runtime/build-modular-vs CMake configuration using
Windows x64 / MSVC 2022, the locked ImGui docking revision and C++20.

Executed checks:

- All **9 GUI-enabled CTests passed**. The existing 8 document/core/widget tests
  still pass, including C++/Unreal/C# token roles, six-theme contrast, Tree-sitter,
  snippets, atomic completion, exact tab/UTF-8/final-newline behavior and native
  revision/Undo guards. The 10,000-line highlighting fixture completed in about
  20 ms in this run; that is fixture evidence, not a general performance claim.
- New reader_cyui_modules tests actual Reader views without SDL initialization or
  OS windows: six themes, compact/comfortable density, 100/150/200% DPI, read-only
  plugin JSON, common editor draw/transactions and one-step Undo/Redo, keyboard
  command filtering/disabled commands/Enter/Escape, navigation to a clipped row,
  Inspector pointer/text input and Escape/commit, native option revision changes,
  bounded log filtering/clear and source view revision checks.
- A fresh runtime/core-modular-vs build and **3 core-only CTests passed**.
  That configuration contains no CyUI/ImGui/SDL target or source dependency.
- The existing official MCP acceptance unittest passed against the newly built
  native CLI, with the real CyToolsCore 0.10.1 service and MCP 1.30.0 clients.
  Documents, plugins, encodings, permissions, jobs, stale revisions, explicit saves,
  dirty close and external disk conflicts remain covered.
- Dependency guards accepted the exact clean checkout, rejected a wrong lock
  revision and a modified temporary checkout, and preserved its modified files.
- Generated build projects contain exactly Core, Code, CodeEditor, Commands,
  Inspector, Diagnostics and their single TextEditor backend. One imgui.cpp and one
  build-local TextEditor.cpp are compiled; Audio/Gallery/browser/rendering adapters
  and imgui_demo.cpp are absent. Private evidence is in
  runtime/build-modular-vs/module-audit.json.
- CyUI and TextEditor license notices match the pinned bundled sources.
- Portable installation into runtime/package-modular-check deployed the executable,
  native/data plugin files, SDK facade, EN/FR locales and notices. Its executable
  was not launched.
- Gitleaks 8.30.1 scanned all 98 publishable files, including new untracked sources,
  with zero leaks. Runtime dependencies, binaries, credentials and reports were
  excluded. The redacted local report is runtime/audit/cyui-migration/gitleaks.json.

The original source checkout of CyUI and the CyCode application were not modified.
Full desktop pixel rendering, OS keyboard routing, detached windows and moving
between physical monitors were not re-run. The tests above verify ImGui draw data
and model/input interactions, not an OpenGL/SDL desktop capture. This avoids
repeated app windows and preserves the existing protection investigation.
Linux and macOS execution remain unverified. Exact compatibility/localization
adaptations still required by this CyUI revision are recorded in CyUI-Migration.md.


## Shared syntax catalogue and Logs — 2026-11-02

Local Windows x64 / MSVC 2022 / C++20 build:
`python scripts/build.py --cyui ../CyImgui_Interface --cyui-development --build-dir runtime/build-code-languages-vs`.
This is an explicit development-checkout build; the official source lock remains
unchanged until the expanded CyUI revision is published.

Executed checks:

- **9/9 GUI-enabled Reader CTests passed** after the new catalogue and Logs mode.
  The actual Reader view test selects new modes and its plugin language, opens a
  real temporary `.log` file, checks extension detection and removes plugin
  registrations at destruction. Existing six themes, two densities and
  100/150/200% DPI, Undo/Redo, Tree-sitter, Unreal/C# overlays, snippets and native
  completion tests still pass, without SDL initialization or OS windows.
- The editor integration test registers a declarative `.cycfg` definition and
  loads the compiled sample native DLL; UTF-8 JSON token results color the same
  common CodeEditor. The sample contributes `.cynative` through providerCommand.
- A fresh core-only build at runtime/core-code-languages-vs passed **3/3 CTests**,
  retaining no CyUI, ImGui or SDL dependency.
- The real CyToolsCore/MCP acceptance unittest passed using the rebuilt native CLI.
- CyUI's CodeEditor configuration passed **4/4 CTests**, including **101 syntax
  fixtures**, shader types/intrinsics, file associations, declarative rules,
  inherited word sets, callback validation, registry updates/removal and native
  revision/Undo checks. The HLSL 10,000-line fixture took about 78 ms in one run;
  this is fixture evidence rather than a general performance guarantee.
- Log tests verify whole-line Error/Fatal/Critical and Warning/Warn roles,
  normal INFO and untagged text, subdued verbosity, Unreal/bracketed/JSON formats,
  case-insensitivity, Error priority, complete-word matching, ANSI level prefixes,
  tabs/UTF-8/CRLF preservation, inherited log plugins, editing and Undo.
- Isolated CyUI Core, Code, Diff and DocumentViews configurations built with a
  supplied host ImGui and passed their feature checks with the exact module
  dependency closure. The full Windows build_demo.bat compiled successfully;
  its executable was not launched.
- **9 Unreal packaging unittests passed**, including relocation, Code dependency
  sources, renamed modules and retained vendor hashes. No UnrealBuildTool/engine
  execution was performed.
- Gitleaks 8.30.1 scanned **304 CyUI and 101 Reader publishable files**, including
  new untracked source and vendor files, with zero leaks. Runtime dependencies,
  binaries and private data were excluded. Local redacted evidence is under the
  CyCode runtime/audit/code-catalogue folder.

The portable test artifact is runtime/package-code-languages-check/CyCodeReader.exe
with native/data plugins, locales and all lexer notices. It has not been opened.
Full desktop pixel rendering, OS routing and physical multi-monitor tests remain
pending; the existing protection investigation is preserved. Linux/macOS builds
and execution remain unverified. No push was performed.


## Commit preparation — 2026-11-02

The CyUI syntax commit was exported from its exact staged tree, excluding the
independent localization/gallery edits still in the developer checkout. A fresh
Windows/MSVC build with all modules enabled for validation passed 6/6 CTests
(including all 101 syntax fixtures), and all 9 Unreal packaging tests passed.
Gitleaks found no secrets in the exact export; the commit hook passed as well.
The bundled TextEditor source retains the upstream line endings and updated
vendor hashes, limiting its diff to the actual shared syntax changes.

Reader now pins CyUI commit 37440e74c412bec5b737f344cd40cf5b1f8ff00f in the normal source lock.
The local managed dependency cache was updated from the clean commit, without
changing the developer checkout or pushing either repository. The Reader build
with that clean pinned source is recorded under runtime/build-modular-vs.


## CyUI quick filtering — 2026-11-02

The normal Windows/MSVC build uses the exact clean CyUI filtering revision
ff023e646c6a3038b3dfbfd53f6d2b4a2f5955e3. Core already provides the filter APIs;
no optional module, duplicate widget or library source patch was added.

All 10 GUI-enabled Reader CTests passed in runtime/build-modular-vs, including
new reader_filtering coverage of the actual menu renderer and Reader models:

- Stable action IDs across enabled states, translation and recent-file ordering;
  a pointer click selects the requested shared syntax, checked state survives,
  and disabled read-only encoding actions cannot run.
- English/French multi-word matching, accent folding, accented parent paths,
  plugin syntax extensions and translated submenu breadcrumbs; accented syntax
  names remain in their alphabetical group.
- Menu popup typing/focus and Escape clearing, Ctrl+F/Cmd+F in a filtered panel,
  Ctrl+F in a document, and Ctrl+Shift+F opening search across open buffers. The
  latter has priority over the native widget's conflicting Find All shortcut.
- Hidden property drafts, omitted plugin sections and closed panels cancel
  without configuring options or changing live document Undo/dirty state.
- Result-filter cache invalidation and stable 64-bit navigation IDs, including
  source paths containing literal ## characters. Code-search query semantics
  and stale-source revision guards are unchanged.
- The Open dialog preserves contributed language registrations. Actual views
  render in graphite/light-grey and 100/200% DPI. Existing module tests retain
  their six themes, two densities and 100/150/200% DPI coverage.

These tests create no OS windows and do not initialize SDL. macOS key behavior
is simulated in ImGui, not evidence of a macOS build. Linux/macOS execution,
physical display movement and desktop pixel acceptance remain unverified.
The rebuilt portable test folder is runtime/package-filtering-check; its
executable is not launched by the build. Gitleaks audit evidence is recorded
under the CyCode runtime/audit/reader-filtering folder. No push was performed.

## Reader interface, search and Git history — 2026-11-03

The Windows x64/MSVC GUI-enabled build passes **16/16 CTests** without SDL
initialization, GPU rendering or native application windows. The new experience
test draws the actual Reader in EN/FR, graphite/light-grey and 100/200% DPI. It
checks the default minimap/sidebar configuration, dedicated find, literal and
extended searches, whole-word/case behavior, UTF-8 positions, selection bounds,
empty/read-only replacement guards, one-step Undo, unsaved open-document scope,
stale/closed result invalidation, display-only search spans and actual code
right-click popup input. A near-match 4 MiB fixture exercises the linear matcher.
The diff test verifies exactly one scrolling canvas and input over both columns.

The actual loaded Git DLL passes **11 disposable-repository scenarios**, including
rename-aware metadata and old-path blobs, root/parent/two-revision comparisons,
line history, unchanged unsaved-range mapping, rejected changed ranges and a
104-commit two-page traversal with no duplicates. Existing worktree, conflict,
encoding, binary, size, literal filename and index/disk preservation checks pass.
Reader's actual history panel and asynchronous stale-selection guards are tested.

Optional CPU raster captures of real ImGui draw data were inspected for the
default editor, find/replace, search results/preview, context popup, Git history
and aligned comparison. They use an explicit legacy-test glyph preload for the
icons/French punctuation loaded dynamically by the desktop renderer. These are
headless layout evidence, not desktop/OpenGL acceptance. No app/installer was
launched; the existing protection investigation remains respected. Linux/macOS
execution, physical monitor movement and interactive desktop acceptance remain
unverified. Public update checks stay disabled and no credential is embedded.

## Embedded history file diff — 2026-11-03

The Windows GUI-enabled build passes **16/16 CTests** with the embedded history
diff. The actual Git/ImGui fixture verifies automatic first-row/root diffs, a
second revision against its parent, inline buffer and two-revision comparisons,
separate-window expansion, rapid selection with a previous worker still running,
discarded obsolete buffer replies and source closure. Rendering is exercised in
EN/FR, graphite/light-grey and 100/200% DPI. Live text, selection and Undo snapshots
remain unchanged by viewing the diff. The common bounded diff preparation is
shared with the standalone comparison window; no CyUI checkout or plugin ABI
change is involved. A CPU raster capture of the actual embedded view was inspected.
These checks create no OS windows. Desktop/OpenGL and other platforms remain
unverified under the existing acceptance constraints. Packages are regenerated
with public updates disabled; no publication, installation or app launch is made.

## Shared CyUI Diff correction — 2026-11-03

Reader pins clean CyUI commit a228501d9418550ce68d2d67b70cebbb8fa3ee2a.
ComparisonUI and the embedded history preview call native cyui::diffViewer;
the Reader-only renderer has been removed. DiffView retains source validation
and bounded document preparation. The CyUI API/state layout is unchanged.

The Windows/MSVC all-module CyUI build passes **8/8 CTests**. The new native
regression covers one scrolling child, wheel input over either column, vertical
scrollbar dragging, horizontal offsets with fixed gutters, row navigation,
explicit scroll restoration, hunk focus and empty documents. It draws split and
unified views across five themes, both densities, EN/FR and 100/150/200% DPI.
build_demo.bat succeeds; all ten hidden DX11 gallery captures (five themes and
two densities) pass and their comparison sheet was visually inspected.

The normal GUI-enabled Reader build with that exact clean commit and development
mode disabled passes **16/16 CTests**, including the actual comparison/history
panels and shared canvas input. Optional CPU captures use the rebuilt library.
Reader and its installer were not launched. Public updates stay disabled;
the commit is local, with no push or credential added. Linux/macOS and interactive
Reader desktop acceptance remain unverified. The independent Python CyUI renderer
is outside this native C++ change.

## Public beta v0.1.1 — 2026-11-03

The Windows x64/MSVC Release build passes **16/16 CTests** at version 0.1.1
with CYCODE_READER_PUBLIC_UPDATES=ON and development CyUI mode disabled. The
normal dependency resolver uses the clean exact source pin; CyUI commit
a228501d9418550ce68d2d67b70cebbb8fa3ee2a is now available on public CyUI main.
The versioned release notes disclose the remaining desktop/clean-machine,
installation/uninstallation and online update acceptance work. The beta is a
GitHub prerelease and is intentionally ignored by the stable update channel.

The release workflow YAML and its publication Python block pass local syntax
validation. The workflow requires matching numeric tag/CMake versions, a boolean
prerelease profile and versioned notes. Tagged public builds reconstruct and test
the packages on Windows/MSVC before uploading the installer, portable ZIP and
SHA256SUMS.txt. Reader and its installer were not launched during preparation.


## 0.1.8 native CyMCPSDK migration — local acceptance, 2026-11-20

This migration's supplied integration request explicitly asked to compile, launch
and test the application locally without GitHub workflows. The following synthetic
local execution was performed under that request. No Actions workflow was enabled,
run or edited; antivirus settings and quarantined files were not changed.

- Native Core lock/cache: `7d0a468a490733c920694b3c41dc980f50c7cfea`, source API 1.
  Reader selects the lightweight Documents/TextSession/TextBridge/Process/Snippets/
  PagedText components, with one native document owner, rather than the full Engine.
- CyUI: `6ef01cfcdb197f3a89d64618ce5ef8818c704728`, clean local checkout.
  One ImGui/TextEditor backend remains; upstream CyUI/SDK sources were not edited.
- CyMCPSDK: local 0.7.1 sources based on
  `791d4d7d7680213b282ec8529d248a10f8494d77`, including the owner's reviewed local
  changes. The exact frozen input digest is
  `1eae447381a54570771858be32421deea6cc993b472d9c6bafb5722fb8fe0969`.
  `cymcp-source.lock.json` records each file hash; this preparation snapshot preceded the published SDK revision used for release.
- Console modules: Core, Platform, Http, MCP. GUI additionally links AI and ChatUI.
  Local inference-engine management, SDK examples/tests/benchmarks and standalone
  ChatApp are disabled. Reader application tests use their separate opt-in build.
- Windows x64 / MSVC 19.40 Release builds succeeded. Linux/macOS migration builds,
  physical desktop interaction and real provider accounts remain unverified.

Executed builds and acceptance:

```powershell
python -B scripts/build.py --build-dir runtime/build-cymcp-vs --cyui $env:CYUI_DIR --public-updates
python -B scripts/build.py --core-only --run-tests --build-dir runtime/tests-cymcp-headless-vs --public-updates
python -B tests/test_cymcp.py runtime/build-cymcp-vs/Release/cycodereader_cli.exe
python -B tests/test_chat_gui.py runtime/build-cymcp-vs/Release/CyCodeReader.exe runtime/cymcp-acceptance
python -B scripts/package_windows.py --build runtime/build-cymcp-vs --output runtime/cymcp-dist --require-public-updates
```

Nine native CTests passed: Git plugin, distribution fixture generation, native
updater/distribution guards, documents, Core text session, original native bridge,
CyMCPSDK acceptance, queued-mutation cancellation and snippets. A queued mutation was cancelled while waiting for the real native document lock; its text/revision stayed unchanged and its cancelled receipt persisted. Direct modern MCP 2026 stdio subscriptions delivered resource-change notifications, and cancellation freed a subscription slot for reuse.

The final production CLI acceptance also passed
seven scenario groups: discovery/help/schema/error exit codes; native revision,
save-as, dirty-close and disk guards; same-instance HTTP/CLI/MCP rights including
forged-principal refusal; complete UTF-8 chunk recovery from disk with owner/TTL
checks and no mutation replay; resource invalidation and metadata-only metrics;
quota refusal before mutation and interrupted receipt recovery; original raw bridge,
`--desktop-service`, Python forwarding and read-only legacy SQLite ownership import.
A competing profile cannot replace/remove another instance's private descriptor.

The real hidden SDL/OpenGL application and CyMCP::ChatUI passed a loopback provider
fixture, with 13 actual generation requests. Assertions covered an assistant tool
editing the real unsaved GUI buffer, actual editor selection/Undo/Redo, external MCP
read/edit/refusal on that GUI, streamed partial text and cancellation, restored full
private history, reduced API context preserving the system/current/tool groups,
explicit text attachment delivery, real model-catalogue refresh, provider errors,
and an explicitly allowlisted native remote MCP tool plus its permission failure.
The source file stayed unchanged on disk. All SDL windows remained hidden. This
uses synthetic services and data, not a live commercial provider or user document.

The portable ZIP and Inno Setup installer were built locally. The final ZIP has
84 managed files. It was independently extracted into a verified temporary child
of runtime/cymcp-acceptance; its CLI and GUI/native service actually launched there.
The companion is in `app/`, with its own MSVC runtime DLLs, so older update path
validators accept it and it can run without relying on the parent's DLL search path.
The optional standard-library legacy importer also ships there. No Python runtime,
SDK wheel, CyToolsCore component or retired Python MCP notice is in the package.
The compiled installer was not installed over the user's installation.

Command actually tested from the extracted distribution:

```powershell
.\app\cycodereader_cli.exe --data-dir cli-profile invoke automation_status --json '{}'
```

It returned valid JSON, exit code 0, SDK 0.7.1 and the exact source digest above.
The same executable supports `list`, `describe NAME`, `invoke NAME --json-file FILE`,
`jsonl`, `serve`, `mcp`, `--connect DESCRIPTOR --access read|edit`, and original bridge
launch options. See [MCP](MCP.md) for transport/authentication, all 30 GUI / 22 headless
operations, the 21-operation legacy bridge profile, permissions, modules, independent
optimization switches, cancellation and durable result recovery.

Final artifacts and SHA-256:

- CyCodeReader-0.1.8-windows-x64-portable.zip:
  `89fb3c20f95e6486675a89f0dad715d294be9612b2895e3cd7b2dd1190d7858c`
- CyCodeReader-0.1.8-windows-x64-setup.exe:
  `20db13fcda81517fb4bc1f9a7a6e73d83213c482da875c143bf598d0ab0b8e91`

The bilingual CyDoc export passed: 122 localized pages, 816 routes, 30 operation
contracts per locale and complete translations. Source syntax/data checks and
`git diff --check` passed. Current source/build/config/package integration has no
CyToolsCore import/dependency; historical validation and release notes retain their
original component/version names. The 0.1.8 publication updates README, release notes and showcase download metadata together.

Limits: paged automation remains GUI-only; HTTP is authenticated loopback JSON
request/response without SSE in this host. Direct stdio MCP supports the SDK's
change subscriptions, while the GUI proxy uses refresh/TTL and exposes tools;
remote notifications are not subscribed by this adapter. Native plugin callbacks
remain trusted/cooperative. Provider fields edited in the panel are session settings;
use settings.json for persistence. The release pins published SDK revision b0eea5e, whose source inputs exactly match the validated preparation snapshot.
The preceding acceptance was performed before the separately authorized commit, push and release publication.


### Published-source release build

The release build pins the published SDK commit
`b0eea5e9b35ae6cea660843e9c03bf25554f7944`. Its source content matches the
preparation snapshot above; UTF-8 source text is normalized to LF before freezing.
The canonical digest is
`011a6c230dafb8e89aa6d7ff3a7cefea42c6995656dde28f96702e93d8f1f1c8`.
A clean GitHub dependency resolution verified all 58 selected SDK inputs.

The final Windows Release executables were rebuilt from this source pin and the
updated 122-page bilingual manual, with application/SDK tests disabled in the
production build and public updates enabled. The earlier synthetic acceptance
remains the runtime evidence; no native application or installer was relaunched
during this publication pass. Portable contents, compiled SDK provenance,
checksums and the installer compiler staging manifest were checked. The installer
container was not independently unpacked or installed. The local showcase build
passed its EN/FR and resource checks. GitHub Pages deployment is separate from
source and binary publication.


## Local Free access profiles — 2026-11-20 (development source)

The owner explicitly requested local MCP/CLI/chat execution for this update,
superseding the earlier suspension for these scoped acceptance runs. Windows x64
Release builds use Core `b902736b0edb9a76365a47778af8a223d50e5b83` (source API 1),
unchanged CyUI `6ef01cfcdb197f3a89d64618ce5ef8818c704728`, and CyMCPSDK 0.7.2
`e562c731a146d599e3404718ea8414bb5b96b66d`, which includes `34d4bca`.
The SDK was compiled from the clean local sibling checkout through the frozen
UTF-8/LF input manifest, digest
`d859aec2c5469481cadc44fb2629b90918b33bb868db20d0f54dbace75ba7b2d`.
No SDK/CyUI source was edited. GUI and console share the native registry and
ordinary-document owner; no full Core Engine or second editor was introduced.

The production build keeps BUILD_TESTING and SDK tests/examples/benchmarks off.
These separately invoked application acceptance scripts passed on the final
compiled binaries:

```powershell
python -B scripts/build.py --build-dir runtime/build-cymcp-vs --cyui ../CyImgui_Interface --public-updates
python -B tests/test_access_profiles.py runtime/build-cymcp-vs/Release/CyCodeReader.exe runtime/free-access-acceptance
python -B tests/test_cymcp.py runtime/build-cymcp-vs/Release/cycodereader_cli.exe
python -B tests/test_chat_gui.py runtime/build-cymcp-vs/Release/CyCodeReader.exe runtime/free-chat-acceptance
```

Seven configuration cases verify the Free default, both configuration key forms,
the Protected alias, explicit choices and rejection of unknown, mistyped or
conflicting profiles. Four real SDL/OpenGL Reader instances, all hidden and using
synthetic private documents, verify Free, Local controlled, Token only and
Protected. Free reads and modifies the real GUI buffer over MCP without a token
or an operation approval. The CLI also connects and discovers all 30 GUI tools
using the address alone. Invalid arguments and stale revisions still fail.
Local controlled permits anonymous reads and refuses mutations, including forged
JSON principals. Token only and Protected reject missing/invalid tokens with
HTTP 401; Protected separates read/edit rights, while Token only permits edits
with either valid credential. Original files remain unchanged because no save is
requested. Existing configuration bytes and unrelated provider choices remain
unchanged; descriptors are removed on normal exit.

All seven CLI regression groups passed: help/discovery/errors; live revision,
save-as/dirty-close/disk guards and durable receipts; HTTP/MCP ownership, private
UTF-8 chunks, TTL and metadata-only metrics; full stdio discovery; quota and
interrupted-receipt recovery; original raw/desktop-service/Python forwarding;
read-only legacy SQLite import. The final chat acceptance runs under Free with
15 requests to a synthetic loopback provider. Eight scenario groups cover actual
editor selection/Undo/Redo, chat read-only denial, an assistant edit of the real
unsaved buffer, streaming/cancellation, restored private history, explicitly
allowlisted remote tools and remote denial, bounded API context, and provider
errors. Attachment delivery and actual model catalogue refresh also passed.

Source checks parse 39 Python and 18 JSON files. The bilingual manual builds
122 pages and 818 validated routes; offline DOM checks pass. No GitHub workflow
was launched or changed. This is a local development update, with no new tag,
release, installer or online documentation deployment. Commercial provider
accounts, visible desktop interaction, installation and Linux/macOS execution
were not tested. Earlier release evidence above retains its original revisions.


## 0.1.9 publication build — 2026-11-20

Version 0.1.9 packages the Free access-profile implementation validated above,
with the same Core, CyUI, SDK revision and source digest. Production Windows x64
Release binaries are rebuilt with public updates enabled and BUILD_TESTING=OFF.
The version/catalogue metadata, bilingual README, release notes, manual and
showcase destinations move to 0.1.9 together. Previous French release notes are
retained at Docs/Releases/v0.1.8.fr.md.

The earlier four-profile GUI, seven CLI scenario groups and eight chat scenario
groups remain the runtime evidence for this implementation. This publication
does not relaunch the application, native tests or installer. Source/data checks,
the complete 122-page bilingual manual (822 routes) and offline DOM checks pass. Portable
inventory, native SDK provenance, bundled documentation, checksums and the Inno
compiler staging manifest are verified before publishing the packages. Installer
metadata is inspected; its inner payload is not independently unpacked and the
installer is not executed. Linux/macOS and interactive installation/update remain
unverified. No workflow is changed, enabled or dispatched; GitHub Pages deployment
is separate from this source and binary publication.


## Zig/ZON integration in working sources — 2026-11-20

Reader pins published CyUI `e8ccec0a96ed820fc46e86059e010efafcef687e`. The clean
Reader-owned cache was checked for the Zig/ZON enum/catalogue entries, shared
style mappings and actual LexZig implementation included by CMake's lexer glob.
The earlier 6ef01cf pin does not contain this implementation. The developer CyUI
checkout and Core/SDK locks are unchanged. No keyword/lexer copy is added to Reader.

The ordinary CodeEditor, open-document search preview, file/tab/saved and history
comparisons share the selected mode. Manual syntax IDs persist separately from
Automatic; unavailable plugin IDs and unrelated preferences survive. File-dialog
filters include Zig/ZON and catalogue extensions while All files stays the default.
Paged rendering reuses bounded contextual lexical snapshots and clips/validates
fragment-local UTF-8 spans. Its existing 32 MiB syntax budget remains; larger
sources display plain text without a complete coloring read. Code and document
ownership, native revisions and Undo are unchanged.

Windows x64 MSVC Release production compilation succeeds with BUILD_TESTING,
CYUI_BUILD_TESTS and SDK tests OFF, using the default exact Reader cache rather
than a development override. Nine non-native Python dependency-policy checks
pass (four CyUI, five existing Core checks). Source syntax/data validation parses
40 Python and 18 JSON files. MSVC /Zs accepts five fixtures without linking or
executing them: new SyntaxModes, existing paged_text_editor_tests,
EditorIntegration, Comparison and Experience. Prepared cases cover Zig/ZON
filename detection, selected languages on CodeDocument/editor/diff, plugin
precedence/removal, restored manual/automatic/absent-plugin modes, editing/Save As,
Unicode spans, preserved selection/text/Undo and existing paged workflows.
These assertions are prepared acceptance cases, not runtime evidence.

The complete EN/FR manual builds 122 localized pages and 828 routes; offline DOM
checks pass. Existing translations are byte-value identical after generation,
with only four intended labels added. Examples include Zig, build.zig and ZON
with Unicode. No application, helper, native test executable or installer is run
under the current antivirus suspension. GUI opening/dialog, scrolling/DPI/theme,
actual edits/Undo, restart restoration and runtime page/lexer acceptance remain
unexecuted. Linux/macOS and ZLS/compiler/debugger/semantic services are not
validated or added. No workflow, commit, push, release or deployment is performed.
The public 0.1.9 binaries predate this working-source update.


## 0.1.10 publication build — 2026-11-20

Version 0.1.10 publishes the Zig/ZON integration described above, at the same
verified CyUI e8ccec0 source pin and unchanged Core/SDK pins. README and release
notes are complete in EN/FR; the manual and showcase metadata advance together.
The original French 0.1.9 notes are retained at Docs/Releases/v0.1.9.fr.md.

Windows x64 production Release is rebuilt with public updates enabled and
BUILD_TESTING/CyUI/SDK tests OFF. The nine non-native dependency checks and five
MSVC /Zs fixtures remain the implementation evidence; no native application or
test is launched during publication. Source/data checks, the complete 122-page bilingual manual (832 routes), offline
DOM checks, package inventory, compiled dependency provenance and SHA-256 checks
pass locally. The 84-file portable package matches the final build and manual;
its executable includes the shared Zig/ZON implementation. The ZIP is inspected/extracted. Installer metadata and
its shared compiler staging manifest are checked; its inner payload is not
independently unpacked and it is not installed/executed. Native/desktop/runtime
and Linux/macOS acceptance remain unverified under the current restrictions.
No workflow is changed or launched. GitHub Pages deployment remains separate
from source and binary publication.


## CyInstaller source integration preparation — 2026-11-27

Reader working sources advance to 0.1.11 and use the standalone CyInstaller
0.1.0/protocol 1 source at a74e1b751e895cb60b6755e21f2bd387b040e91e. That
revision is verified against official main. The resolver archives committed source
without changing the upstream developer checkout and verifies the resulting cache.
Reader's CyUI, Core and SDK locks are unchanged. CyInstaller builds separately;
no engine/UI dependency is introduced into CyCodeCore or Reader's native services.

The single adapter replaces the previous GitHub HTTP/ZIP/native-helper flow.
It validates local identity and the engine's receipt/root, runs startup/confirm,
translates the old automatic-check preference once and retains unavailable/unknown
Reader preferences. Manual and interval-controlled checks remain distinct, as do
errors, offline/cache replies and update availability. The independent engine UI
receives the real parent PID and normal SDL closure retains document save guards.
The application consumes --cy-updated-from. Initial migration uses a trusted
manual offline setup in a separate empty directory, retaining existing installed
data paths. No automatic legacy uninstall/data merge is configured.

Windows x64 Release production builds pass for Reader and the separate engine/UI.
BUILD_TESTING, CyUI/SDK tests and CYI_BUILD_TESTS remain OFF. Six non-native Python
packaging/trust/storage checks and three existing distribution-policy checks pass.
MSVC /Zs accepts the migrated Distribution and UpdatesUI fixtures without linking
or executing native test executables. Those fixtures prepare protocol/result,
registration, Unicode/argument quoting and dirty-document close cases; they are
not runtime acceptance evidence. Source syntax/data checks pass for 42 Python
and 20 JSON files. Existing translations retain their original values, with 15
new labels. The 122-page EN/FR manual and all 838 routes pass integrity and DOM
checks without opening a browser or native application.

Local --prepare-only staging succeeds with 92 payload files, including the main
executable, native CLI, MSVC runtimes, plugin, notices, font and complete manual.
Staged executables match the production build and offline documentation matches
its generated output. The manually extractable portable ZIP has portable.flag;
the setup input has installed.flag. Neither fabricates _cyinstall/metadata nor
ships CyCodeReaderUpdater.exe, user data or dependency caches. No setup is built
or installed: the permanent publisher key is not configured and the owner selected
preparation of generation only. The external keygen command and release inputs
are prepared without executing CyInstaller. The source manifest is intentionally
not production-valid until its real public key is configured.

Fresh install, occupied-target refusal, real data restoration, two successive
signed releases, online/offline integrity failures, Update/Later/cancelled closure,
startup confirmation, code-103 recovery, rollback and uninstall remain unexecuted
under the native-execution suspension. Actual CLI/chat/GUI operation, Linux/macOS
and machine scope are not established by these compiler/data checks. No native
application, generated CLI/engine, installer or native test is run. No workflow,
commit, push, tag, release or deployment is performed; public binaries stay 0.1.10.
