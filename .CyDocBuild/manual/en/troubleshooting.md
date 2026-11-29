---
id: troubleshooting
section: Help and reference
order: 300
revision: 2
title: Help and troubleshooting
description: Match a symptom to a check, a remedy and an expected result.
kind: guide
previous: settings#appearance
next:
---

## Choose a symptom {#troubleshooting}

Start with what you can see. Keep unsaved documents open while investigating a refused operation. If a check resolves the problem, there is no need to continue to unrelated settings.

| Symptom | Go to |
| --- | --- |
| Saving or replacing a file is refused | [Save without losing work](doc:troubleshooting#save) |
| Find shows no result or misses another file | [Check search scope](doc:troubleshooting#search) |
| Syntax, suggestions or highlighting are missing | [Check the editing profile](doc:troubleshooting#syntax) |
| A large file is refused or has fewer controls | [Check large-file limits](doc:troubleshooting#large-files) |
| Git comparison/history is unavailable | [Check Git and the plugin](doc:troubleshooting#git) |
| F1 opens nothing, or the manual is blank | [Check the offline help folder](doc:troubleshooting#help) |
| Bookmarks or notes appear to be missing | [Check manual storage](doc:troubleshooting#notes) |
| Update or connection problems | [Updates and MCP](doc:troubleshooting#connections) |

## Saving is refused {#save}

1. Read the exact error and keep the edited tab open. Check whether the file or destination is read-only, another tab owns the target, or a paged operation is still running.
2. If another program changed the disk file, inspect that version with **Compare → Compare with file…**. The saved baseline is not necessarily the current disk content. Do not reload before preserving useful unsaved work.
3. Use **Ctrl+Shift+S** to save to a new, writable filename when you need to preserve both versions. Paged Save As requires a destination that does not already exist.

**Expected result:** the new copy exists and the unsaved-change indicator clears, or you have a specific permission/conflict message to resolve. Save is explicit; comparison and Undo do not write a file. See [edit and save](doc:editing#documents) and [encoding](doc:encoding#convert).

## Search misses text {#search}

Click the code editor before Ctrl+F; in a filtered panel, the shortcut may focus that panel’s filter. Verify the query, case/whole-word options and selection-only scope. Search is literal, with ASCII-only case folding; a regex expression is not interpreted as a pattern.

For another open tab, use **Ctrl+Shift+F**. This includes unsaved buffers but does not recursively search unopened folders. If a document changed after a result was collected, refresh the query. Paged results navigate to the source without a full-text preview.

**Expected result:** the matching source occurrence is selected and query marks are visible. Selecting a complete identifier shows its exact occurrences independently of Find. See [search](doc:search#find) and [panel filters](doc:filtering#filters).

## Colours or suggestions are missing {#syntax}

Check the effective mode in the status bar. Choose **Syntax → Automatic** to use file/plugin associations, or explicitly choose the language. Plain text disables code colouring. An unavailable saved plugin mode keeps its preference and falls back to plain text; restore the matching plugin or choose another mode.

Ordinary documents offer repeated-word/keyword suggestions, also opened with Ctrl+Space. Paged files do not offer completion, folding or the minimap. Colouring does not provide project member completion, ZLS, a compiler or debugger.

**Expected result:** the selected mode is shown and the supported view changes colour without modifying text or Undo. See [syntax](doc:languages#syntax), [Zig/ZON and manual modes](doc:syntax-plugins#zig-and-zon) and [paged limits](doc:paged-text#limits).

## A large file is refused or looks different {#large-files}

Files above 4 MiB use Paged UTF-8. Wait for import/indexing to finish. Binary data, invalid UTF-8 and large UTF-16/Windows-1252 files are refused; the source is not converted. If conversion is needed, first preserve the original and prepare a separate valid UTF-8 copy with an appropriate tool.

Above the 32 MiB contextual syntax budget, plain text is expected. Paged search/clipboard/Save As have their own limits; do not interpret missing minimap, completion or Replace all as a theme problem. Save streams the full document, including pages not currently visible.

**Expected result:** a supported file opens with progress completed, or a specific format/budget refusal is identified. See [large UTF-8 files](doc:paged-text#paged).

## Git history is unavailable {#git}

Check that Git is installed in PATH, the bundled Git file comparisons plugin is enabled, and the saved file belongs to a local repository. An untracked file has no committed history to show. Reader provides read-only history/comparisons; it does not stage, commit, push or pull.

**Expected result:** a tracked file shows its available local revisions, or you receive an explicit missing-Git/repository/content message. Comparing two ordinary tabs still works without Git; see [comparison exercise](doc:version-control#compare-practice).

## The offline manual does not open {#help}

Open `Documentation/Documentation.html` from the complete extracted application package. Keep `DocData/` beside that file; copying only the HTML is insufficient. No local server, npm or Node.js is needed for reading. If manual opening works but F1 fails, keep the exact help error and the command you used.

Use the navigation tree or header search if an old bookmark points to the wrong topic. Switch the language while keeping the same topic. Images and diagrams enlarge inside the window and close with Escape.

**Expected result:** the application name, topic and navigation appear without a server. If one resource is missing, restore the complete help folder from the matching application package.

## Notes or bookmarks are missing {#notes}

Open **My space** in the manual header. Check that you are using the same manual location and browser or embedded reader. Private browsing, cleared browser storage and file-origin restrictions can affect persistence. These notes are separate from files edited in Reader; they are not an application backup. Export important bookmarks and notes from My space.

**Expected result:** saved items are visible in their original reader, or you can identify the browser/storage change. The manual does not promise cross-browser or account synchronization.

## Update or MCP connection problems {#connections}

For an update refusal or the older **Invalid update arguments** message, follow [installation and recovery](doc:updates#recovery). A portable/development copy is not a registered CyInstaller installation; see [migration](doc:updates#migrate). Do not substitute the old updater for a missing engine.

For MCP, check the copied address, whether Reader is running and the selected [access profile](doc:mcp#access-profiles). Free connects by address without a token; Protected requires one. Chat provider configuration and **Allow document edits** are separate. Keep credentials out of screenshots or reports.

**Expected result:** the matching installation/profile issue is identified. Preserve useful document changes before restarting an application or service.
