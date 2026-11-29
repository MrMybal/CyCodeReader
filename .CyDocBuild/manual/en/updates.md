---
id: updates
title: Install and update
description: Choose an edition, migrate safely and use managed updates.
section: Help and reference
order: 320
parent: troubleshooting
revision: 11
kind: guide
previous: troubleshooting#connections
next:
---

## Editions {#updates}

Version **0.1.11** provides Windows 10/11 x64 installers and Linux x64 packages for Ubuntu 24.04 / glibc 2.39. Linux offers an offline `.run` and a `.deb` installed from the verified local file by APT; no publisher APT repository is added. Both systems require OpenGL 3.3 for the editor. macOS has no published package.

Extract the complete portable ZIP into a writable folder and keep `portable.flag`; settings remain in `data/reader` and native assistant data in `data/automation`. Keep `_cyinstall/` and the complete `data/` with the program when moving it. Each portable uses its own engine and updates in place, even after relocation. Download the user **`-portable.zip`**; the published **`-portable-payload.zip`** is for the updater. Keep an independent data backup. Do not mix portable and installed directories.

## Choose an installation folder {#install-location}

The proposed folder is **CyCodeReader**: `%LOCALAPPDATA%/Programs/CyCodeReader` on Windows and `~/.local/opt/CyCodeReader` for a Linux user `.run` installation. The installer keeps the existing parent-folder convention and lets you choose another destination with **Browse**, subject to write permissions; Program Files is not required. Shortcuts and the uninstall entry use **CyCodeReader**.

Installed Windows settings remain in `%LOCALAPPDATA%/CyCodeReader/reader` and native assistant profiles/jobs in the adjacent `automation` directory. Linux user data remains under `$XDG_DATA_HOME/CyCodeReader` or `~/.local/share/CyCodeReader`. The `.deb` keeps its system package layout and per-user XDG data; use `.run` when you need to choose an installation folder. Documents stay at their own locations. The packages contain the native CLI, chat and offline help; Python is not needed. Configure a provider for chat.

**Linux first installation.** Download the selected package and `SHA256SUMS.txt`
from the same release. In the download directory, check the downloaded files:

```sh
sha256sum --check --ignore-missing SHA256SUMS.txt
```

For the user `.run` installer, make the file executable and open it:

```sh
chmod +x CyCodeReader-0.1.11-linux-x64-setup.run
./CyCodeReader-0.1.11-linux-x64-setup.run
```

For the system package, APT installs the verified local file and its system
library dependencies; this requires administrator authorization:

```sh
sudo apt install ./CyCodeReader-0.1.11-linux-x64.deb
```

For a portable, extract the complete ZIP with a tool that preserves executable
permissions, then run `./CyCodeReader` from its extracted directory.

## Move to the CyInstaller edition {#migrate}

Close Reader, console/MCP clients and old update dialogs. Back up installed configuration/data outside the program folder and verify that it can be restored. For a portable copy, keep an independent backup of its complete `data` and custom plugins.

A fresh installation refuses an occupied destination **before** legacy migration actions. If the normal CyCodeReader folder contains a legacy edition, use that edition’s verified uninstaller first, preserving shared data, then confirm the folder is available. Do not delete unidentified user files or invent a suffixed folder to bypass this check. The historical Windows Inno uninstaller belongs to its registered legacy installation; do not guess silent arguments. Keep the verified previous installer and backup for recovery.

Download the **offline setup** from the official release and compare its SHA-256 with `SHA256SUMS.txt`. Install into the available canonical folder, or another location you explicitly choose. Verify Reader, configuration and documents before discarding the independent backup. Restore missing profile folders only after every writer has stopped; do not overwrite an existing profile or merge job stores automatically.

## Already installed in a suffixed folder {#existing-installs}

The first 0.1.11 packages proposed `CyCodeReader-CyInstaller`. Correcting the default does **not** move these installations. They can remain there; later managed updates use the recorded installation root, not the new default. A same-version packaging correction is not a new application update. Do not rename installed folders in Explorer or edit receipts/registry paths. Portable copies retain their separate supported whole-folder move behavior.

To return an installed copy to the canonical folder: close all writers, back up its actual configuration/data outside both program folders, record the selected update settings and scope/trust policy, then run **that copy’s** `_cyinstall/cyinstall.exe --yes uninstall` on Windows or `_cyinstall/cyinstall --yes uninstall` on Linux. Do not purge or reset user data. Confirm that the canonical destination is available, install the corrected offline package with the same scope and trust policy, and check the preserved profile. Reapply recorded update preferences through CyInstaller’s supported configuration commands if needed. Keep the backup until this is verified. An Ed25519/root-policy installation must retain its signing policy; this procedure does not authorize a downgrade to GitHub mode.

## Managed updates {#cyinstaller}

In a valid managed installation, open **Updates → Check for updates** for an immediate check, or enable **Check for updates at startup** for interval-controlled background checks. The first managed startup preserves the old Reader startup-check choice. Later starts use the engine's saved setting. Manual checking remains explicit and does not wait for the automatic interval. Development builds may disable online checks.

Choose **Open CyInstaller** to view release notes and update choices. CyInstaller handles channel/version selection, downloads, installation, relaunch and rollback. This distribution explicitly uses **GitHub mode**: the configured public repository, HTTPS and SHA-256 hashes. It does not provide an Ed25519 or Authenticode signature and contains no signing key. A hash from the same release detects damaged files; it does not establish trust independently of the publisher’s GitHub account. Opening its window keeps Reader running. Choose **Later** to continue working. If you accept an update, Reader receives a normal close request: save/discard prompts remain active and cancelling closure preserves unsaved work. Finish or cancel a running paged operation before closing; do not force the process to end.

A cached/offline result is labelled as such. A failed check is an error, not confirmation that the application is current. An incomplete managed installation requires its trusted setup/repair; copying an engine into a folder does not register it. No private GitHub token is requested and there is no fallback to the previous Reader updater. Linux `.run` and portable editions use their local engine. For a `.deb`, CyInstaller verifies the GitHub package before APT installs the local file and may request system authorization. Do not run the editor as root.

## Startup recovery {#startup-recovery}

After a successful update, Reader confirms that initialization completed and can show the version it was updated from. If repeated launches did not confirm startup, CyInstaller can offer its recovery window to return to the previous version or keep the current one. Follow the engine's choices and keep your independent data backup. Uninstall with configuration/data preserved; projects remain at their existing paths.

## Recover from an older update launcher {#recovery}

If Reader 0.1.4 or 0.1.5 shows **Invalid update arguments**, its helper stopped before installation. Back up the data, close the old copy and follow the occupied-folder migration procedure above using the current offline setup. Do not depend on that old updater. Public editions through 0.1.10 did not establish a CyInstaller trust policy. If a custom installation already uses Ed25519 or a root authority, an ordinary update refuses a downgrade to GitHub mode: retain its policy or perform a separate manual installation and explicitly restore the backed-up data.

Configurations without an explicit MCP profile use Free; chosen profiles remain preserved. For a token and controlled read/edit permissions, select Protected and restart Reader. See [access profiles](doc:mcp#access-profiles). Zig/ZON highlighting and remembered syntax choices remain available; see [syntax modes](doc:syntax-plugins#zig-and-zon). Highlighting does not supply ZLS, compilation, debugging or semantic services.
