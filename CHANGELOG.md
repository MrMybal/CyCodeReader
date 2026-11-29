# Changelog

## [0.1.11] - 2026-11-29
<!-- cyinstaller: severity=recommended -->

### Changed
- Ship Windows x64 offline/web installers and Linux x64 .run/.deb packages, plus autonomous portable archives for both platforms.
- Use explicit GitHub/HTTPS/SHA-256 update trust without a signing key; retain signed-policy downgrade protection.
- Update the bilingual offline manual to CyDoc 0.2.0 with guided tutorials, navigation and troubleshooting.
- Delegate managed updates, startup confirmation and recovery to CyInstaller.
- Keep installed Reader preferences and native assistant data at their existing locations.
- Migrate older editions through a trusted offline setup in a separate empty directory.

### Modifications
- Fournir les installateurs Windows x64 hors ligne/web et Linux x64 .run/.deb, ainsi que les portables autonomes pour les deux systèmes.
- Utiliser explicitement GitHub/HTTPS/SHA-256 sans clé et préserver le refus de retour en arrière des politiques signées.
- Actualiser le manuel bilingue avec CyDoc 0.2.0, des tutoriels guidés, une navigation revue et le dépannage.
- Confier les mises à jour gérées, la confirmation du démarrage et la récupération à CyInstaller.
- Conserver les réglages Reader installés et les données de l’assistant natif à leurs emplacements existants.
- Migrer les anciennes éditions par un setup hors ligne de confiance dans un autre dossier vide.
