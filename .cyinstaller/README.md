# CyCodeReader distribution manifest

The permanent app ID is `mrmybal.cycodereader`. Windows x64 and Linux x64 use the
same manifest and explicit `signing.mode: github`: the public configured repository,
HTTPS and SHA-256, without publisher keys or a signature file. Do not remove the
mode or generate a key for this distribution. An Ed25519/root-policy installation
must retain its policy; an ordinary update cannot downgrade it to GitHub mode.

`cyinstaller-source.lock.json` pins the official engine source and downloaded
engine archives. Verify archive hashes before execution. The packagers additionally
verify both extracted engine binaries against their private download receipt.
The engine generates installed and portable metadata; never manufacture receipts.
Portable `data/` is preserved and each `_cyinstall/` belongs to its own copy.

See [distribution](../Docs/Distribution.md) for local packaging and migration.

## Français

L’identifiant permanent est `mrmybal.cycodereader`. Le manifeste commun Windows et
Linux sélectionne explicitement `signing.mode: github` : dépôt public configuré,
HTTPS et SHA-256, sans clé ni fichier de signature. Ne retirez pas ce mode. Une
installation Ed25519/autorité racine conserve sa politique et refuse une mise à
jour ordinaire vers GitHub. Vérifiez les empreintes des outils avant exécution.
Le moteur crée les reçus ; chaque portable conserve `data/` et son propre moteur.
