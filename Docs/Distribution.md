<a id="windows-distribution-and-cyinstaller"></a>

# Distribution and CyInstaller

CyCodeReader **0.1.11** uses the official CyInstaller **0.1.0** release at
`410d520f2f7298f61f8046b27d1e7ce0f338a37a`. The permanent application ID remains
`mrmybal.cycodereader`. Source and tool hashes are pinned in
[cyinstaller-source.lock.json](../cyinstaller-source.lock.json).

## Ownership and installed layout

`src/CyInstallerAdapter.*` is the only update-process adapter. It executes the
current copy's `_cyinstall/cyinstall[.exe]` and `cyinstall-ui[.exe]`, with bounded
output, cancellation, argv and checked final protocol results. Startup validates
the receipt's app ID and installation root before `startup`/`confirm`. Errors and
cached results are displayed distinctly. Opening the update window keeps Reader
running; accepting an update uses normal close/save/discard/cancel handling.
CyInstaller handles replacement, relaunch with `--cy-updated-from` and rollback.
Full document/Undo session restoration is not implemented; save drafts before
updating and reopen files as necessary.

Windows user installation defaults to
`%LOCALAPPDATA%/Programs/CyCodeReader-CyInstaller`, leaving preferences at
`%LOCALAPPDATA%/CyCodeReader/reader` and native assistant data in the adjacent
`automation` directory. The first setup refuses a nonempty destination. Linux
user installation defaults to `~/.local/opt/CyCodeReader-CyInstaller`; installed
data uses `$XDG_DATA_HOME/CyCodeReader` or `~/.local/share/CyCodeReader`. Debian
installation uses the engine's system package layout. Do not run the editor as root.

Portable copies keep their existing layout: `data/reader`, `data/automation`,
`data/updates`, `data/reports`. The manifest preserves the complete `data/` tree.
Engine-generated portable metadata stores relative paths and `install_dir: "."`.
Reader checks those paths, UTF-8 locations and containment, including symlinks.
Move the whole directory, including `_cyinstall/`, `portable.flag` and `data/`.
A different working directory does not select a different installation.

<a id="reproducible-local-tools-and-unsigned-preparation"></a>
## Reproducible local tools and packaging

Download the exact official engine archives specified by the lock. Compare their
SHA-256 against the lock and official release checksums **before executing** them.
Extract each archive into an isolated platform directory. Keep a private
`engine-receipt.json` with `revision` and `binaries` (both filenames and SHA-256).
The packagers reject incomplete/mismatching receipts. Downloaded tools, receipts,
private reports and test data stay under ignored `runtime/`, outside Git/payloads.
`scripts/build_cyinstaller.py` remains an optional source-locked tool build;
release packaging below uses the verified official release binaries.

```sh
python -B scripts/build.py --build-dir runtime/build-cyinstaller-vs --public-updates
python -B scripts/package_windows.py --build runtime/build-cyinstaller-vs --engine runtime/tools/cyinstaller-410d520/win-x64 --output runtime/releases/0.1.11-win
# In the existing Linux/WSL source/build environment:
python3 -B scripts/package_linux.py --build runtime/build-linux --engine /path/to/verified/linux-x64 --output /path/to/empty/linux-release
```

Production builds keep tests OFF. Under WSL, build and package on the native Linux
filesystem to preserve Unix permissions, then copy the finished assets. Linux
uses Release/Ninja, pinned dependencies,
and may use `CYCODE_READER_PREBUILT_DOCUMENTATION` for a verified, complete offline
manual generated from the same source version. Build paths are remapped. Windows
packages include app-local MSVC runtimes; Linux requires Ubuntu 24.04 x64 / glibc
2.39, libcurl, the system certificate store and X11/OpenGL libraries. Graphical rendering requires OpenGL 3.3.

CyInstaller `release --portable-app-dir` creates both user portable ZIP and updater
portable payload; do not replace either with a manually assembled receipt. The
complete release publishes offline/web Windows setup, Linux `.run`/`.deb`, ordinary
payload ZIPs, user portable ZIPs, portable payloads, engine ZIPs, `cyinstaller.json`,
`update.json` and `SHA256SUMS.txt`. Merge platform artifacts and use
`cyinstall release-manifest` to regenerate the common update metadata, then hash
the complete asset set. There is no publisher APT repository.

<a id="initial-publisher-trust-and-signed-releases"></a>
## Explicit GitHub trust

The manifest contains exactly `"signing": {"mode": "github"}`. No publisher key,
`--key`, detached signature or signing workflow is used. GitHub mode trusts the
configured public repository over HTTPS and validates SHA-256. Hashes detect
corruption but are not an independent cryptographic publisher signature. The
application has no embedded GitHub token and does not change repository visibility.
Anonymous network updates require anonymously accessible release assets.

For subsequent releases use `--previous <previous update.json>` when retaining
update history. Public Reader releases through 0.1.10 used the legacy updater,
without CyInstaller trust state. A custom Ed25519/root-policy installation still
refuses a normal downgrade to GitHub mode. Retain its signing policy or migrate
manually into a different installation; never edit installed policy to bypass it.

## First migration and recovery

Close Reader and all console/MCP writers. Back up installed data or the complete
portable `data/` outside both program directories. Install the trusted current
offline setup into a **separate empty folder**. Verify the application and data
before separately removing the legacy program; preserve shared configuration.
Restore portable profiles only into absent corresponding destination folders;
never merge job stores or overwrite an active profile automatically. Projects
stay at their original locations. The old `Invalid update arguments` failure
can be bypassed by this direct manual migration.

The owner explicitly requested isolated local installer/update acceptance for
this release; this does not lift the repository's general native-execution or
antivirus restrictions. Record actual build/runtime checks in Validation.md.
GitHub Actions remains manually disabled. No workflow is dispatched for releases.

## Français

La **0.1.11** utilise CyInstaller **0.1.0**, révision `410d520`, et conserve
`mrmybal.cycodereader`. Le mode explicite **GitHub** utilise dépôt public, HTTPS et
SHA-256, sans clé ni signature Ed25519/Authenticode. Les outils téléchargés sont
vérifiés avant exécution ; aucun jeton n’est livré. Les installations ayant déjà
adopté Ed25519/une autorité racine refusent une mise à jour ordinaire vers GitHub.

Windows propose les setups hors ligne/web ; Linux x64 Ubuntu 24.04 propose `.run`
et `.deb`, sans dépôt APT éditeur. Les deux systèmes ont un ZIP portable complet.
Déplacez ensemble programme, `_cyinstall/`, `portable.flag` et `data/`. Chaque copie
utilise son moteur local et préserve tout `data/`. Le ZIP `-portable-payload` sert
au moteur ; le ZIP `-portable` sert à l’utilisateur. Publiez les deux avec les
payloads installés, moteurs, manifeste, `update.json` et `SHA256SUMS.txt` communs.

La migration initiale nécessite une sauvegarde hors des dossiers programmes et un
setup dans **un autre dossier vide**. Les réglages Windows restent dans
`%LOCALAPPDATA%/CyCodeReader`; les données Linux utilisent `$XDG_DATA_HOME` ou
`~/.local/share/CyCodeReader`. Ne fusionnez pas les tâches de plusieurs profils.
L’application conserve l’enregistrement et l’annulation avant fermeture ; le
moteur assure relance, confirmation et retour arrière. La restauration complète
des onglets/Annuler n’est pas fournie : enregistrez puis rouvrez vos fichiers.
Les essais natifs sont limités à cette release autorisée. Actions reste en pause.
