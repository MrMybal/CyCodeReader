<table width="100%">
  <tr>
    <td width="300" align="left" valign="top">
      <a href="https://mrmybal.github.io/CyCodeReader/?lang=fr">Présentation</a><br>
      <a href="https://mrmybal.github.io/CyCodeReader/Documentation.html#/fr/overview">Documentation</a><br>
      <a href="https://github.com/MrMybal/CyCodeReader">GitHub</a><br><br>
      <sub>README</sub><br>
      <a href="README.md">English</a> · <a href="README.fr.md">Français</a>
    </td>
    <td width="400" align="center" valign="middle">
      <a href="https://mrmybal.github.io/CyCodeReader/?lang=fr"><img src="icons/CyCodeReader.png" alt="CyCodeReader" width="128"></a><br>
      <strong>CyCodeReader</strong>
    </td>
    <td width="300" align="right" valign="top">
      <p><sub>Licence de l’application</sub><br><a href="LICENSE"><strong>MIT</strong></a></p>
      <p><sub>Version</sub><br><a href="VERSION.fr.md"><strong>0.1.12</strong></a><br><strong>BÊTA</strong></p>
      <p><a href="https://github.com/MrMybal/CyCodeReader/releases/download/v0.1.12/CyCodeReader-0.1.12-win-x64-setup.exe"><strong>Installer CyCodeReader</strong></a><br><sub>Windows x64 · installateur</sub><br><a href="https://github.com/MrMybal/CyCodeReader/releases/download/v0.1.12/CyCodeReader-0.1.12-win-x64-portable.zip">ZIP portable</a></p>
    </td>
  </tr>
</table>

<h1 align="center">CyCodeReader</h1>

Un éditeur natif de code et de texte pour les développeurs qui veulent ouvrir
leurs fichiers directement, les modifier avec une coloration syntaxique, chercher
dans les documents et comparer des révisions. Construit avec CyUI, il fonctionne
indépendamment de l’IDE CyCode.

> **BÊTA · 0.1.12**
>
> CyMCPSDK **0.8.0** ajoute **Code Mode** embarqué, la découverte par catégories,
> le grep natif paginé et l’index documentaire à la demande, activés par défaut.
> Les distributions Windows et Linux utilisent **CyInstaller** pour les
> mises à jour installées et portables. Le manuel bilingue complet utilise
> **CyDoc 0.2.0**. Zig/ZON, les protections des documents et le profil MCP Free
> sont conservés. Consultez les [notes et limites](VERSION.fr.md).
> Le setup propose **CyCodeReader** et accepte un dossier personnalisé. Une cible
> ancienne occupée nécessite sa désinstallation vérifiée en conservant les données ; voir [migration et données](Docs/Distribution.md#first-migration-and-recovery).

[![CyCodeReader avec coloration C++, onglets, barre d’outils et minimap](Docs/images/editor.png)](Docs/images/editor.png)

*Vues réelles de l’application v0.1.1, rendues à partir des données ImGui sur des
documents d’exemple. Ces images illustrent l’interface ; elles ne valident pas
le fonctionnement sur le bureau ou l’installateur de la version actuelle et précèdent sa police et sa palette.*

## À propos de CyCodeReader

Ouvrez des fichiers depuis la ligne de commande, la boîte de sélection multiple
ou par glisser-déposer. Utilisez les onglets ancrables, déplacez un document dans
une véritable fenêtre native sur un autre écran ou lancez une autre instance
pour un ensemble de fichiers distinct. L’édition ne nécessite ni Python ni un
dépôt local de CyCode.

Recherchez et remplacez dans le document actif, ou cherchez dans tous les buffers
ouverts, y compris les documents sans nom et non enregistrés. Comparez des onglets,
un fichier disque ou la dernière sauvegarde sans modifier les sources. Le plugin
Git fourni ajoute l’historique des fichiers/sélections et les comparaisons avec
HEAD, l’index et d’autres révisions ; Git doit être installé dans PATH. Reader
ne fournit pas le parcours de commit/compilation/débogage de l’IDE.

| Recherche et remplacement | Recherche dans les documents ouverts |
| :---: | :---: |
| [![Fenêtre de recherche/remplacement et repères dans la minimap](Docs/images/find-replace.png)](Docs/images/find-replace.png) | [![Résultats dans les documents actifs avec aperçu de la source](Docs/images/search-documents.png)](Docs/images/search-documents.png) |
| **Comparaison en lecture seule** | **Historique de fichier Git** |
| [![Comparaison côte à côte avec coloration syntaxique](Docs/images/compare.png)](Docs/images/compare.png) | [![Révisions d’un fichier d’exemple et différences du commit sélectionné](Docs/images/git-history.png)](Docs/images/git-history.png) |

## Zig / ZON

La 0.1.10 ajoute les profils CyUI communs Zig/ZON pour `.zig`, `build.zig`,
`.zon` et `build.zig.zon`. La détection automatique respecte les associations des
plugins ; les choix manuels sont mémorisés par identifiant stable pour les
fichiers enregistrés et suivent les éditions et Enregistrer sous. Éditeur,
aperçus de recherche et comparaisons de fichiers/historique partagent le mode.
Les vues paginées réutilisent les plages UTF-8 contextualisées jusqu’à 32 Mio.
Voir les [modes](Docs/SyntaxModes.md) et les [exemples](examples/zig/README.md).
Aucun ZLS, compilateur Zig, débogueur ou service sémantique n’est fourni.

## Services natifs en 0.1.10

La 0.1.12 conserve les révisions de la 0.1.10 : Core `b902736b0edb9a76365a47778af8a223d50e5b83`, CyUI
`e8ccec0a96ed820fc46e86059e010efafcef687e` et CyMCPSDK 0.8.0
`721df761a146d599e3404718ea8414bb5b96b66d` (inclut `34d4bca`).
Le SDK est compilé depuis ses sources locales correspondantes, avec la révision
GitHub officielle exacte en secours. Le MCP local choisit **Free** par défaut :
connexion avec l’adresse copiée, sans jeton ni confirmation supplémentaire.
Les configurations sans choix explicite utilisent Free ; les profils déjà
choisis sont conservés. Local contrôlé, Jeton seul et Protégé restent disponibles
dans le panneau MCP. Le changement de profil s’applique au redémarrage de Reader.
La permission d’édition du chat reste indépendante et désactivée au départ.

Reader conserve un seul propriétaire natif des documents, API source 1.
La validation des arguments et les contrôles de révision, lecture seule et conflit
disque restent actifs dans tous les profils ; l’enregistrement reste explicite.
Propositions de mots du document, indentation des blocs et occurrences
sélectionnées restent disponibles. Voir la [configuration et les opérations](Docs/MCP.md)
et les [notes de version](VERSION.fr.md).

L’éditeur paginé partagé traite les grands UTF-8 avec pages asynchrones,
Annuler/Rétablir, recherche et sauvegardes intégrales en streaming. Ce profil
graphique garde des limites distinctes de l’automatisation des documents ordinaires ;
voir le [guide des grands fichiers](Docs/PagedText.md).

## Fonctionnalités

- **Édition** : annulation/rétablissement, curseurs multiples, repli du code,
  appariement des délimiteurs, indentation, extraits, minimap, retour à la ligne
  et espaces visibles ; six thèmes et interface anglais/français.
- **Lecture du code** : JetBrains Mono fournie sous SIL OFL 1.1 ; Ctrl + molette
  règle le texte de la vue survolée de 50 à 300 %, y compris les aperçus et diffs.
  Chaînes orange, commentaires verts et guides verticaux réservés aux blocs.
- **Syntaxes** : 104 modes CyUI partagés, dont C/C++/Unreal, C#, Rust, Java,
  JavaScript/TypeScript, Zig/ZON, HTML/CSS, Python, Lua, JSON, Markdown, HLSL, GLSL et Verse.
  Les journaux distinguent les lignes Error et Warning. La coloration fonctionne
  sans outils de langage ; complétion sémantique, compilation et intégration UEFN
  ne sont pas incluses.
- **Recherche et comparaison** : recherche/remplacement littéral, résultats avec
  aperçu dans les documents ouverts, différences côte à côte ou unifiées,
  navigation des changements et historique Git local.
- **Formats** : UTF-8/BOM, UTF-16 LE/BE BOM, Windows-1252 explicite et conversion
  LF/CRLF/CR. L’enregistrement reste explicite ; les écritures atomiques contrôlent
  les changements externes et refusent les conversions destructives. Les fichiers
  ordinaires sont limités à 4 Mio ; les grands UTF-8 utilisent le profil paginé.
- **Extensions** : manifestes et plugins natifs ABI 1 ajoutent commandes, options
  typées et syntaxes, dont des moteurs natifs et fournisseurs de comparaisons.
  Un redémarrage est nécessaire ; les plugins natifs sont du code de confiance
  exécuté dans le processus.
- **Automatisation et aide** : le chat/CLI/MCP CyMCPSDK natif accède aux mêmes
  documents ordinaires et contrôles de révision ; le pont paginé reste à fournir. F1 ouvre le manuel CyDoc illustré
  local. Le compagnon console natif est fourni avec Reader ; configurez un fournisseur pour le chat.

La recherche est littérale, avec une comparaison de casse limitée à l’ASCII.
Recherche récursive dans un dossier, remplacement regex, macros, commandes externes
arbitraires, récupération après plantage, restauration complète de session/Undo
et place de marché de plugins restent indisponibles. Les plugins Reader ont leur
propre ABI ; les binaires Notepad++ et CyCode ne sont pas compatibles. Voir les
[capacités et limites](https://mrmybal.github.io/CyCodeReader/Documentation.html#/fr/limits).

| Raccourci | Action |
| --- | --- |
| Ctrl+N / Ctrl+O | Nouveau document / ouvrir des fichiers |
| Ctrl+S / Ctrl+Shift+S / Ctrl+Alt+S | Enregistrer / enregistrer sous / tout enregistrer |
| Ctrl+W / Ctrl+Tab | Fermer / document suivant |
| Ctrl+F / Ctrl+H / F3 / Shift+F3 | Rechercher / remplacer / résultat suivant / précédent |
| Ctrl+Shift+F | Rechercher dans tous les documents ouverts, même non enregistrés |
| Ctrl+G | Atteindre une ligne |
| Ctrl + molette | Agrandir / réduire le texte de la vue de code survolée |
| Ctrl+P / Ctrl+Shift+P | Palette des fichiers ouverts / des actions |

Les menus et panneaux ont des filtres indépendants pour les noms, chemins,
extensions et options des plugins. Ctrl+F cible le filtre d’un panneau focalisé ;
dans l’éditeur, il conserve la recherche du document. Échap efface le filtre.
Voir le [guide clavier](https://mrmybal.github.io/CyCodeReader/Documentation.html#/fr/shortcuts).

---

## Installation

La **0.1.12** fournit les éditions Windows 10/11 x64 et Linux Ubuntu 24.04 x64
(glibc 2.39). L’interface nécessite **OpenGL 3.3**. Windows inclut ses DLL MSVC ;
Linux utilise les bibliothèques natives X11/OpenGL et libcurl de la distribution.

| Système | Installation | Portable |
| --- | --- | --- |
| Windows x64 | [EXE hors ligne](https://github.com/MrMybal/CyCodeReader/releases/download/v0.1.12/CyCodeReader-0.1.12-win-x64-setup.exe) | [ZIP complet](https://github.com/MrMybal/CyCodeReader/releases/download/v0.1.12/CyCodeReader-0.1.12-win-x64-portable.zip) |
| Linux x64 | [.run hors ligne](https://github.com/MrMybal/CyCodeReader/releases/download/v0.1.12/CyCodeReader-0.1.12-linux-x64-setup.run) · [.deb](https://github.com/MrMybal/CyCodeReader/releases/download/v0.1.12/CyCodeReader-0.1.12-linux-x64.deb) | [ZIP complet](https://github.com/MrMybal/CyCodeReader/releases/download/v0.1.12/CyCodeReader-0.1.12-linux-x64-portable.zip) |

Extrayez **tout** le ZIP dans un dossier accessible en écriture. Déplacez ensemble
le programme, `_cyinstall/`, `portable.flag` et `data/`. Chaque copie portable
utilise son propre moteur et se met à jour sur place, avec ses réglages dans
`data/reader` et les profils/tâches dans `data/automation`.

Les [notes et empreintes SHA-256](https://github.com/MrMybal/CyCodeReader/releases/tag/v0.1.12) accompagnent les fichiers.
**CyInstaller 0.1.1** (`410d520`) utilise explicitement le mode GitHub : dépôt public
configuré, HTTPS et SHA-256. Il ne fournit ici ni signature Ed25519 ni signature
Windows Authenticode. Aucune clé ni aucun jeton GitHub n’est embarqué.
**Mises à jour → Ouvrir CyInstaller** conserve la fermeture normale avec les choix
d’enregistrement/annulation avant le remplacement et la relance.

Le setup propose `%LOCALAPPDATA%/Programs/CyCodeReader` sous Windows et
`~/.local/opt/CyCodeReader` pour Linux `.run` ; **Parcourir** accepte un autre
emplacement accessible. Aucun suffixe d’installateur ni Program Files imposé.
Sauvegardez les données et utilisez d’abord l’ancien désinstalleur vérifié si le
dossier normal est occupé. Les installations avec suffixe restent à leur place :
leur déplacement nécessite une désinstallation/réinstallation contrôlée avec
conservation des données, du périmètre et de la confiance. Ne renommez pas leurs
dossiers et ne modifiez pas les reçus. Les profils Windows restent dans
`%LOCALAPPDATA%/CyCodeReader` et les politiques signées ne sont pas affaiblies.
Voir le [guide](Docs/Distribution.md). Les binaires restent en **0.1.12** ; seuls
le paquetage et la documentation embarquée sont corrigés.

Le manuel hors ligne **CyDoc 0.2.0** est inclus en anglais et français : ouvrez
`Documentation/Documentation.html` avec son dossier `DocData/`. Le manuel hébergé
conserve son dernier déploiement tant que GitHub Actions reste en pause. Git est
facultatif pour l’historique ; configurez un fournisseur pour le chat. Le MCP natif
est inclus, sans Python requis. Aucun binaire macOS n’est publié pour cette version.

## Sources, compilation et bibliothèques nécessaires

<details>
<summary>Compiler CyCodeReader depuis les sources</summary>

Prérequis : Python 3.11+, Git, CMake 3.24+, compilateur C++20 et, pour la documentation,
Node.js 22+ avec npm. Windows utilise Visual Studio 2022 C++ ; les autres cibles
depuis les sources nécessitent Ninja, OpenGL et les bibliothèques de développement SDL3.

```sh
git clone https://github.com/MrMybal/CyCodeReader.git
cd CyCodeReader
python scripts/fetch_dependencies.py
python scripts/build.py
```

Le résolveur récupère la révision exacte de CyUI depuis son dépôt officiel.
L’option `--cyui PATH` doit sélectionner un dépôt propre à la même révision ;
aucun dépôt amont n’est réinitialisé. Les modules graphiques sont **Core, Code,
CodeEditor, Commands, Inspector, Diagnostics, Diff et DocumentViews**, avec un seul moteur
ImGui/TextEditor. Audio, Gallery, CEF et les démonstrations sont désactivés.
CyDoc sélectionne séparément **image/gallery** pour le manuel.

CyMCPSDK **Core/Platform/Http/MCP** est lié nativement ; l’interface utilise aussi **AI/ChatUI** et CyUI **DocumentViews**. Le dépôt SDK local correspondant est prioritaire, avec sa révision publiée dans [cymcp-source.lock.json](cymcp-source.lock.json). Voir la [configuration CLI/chat/MCP](Docs/MCP.md).

La sortie Windows est `runtime/build-vs/Release` ; les autres compilations depuis
les sources utilisent `runtime/build`. Les compilations ordinaires désactivent
les tests natifs et ne lancent pas l’application. `--core-only` compile les services
de documents/extraits sans SDL/ImGui/CyUI ; il ne produit pas l’interface. L’édition
elle-même ne nécessite aucun runtime Python.

Reader utilise aussi l’API source native CyCode épinglée dans core-source.lock.json.
Documents, encodages, recherche active, plugins texte, processus et transport local
sont des composants du Core. Le profil autonome demande seulement JSON et ne
compile pas les services de projet ou de langage.

Le [guide de développement](Docs/Development.md) détaille les options de compilation,
l’intégration de l’éditeur partagé, les paquets et la configuration optionnelle du
SDK CyMCPSDK compilé depuis les sources verrouillées. La [génération documentaire](.CyDocBuild/README.md)
utilise la chaîne CyDoc existante. Ces guides techniques sont en anglais.

La [vitrine locale](website/README.md) se génère avec `python website/build.py`.
Prévisualisation : `python website/preview.py --port 4388`, puis ouvrir
`http://127.0.0.1:4388/?lang=fr`. Le dossier complet `dist/website/` contient
la présentation et son véritable manuel HTML hors ligne.

</details>

---

## Licence

**CyCodeReader, sa bibliothèque originale `editor/`, sa documentation et ses
exemples utilisent la [licence MIT](LICENSE) (`MIT`).**
Copyright © 2026 Cyberalien ; voir [COPYRIGHT](COPYRIGHT). Les composants tiers
conservent leurs propres conditions.

### Bibliothèques tierces

| Bibliothèque · sources | Licence · texte | Utilisation / périmètre |
| --- | --- | --- |
| [CyCode Core](https://github.com/MrMybal/CyCode) | [MIT](licenses/CyCode-Core.txt) | Documents natifs, session/transport texte, processus et stockage paginé partagés. |
| [Monocypher](https://monocypher.org/) | [BSD-2-Clause OR CC0-1.0](licenses/Monocypher.txt) | Validation des contenus natifs immuables. |
| [CyInstaller 0.1.1](https://github.com/MrMybal/CyInstaller) | [MIT](licenses/CyInstaller-MIT.txt) | Outils de distribution séparés ; [révision verrouillée](cyinstaller-source.lock.json). |
| [CyUI](https://github.com/MrMybal/CyUI) | [MIT](licenses/CyUI.txt) | Interface native modulaire, éditeur de code, commandes filtrables, diagnostics et comparaisons. |
| [Dear ImGui](https://github.com/ocornut/imgui) · [TextEditor](https://github.com/goossens/ImGuiColorTextEdit) | [MIT](licenses/DearImGui.txt) · [MIT](licenses/TextEditor.txt) | Widgets natifs et moteur d’édition unique fourni par CyUI. |
| [SDL3](https://github.com/libsdl-org/SDL) | [zlib](licenses/SDL3.txt) | Fenêtres natives, saisie et intégration du rendu. |
| [nlohmann/json](https://github.com/nlohmann/json) | [MIT](licenses/nlohmann-json.txt) | Modèles JSON natifs, manifestes des plugins et messages du pont. |
| [Tree-sitter](https://github.com/tree-sitter/tree-sitter) | [MIT](licenses/tree-sitter.txt) | Analyse incrémentale dans l’éditeur partagé. |
| [Grammaires Tree-sitter](https://github.com/tree-sitter) | [Rust](licenses/tree-sitter-rust.txt), [Java](licenses/tree-sitter-java.txt), [JavaScript](licenses/tree-sitter-javascript.txt), [TypeScript](licenses/tree-sitter-typescript.txt), [HTML](licenses/tree-sitter-html.txt), [CSS](licenses/tree-sitter-css.txt) · MIT | Analyseurs de langages ; conserver la notice de chaque grammaire. |
| [Lexilla / Scintilla](https://github.com/ScintillaOrg/lexilla) · [SciTE](https://www.scintilla.org/SciTE.html) | [Lexilla](licenses/Lexilla.txt), [Scintilla](licenses/Scintilla.txt), [SciTE](licenses/SciTE-Properties.txt) | Notices permissives des lexers, en-têtes publics et mots-clés ; aucun éditeur Scintilla ou plugin binaire Notepad++ n’est lié. |
| [CyMCPSDK 0.8.0](https://github.com/MrMybal/CyMCPSDK) | [MIT](licenses/CyMCPSDK.txt) | Chat/CLI/MCP natif des sources actuelles ; révision 721df76. |
| [MD4C](https://github.com/mity/md4c) · [cpp-httplib](https://github.com/yhirose/cpp-httplib) · [PicoSHA2](https://github.com/okdshin/PicoSHA2) | [MIT](licenses/MD4C.txt) · [MIT](licenses/cpp-httplib.txt) · [MIT](licenses/PicoSHA2.txt) | Markdown du chat, HTTP local du SDK et empreintes. |
| [CyDoc](https://github.com/MrMybal/CyDoc) | [MIT](https://github.com/MrMybal/CyDoc/blob/6ddf9a582defb2f11fbb3f992afef6f98dcadc93/LICENSE) | Lecteur hors ligne embarqué avec les modules image/gallery, sans runtime Three.js. |
| [marked](https://github.com/markedjs/marked) | [MIT](https://github.com/markedjs/marked/blob/v17.0.1/LICENSE.md) | Compilation du Markdown lors de la génération. |
| [PrismJS](https://github.com/PrismJS/prism) | [MIT](https://github.com/PrismJS/prism/blob/v1.30.0/LICENSE) | Coloration de la documentation lors de la génération. |
| [esbuild](https://github.com/evanw/esbuild) | [MIT](https://github.com/evanw/esbuild/blob/v0.25.12/LICENSE.md) | Assemblage de la documentation lors de la génération. |

Les révisions et empreintes sont dans [dependencies.lock.json](dependencies.lock.json),
[le verrou CyUI](editor/cyui-source.lock.json) et [le verrou CyDoc](.CyDocBuild/cydoc.lock.json).
Les [notices tierces](THIRD_PARTY_NOTICES.md) et le dossier `licenses/` restent
nécessaires ; ce tableau ne remplace pas les textes complets. Les notices CyDoc,
marked, PrismJS et esbuild sont aussi livrées dans `Documentation/DocData/licenses/`.
La redistribution du code original doit conserver les mentions de copyright et
d’autorisation MIT. Les versions déjà publiées conservent les notices fournies
avec leurs paquets ; ce changement de licence des sources ne remplace pas les
fichiers des releases existantes.

## Références et liens

- [Présentation du logiciel](https://mrmybal.github.io/CyCodeReader/?lang=fr).

- [Documentation française](https://mrmybal.github.io/CyCodeReader/Documentation.html#/fr/overview) · [English documentation](https://mrmybal.github.io/CyCodeReader/Documentation.html#/en/overview).
- [Notes de version](VERSION.fr.md) · [Téléchargements](https://github.com/MrMybal/CyCodeReader/releases).
- [Dépôt des sources](https://github.com/MrMybal/CyCodeReader) · [Suivi des problèmes](https://github.com/MrMybal/CyCodeReader/issues).
- [CyCode Core](https://github.com/MrMybal/CyCode) — le moteur natif commun pour les documents et projets.
- [CyCodeIDE](https://github.com/MrMybal/CyCodeIDE) — l’IDE qui utilise Core et la même bibliothèque graphique `editor/`.

<details>
<summary><strong>AI Usage</strong></summary>

- [Commencer ici : instructions du projet](AGENTS.md) — responsabilités, dépendances et règles de plateforme.
- [Compilation et intégration de l’éditeur partagé](Docs/Development.md) · [Architecture](Docs/Architecture.md).
- [Plugins Reader](Docs/Plugins.md) · [Fournisseurs de comparaisons](Docs/Comparison.md) · [Contrats SDK/MCP](Docs/MCP.md).
- [Vitrine et publication statique](website/README.md) — contenu EN/FR, aperçus et composition GitHub Pages.
- [Chaîne documentaire](.CyDocBuild/README.md) — générer et distribuer le lecteur hors ligne complet.

Ces références techniques sont en anglais.

</details>
