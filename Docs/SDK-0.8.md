# SDK 0.8 configuration

Reader 0.1.12 enables embedded Code Mode and on-demand documentation by default. The shared SDK source is pinned by `cymcp-source.lock.json`; the native Core is independently pinned by `core-source.lock.json`. Both are built from source, without modifying their shared checkouts.

## Runtime settings

```json
{
  "accessProfile": "free",
  "compact": true,
  "codeMode": true,
  "codeModeWorkers": 1,
  "documentation": {"enabled": true},
  "resources": true,
  "diskResults": true
}
```

Pass this file with `--config` in the CLI or `--automation-config` in the GUI. A compiled native-only binary defaults to Code Mode off; an explicit true fails with Unsupported. Set false at runtime to select the five-tool ToolGateway. A full direct catalogue remains available with `--full-tools`. The Free/Local controlled/Token only/Protected choices and independent chat editing permission are unchanged.

Code Mode workers default to one. Values from one to eight opt into concurrent native handlers; the live Core and GUI dispatch still serialize their own state. Resource limits, durable-receipt reservations and cooperative cancellation apply to every handler. Each execution has a fresh embedded VM. A failure never replays or rolls back a completed mutation.

## A useful API chain

```js
const listing = await tools.call('documents.list', {});
const summaries = [];
for (const item of listing.documents) {
  const doc = await tools.call('documents.read', {id: item.id});
  summaries.push({id: doc.id, revision: doc.revision, utf16Units: doc.text.length});
}
return summaries;
```

Submit the body as `cy_tools_execute({code, input})`. Only the returned result and completed native-call count are returned to the agent. Edits require current revisions and the existing permission; saving remains explicit. This is a JavaScript UTF-16 code-unit count, not a byte/token estimate.

## Documentation configuration

The default index advertises `reader://documentation/ai`, `reader://documentation/manual` (the complete generated CyDoc JSON data) and English/French reader links. Local resources are immutable file-backed snapshots checked when read; no document body is read at startup. `documentationDirectory` can select an explicit trusted bundle directory. Missing bundles have no built-in entries. `documentation:false` disables the index.

An optional `documentation.entries` array replaces the advertised links. Each entry has id, title and uri, plus optional kind (ai/app), format, mime_type, description, language and version. Formats are metadata labels, including cydoc, markdown, html, pdf, openapi or custom values. Only resources explicitly registered by the host report readable:true; arbitrary file/web links are not downloaded or granted filesystem/network access.

```json
{"documentation":{"enabled":true,"entries":[
  {"id":"ai","title":"AI guide","uri":"reader://documentation/ai","kind":"ai","format":"markdown"},
  {"id":"reference","title":"External reference","uri":"https://example.com/reference.pdf","kind":"app","format":"pdf"}
]}}
```

The index and its page cursors expose metadata only. Large readable documents use the SDK resource manifest/chunks. Result grep accepts literal UTF-8 search with ASCII-only case folding, 1–100 matches, 0–5 context lines and SDK cursors bound to all filters and owner. Continue the retained result; do not retry an already executed operation after ResultFilterFailed.

## Build options and platforms

`python scripts/build.py --public-updates` builds production Code Mode. Use `--no-code-mode` for a native-only build, `--curl-prefix PATH` for a local libcurl development prefix, or CMake `CYCODE_READER_CODE_MODE=OFF`. C11 and C++20 are required. QuickJS-NG is fetched at the immutable SDK pin and linked statically; no JavaScript executable, Node.js, shell, std/os or loader is available to scripts.

`--insight` / `CYCODE_READER_ENABLE_INSIGHT=ON` links the shared CyInsightLib dependency. `CYCODE_READER_TRACE_FILE` starts an explicit app-owned capture; without it no capture is opened. One session outlives services and their workers, with static scope/thread names. Scripts, arguments, URLs, credentials and result bodies are not supplied to trace records. Instrumentation is off in the default release. Do not copy private captures into releases.

Reader distributions target Windows and Linux x64; macOS desktop acceptance and an Android Reader application are not established by this change. SDK Core/CodeMode use their portable implementation, including Android support upstream, without adding UI dependencies to Core. An Android host still requires its own platform/transport build and device validation.

## Validation

`tests/test_sdk_gateway.py PATH_TO_PRODUCTION_CLI --report PRIVATE_JSON` uses synthetic profiles and real loopback MCP. `--without-code-mode` exercises a binary compiled without the interpreter. It checks discovery, categories, schema loading, lazy documentation, custom formats, grep context/pagination without replay, policy/resource ownership, Unicode, parallel HTTP/VM execution, native API chains and cancellation. Cases run concurrently with separate profiles; no visible app or provider login is launched.
