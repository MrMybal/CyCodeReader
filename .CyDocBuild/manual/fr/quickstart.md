---
id: quickstart
title: Ouvrir ses fichiers
description: Créez un brouillon, retrouvez du texte répété et enregistrez un premier fichier.
section: Commencer
order: 10
parent: overview
sourceRevision: 3
kind: guide
previous: overview#getting-started
next: tour#interface
---

## Première modification {#first-work}

**Objectif :** créer un petit document, retrouver du texte répété et l’enregistrer sans toucher à un fichier existant. Prévoyez quelques minutes. Reader doit être ouvert ; aucun projet, compilateur, Git ou fournisseur d’assistant n’est nécessaire.

```steps
{"items":[{"title":"Créer un brouillon","body":"Appuyez sur **Ctrl+N**. Cliquez dans la zone d’édition du nouvel onglet.","result":"Un document sans titre et modifiable est actif.","troubleshooting":"Si la liste latérale a le focus, cliquez dans l’éditeur avant de saisir. Voir les [repères de l’interface](doc:tour#interface)."},{"title":"Saisir un petit exemple","body":"Saisissez trois lignes distinctes : `alpha`, `beta`, `alpha`. Gardez le mot répété en minuscules.","result":"L’onglet contient trois lignes et indique des modifications non enregistrées.","troubleshooting":"Aucun fichier en lecture seule n’est nécessaire pour cet exercice ; créez plutôt un nouveau brouillon."},{"title":"Rechercher le mot répété","body":"Appuyez sur **Ctrl+F**, saisissez `alpha`, puis utilisez **F3** pour passer au résultat suivant. Désactivez la recherche limitée à la sélection.","result":"Les deux occurrences sont marquées et le résultat actif passe entre les première et troisième lignes. Le texte du document reste inchangé.","troubleshooting":"S’il n’y a aucun résultat, vérifiez la requête et la portée. Voir le [dépannage de la recherche](doc:troubleshooting#search)."},{"title":"Enregistrer le fichier","body":"Appuyez sur **Ctrl+S**. Choisissez un dossier accessible en écriture et un nouveau nom, par exemple `reader-practice.txt`. Confirmez l’enregistrement.","result":"L’onglet affiche le nom du fichier et son indicateur de modification disparaît. Le fichier est désormais sur disque.","troubleshooting":"Si l’enregistrement est refusé, gardez le brouillon ouvert et suivez les [vérifications d’enregistrement](doc:troubleshooting#save)."}]}
```

## Continuer avec vos fichiers {#open-files}

Ctrl+O sélectionne un ou plusieurs fichiers ; vous pouvez aussi les déposer sur Reader ou passer leurs chemins en ligne de commande. Choisissez une syntaxe pour un brouillon sans titre si utile. Ctrl+Shift+S correspond à Enregistrer sous ; Ctrl+Alt+S enregistre tous les documents ouverts. Ctrl+Shift+F recherche dans tous les textes ouverts, y compris les brouillons non enregistrés.

Un `.sln` ou `.uproject` s’ouvre comme texte. Cela ne démarre pas un projet d’IDE. Poursuivez avec la [visite illustrée](doc:tour#interface), l’[édition prudente](doc:editing#documents) ou l’[exercice de comparaison](doc:version-control#compare-practice).

## Fermer prudemment {#close}

Ctrl+W ferme l’onglet actif. S’il reste des modifications, choisissez **Enregistrer**, **Abandonner** ou **Annuler**. Annuler garde le document ouvert. Fermer Reader utilise la même protection. Enregistrez explicitement les brouillons utiles : la restauration complète de session/annulation et la récupération durable après plantage ne sont pas fournies.
