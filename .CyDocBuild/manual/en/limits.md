---
id: limits
title: Capabilities and limits
description: Understand size, search, plugin and project boundaries.
section: Help and reference
order: 310
parent: troubleshooting
revision: 4
kind: guide
previous: troubleshooting#troubleshooting
next:
---

## Scope {#limits}

Reader is a code/text editor, not the complete CyCode IDE. It has no project build system, language servers, semantic refactoring, debugger or recursive folder search. Ordinary files are limited to 4 MiB; large UTF-8 files use the [paged profile](doc:paged-text#limits), with its own budgets and capabilities. Search is literal, with ASCII-only case folding; regex is absent. Crash recovery and complete session/Undo restoration are not supplied. Native plugins are trusted in-process code with no hot unload or sandbox.

## Languages {#translations}

This manual is complete in English and French. API identifiers, literal filenames and code retain their technical spelling. Existing screenshots show sample documents in an English interface; their explanations are translated.

## Reader {#reader}

The whole manual works locally without a web server, CDN or connection. Ctrl+K searches it. Six reader themes are available independently of the app's theme. Images enlarge inside the window and Escape reduces them. Browser storage governs bookmarks, notes and reading positions. External licence/repository links are optional online destinations.
