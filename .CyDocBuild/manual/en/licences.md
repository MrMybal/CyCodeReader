---
id: licences
title: Licences
description: Read the application and bundled dependency notices.
section: Help and reference
order: 330
parent: troubleshooting
revision: 8
kind: guide
previous: limits#limits
next:
---

## Application {#licence}

CyCodeReader’s original source, shared editor, documentation and examples use the MIT License. See the supplied LICENSE and COPYRIGHT. Retain the copyright and permission notices when redistributing this code. Its logo remains the application's branding.

## Libraries {#libraries}

CyUI and CyDoc have separate MIT licences. The documentation retains CyDoc, Marked, PrismJS and esbuild notices in DocData/licenses; the application retains its other third-party notices and licences. Each component retains its own license and copyright notice. No mesh/Three.js runtime is included in this manual.

JetBrains Mono Regular 2.304 is bundled unmodified under the SIL Open Font License 1.1. Its copyright and full notice ship in `licenses/JetBrainsMono-OFL.txt`. The font licence permits embedding and commercial distribution subject to its terms; the font retains its OFL license independently of Reader’s MIT license.


The copyright holder also licenses the original native CyCode Core code used by Reader under MIT (`licenses/CyCode-Core.txt`). The pinned source revision is unchanged. PagedText uses Monocypher 4.0.3 under BSD-2-Clause or CC0-1.0, with its full notice in `licenses/Monocypher.txt`.

CyMCPSDK 0.8.0 (Core/Platform/Http/MCP/AI/ChatUI), MD4C, cpp-httplib and PicoSHA2 are MIT components. Their notices ship in the application’s licenses directory. The SDK is built from its pinned published source revision; no Python SDK runtime is required.

## Published versions {#published-versions}

Existing release packages, including 0.1.11, retain the license notices shipped with them. The MIT source transition does not replace those binaries.
