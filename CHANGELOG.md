# Changelog

## [0.1.12] - 2026-12-05
<!-- cyinstaller: severity=recommended -->

### Changed
- Integrate CyMCPSDK 0.8.0 at 721df76 and native Core b29fdd9, preserving source API 1 and existing access profiles.
- Enable embedded Code Mode and lazy documentation discovery by default; keep native-only builds and runtime configuration available.
- Expose categorized tool discovery and SDK-native paged result grep without replaying commands. Preserve legacy CLI/MCP contracts and aliases.
- Add opt-in app-owned CyInsight tracing with static metadata scopes and no automatic capture.
- License the original CyCodeReader source, shared editor, documentation and examples under MIT, together with the copyright holder’s MIT permission for the original CyCode Core code used by Reader. Retain all third-party notices and the licenses supplied with existing releases.

### Modifications
- Intégrer CyMCPSDK 0.8.0 en 721df76 et le Core natif b29fdd9, en conservant l’API source 1 et les profils d’accès.
- Activer Code Mode embarqué et l’index documentaire différé par défaut ; conserver la configuration et les compilations sans Code Mode.
- Ajouter la découverte par catégories et le grep natif paginé sans réexécuter les commandes ; conserver les contrats et alias CLI/MCP historiques.
- Intégrer les traces CyInsight optionnelles, avec session appartenant à l’application, noms statiques et aucune capture automatique.
- Passer le code original de CyCodeReader, son éditeur partagé, sa documentation et ses exemples sous MIT, avec l’autorisation MIT du titulaire des droits pour le code original du Core CyCode utilisé par Reader. Conserver les notices tierces et les licences fournies avec les releases existantes.

## [0.1.11] - 2026-11-29
<!-- cyinstaller: severity=recommended -->

### Changed
- Ship Windows x64 offline/web installers and Linux x64 .run/.deb packages, plus autonomous portable archives for both platforms.
- Use explicit GitHub/HTTPS/SHA-256 update trust without a signing key; retain signed-policy downgrade protection.
- Update the bilingual offline manual to CyDoc 0.2.0 with guided tutorials, navigation and troubleshooting.
- Delegate managed updates, startup confirmation and recovery to CyInstaller.
- Keep installed Reader preferences and native assistant data at their existing locations.
- Correct the 0.1.11 packaging without rebuilding application binaries: use CyCodeReader as the default folder/shortcut name, keep custom destinations, and document occupied-folder migration and controlled relocation.

### Modifications
- Fournir les installateurs Windows x64 hors ligne/web et Linux x64 .run/.deb, ainsi que les portables autonomes pour les deux systèmes.
- Utiliser explicitement GitHub/HTTPS/SHA-256 sans clé et préserver le refus de retour en arrière des politiques signées.
- Actualiser le manuel bilingue avec CyDoc 0.2.0, des tutoriels guidés, une navigation revue et le dépannage.
- Confier les mises à jour gérées, la confirmation du démarrage et la récupération à CyInstaller.
- Conserver les réglages Reader installés et les données de l’assistant natif à leurs emplacements existants.
- Corriger le paquetage 0.1.11 sans recompiler les binaires : dossier et raccourcis CyCodeReader, destinations personnalisées conservées, migration des dossiers occupés et déplacement contrôlé documentés.
