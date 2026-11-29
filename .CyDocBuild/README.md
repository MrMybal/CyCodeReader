# CyCodeReader documentation toolchain

The reader is CyDoc **0.2.0**, pinned to the official source commit
`9837f815cdaa67e3206f68e15d04f4700f040dbf` in `cydoc.lock.json`.
Read its packaged `ai/README.md`, `UPDATE.md`, `INTEGRATION.md` and `AUTHORING.md`
when updating the integration. The application version stays independent.

The human manual is authored in .CyDocBuild/manual/en and fr. The application
owns its documents, services and Undo; CyDoc supplies the offline reader only.
Generated Documentation/ contains Documentation.html, separate DocAI.md guidance,
DocData resources/notices and an official legacy index.html redirect. Distribute
that complete output, never this source workspace, internal/ or caches.

From the repository root, with Python 3.11+, Node.js 22+, npm and Git:

```text
python .CyDocBuild/build.py
python .CyDocBuild/verify.py Documentation
node .CyDocBuild/verify_dom.mjs Documentation
```

prepare.py builds the exact CyDoc Git revision in cydoc.lock.json with npm ci,
then npm pack, then installs the local archive with the committed dependency lock.
CyDoc is not installed from an npm-registry package. First preparation needs
repository/npm access; the installed cache supports offline generation. No
developer checkout or upstream source is modified.

Only image/gallery modules are selected. Static flow diagrams use CyDoc’s
accessible SVG output, text alternatives and in-window enlargement, so they need
no interactive graph module. Local screenshots and translated media
explanations illustrate actual controls; static diagrams compile to SVG. No
video, GIF, graph, mesh or Three.js runtime is needed. The stock reader provides
top search/Ctrl+K with content/language filters, nested navigation, breadcrumbs,
curated previous/next paths, tooltips, six themes and in-window enlargement/Escape.
The My space icon groups bookmarks and notes; browser storage governs those
items and reading positions. These are reader controls, not application menus.

English is the original/default. Review both full languages, matching page IDs,
explicit anchors, English revision and French sourceRevision. api.py and the
public cydoc/api-import adapter prepare the 30 operation references from
app/CyTool.json and reviewed api-fr.json translations. The native plugin ABI is
documented against src/PluginABI.h; no implementation/source-file browser is built.
Keep audit/test/migration/build notes in internal/, outside human content.

The build stages CyDoc check (which writes output) in a fresh private directory,
verifies it, then replaces only unchanged owned output. Unknown/local changes
block replacement. Optional repeated --output PATH copies support CMake/Pages.
CMake depends on CyCodeReader_documentation and copies/installs Documentation/;
the Windows packager includes that folder. CyInstaller manages
the staged application payload; Reader no longer extracts update archives. Core-only builds need no Node.
CYCODE_READER_BUILD_DOCUMENTATION=OFF is a development-only opt-out.

The scripts/ entries are compatibility shims. compose.py retains the older
documentation-only composition and its manual validator. The Pages workflow now
builds the Reader showcase through website/build.py; website/compose_pages.py
includes the unchanged CyCode export at /cycode/. The complete Reader manual is
copied under a content-versioned directory, with stable Documentation.html and
historical root-fragment entry points. No source checkout or application data
belongs in that artifact. The workflow runs the same generation/component checks
and verifies both complete readers before deploying. See website/README.md.

DOM checks disable resource/script loading and network. They check routes,
translation, search, hierarchy, themes, gallery, enlargement and reading state.
Actual file-origin rendering, touch/DPI, native F1 and platform acceptance remain
separate work; record those results privately in internal/.

## Content and route contracts

The five branches are Start here, Work with files, Configure Reader, Help and
reference, and API reference. Existing IDs, explicit anchors, aliases and media IDs
remain public addresses. The beginner path is overview → quickstart → tour →
editing → search → version-control → settings → troubleshooting. Parent IDs
control the tree independently of `previous`/`next`. API grouping is emitted by
api.py/generate_api.mjs, so rebuilding keeps that branch separate.

The first-edit and comparison tutorials use CyDoc 0.2.0 steps with translated
expected results and expandable remedies. Troubleshooting starts from symptoms.
Source/bootstrap records and compatibility baselines stay under the ignored
.cache/ workspace or internal/*-results.json; never import them as user pages.

The native F1/Shift+F1 targets and route helper are unchanged; their destinations
are verified against the generated manifest. Browser/desktop takeover is outside
this update's scope. DOM checks use resource/script loading disabled and zero
network requests; they do not establish actual file-origin rendering or native
help-button execution. No GitHub workflow or publication is part of regeneration.
