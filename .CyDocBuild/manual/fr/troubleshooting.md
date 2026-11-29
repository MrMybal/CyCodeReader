---
id: troubleshooting
section: Aide et référence
order: 300
sourceRevision: 2
title: Aide et dépannage
description: Reliez un symptôme à une vérification, une solution et un résultat attendu.
kind: guide
previous: settings#appearance
next:
---

## Choisir un symptôme {#troubleshooting}

Partez de ce que vous voyez. Gardez les documents non enregistrés ouverts pendant l’examen d’un refus. Si une vérification résout le problème, inutile de modifier d’autres réglages.

| Symptôme | Aller à |
| --- | --- |
| L’enregistrement ou le remplacement d’un fichier est refusé | [Enregistrer sans perdre le travail](doc:troubleshooting#save) |
| La recherche ne trouve rien ou oublie un autre fichier | [Vérifier la portée](doc:troubleshooting#search) |
| Syntaxe, propositions ou surlignage manquent | [Vérifier le profil d’édition](doc:troubleshooting#syntax) |
| Un gros fichier est refusé ou a moins de commandes | [Vérifier les limites](doc:troubleshooting#large-files) |
| Comparaison/historique Git indisponibles | [Vérifier Git et le plugin](doc:troubleshooting#git) |
| F1 n’ouvre rien ou le manuel est vide | [Vérifier le dossier d’aide](doc:troubleshooting#help) |
| Favoris ou notes semblent manquer | [Vérifier le stockage du manuel](doc:troubleshooting#notes) |
| Problème de mise à jour ou de connexion | [Mises à jour et MCP](doc:troubleshooting#connections) |

## L’enregistrement est refusé {#save}

1. Lisez l’erreur exacte et gardez l’onglet modifié ouvert. Vérifiez si le fichier ou la destination est en lecture seule, si un autre onglet utilise la cible ou si une opération paginée est encore active.
2. Si un autre programme a modifié le disque, examinez cette version avec **Comparer → Comparer avec un fichier…**. Le dernier état enregistré n’est pas nécessairement le contenu actuel du disque. Ne rechargez pas avant de préserver le travail non enregistré utile.
3. **Ctrl+Shift+S** enregistre vers un nouveau nom accessible en écriture lorsque vous voulez conserver les deux versions. En mode paginé, la destination d’Enregistrer sous ne doit pas déjà exister.

**Résultat attendu :** la nouvelle copie existe et l’indicateur de modification disparaît, ou un message précis de permission/conflit reste à résoudre. L’enregistrement est explicite ; comparer ou annuler n’écrit pas de fichier. Voir [modifier et enregistrer](doc:editing#documents) et les [encodages](doc:encoding#convert).

## La recherche manque du texte {#search}

Cliquez dans l’éditeur avant Ctrl+F ; dans un panneau filtrable, ce raccourci peut cibler son filtre. Vérifiez la requête, les options de casse/mot entier et la limitation à la sélection. La recherche est littérale et la comparaison sans casse est limitée à l’ASCII ; une expression régulière n’est pas interprétée comme un motif.

Pour un autre onglet ouvert, utilisez **Ctrl+Shift+F**. Cela inclut les textes non enregistrés, sans recherche récursive dans les dossiers non ouverts. Si un document a changé après la collecte d’un résultat, actualisez la requête. Les résultats paginés ouvrent la source sans aperçu intégral du texte.

**Résultat attendu :** l’occurrence source est sélectionnée et les marques de requête sont visibles. Sélectionner un identifiant complet montre ses occurrences exactes indépendamment de la recherche. Voir la [recherche](doc:search#find) et les [filtres des panneaux](doc:filtering#filters).

## Couleurs ou propositions manquent {#syntax}

Vérifiez le mode effectif dans la barre d’état. **Syntaxe → Automatique** utilise les associations des fichiers/plugins ; vous pouvez aussi choisir une langue explicitement. Texte brut désactive la coloration du code. Un mode de plugin mémorisé mais indisponible conserve sa préférence et utilise du texte brut ; restaurez le plugin ou choisissez un autre mode.

Les documents ordinaires proposent les mots répétés/mots-clés, également accessibles par Ctrl+Espace. Les fichiers paginés n’ont ni complétion, ni pliage, ni minicarte. La coloration n’apporte pas de complétion des membres de projet, ZLS, compilateur ou débogueur.

**Résultat attendu :** le mode choisi est indiqué et la vue prise en charge change de couleur sans modifier le texte ni l’annulation. Voir les [syntaxes](doc:languages#syntax), [Zig/ZON et modes manuels](doc:syntax-plugins#zig-and-zon) et les [limites paginées](doc:paged-text#limits).

## Un gros fichier est refusé ou différent {#large-files}

Au-delà de 4 Mio, les fichiers utilisent Paged UTF-8. Attendez la fin de l’importation/indexation. Données binaires, UTF-8 invalide et gros fichiers UTF-16/Windows-1252 sont refusés ; la source n’est pas convertie. Si une conversion est nécessaire, préservez d’abord l’original puis préparez une copie UTF-8 valide distincte avec un outil adapté.

Au-delà du budget de syntaxe contextualisée de 32 Mio, le texte brut est normal. Recherche, presse-papiers et Enregistrer sous ont leurs limites propres ; l’absence de minicarte, complétion ou Tout remplacer n’est pas un problème de thème. L’enregistrement parcourt le document complet, y compris les pages invisibles.

**Résultat attendu :** un fichier pris en charge s’ouvre et la progression se termine, ou un refus précis de format/budget est identifié. Voir les [gros fichiers UTF-8](doc:paged-text#paged).

## L’historique Git est indisponible {#git}

Vérifiez que Git est installé dans PATH, que le plugin fourni de comparaison Git est activé et que le fichier enregistré appartient à un dépôt local. Un fichier non suivi n’a pas d’historique commité à afficher. Reader fournit l’historique/comparaison en lecture seule ; il ne prépare pas de commit, ne commit pas et ne pousse ni ne récupère de modifications.

**Résultat attendu :** un fichier suivi montre ses révisions locales disponibles, ou un message explicite indique Git/dépôt/contenu manquant. Comparer deux onglets ordinaires reste possible sans Git ; voir l’[exercice de comparaison](doc:version-control#compare-practice).

## Le manuel hors ligne ne s’ouvre pas {#help}

Ouvrez `Documentation/Documentation.html` dans le paquet applicatif complètement extrait. Gardez `DocData/` à côté ; copier uniquement le HTML ne suffit pas. Aucun serveur local, npm ou Node.js n’est nécessaire pour lire. Si l’ouverture manuelle fonctionne mais pas F1, conservez l’erreur exacte et la commande utilisée.

L’arbre ou la recherche en haut permettent de retrouver un sujet visé par un ancien favori. Changer de langue conserve le sujet. Images et schémas s’agrandissent dans la fenêtre et se ferment avec Échap.

**Résultat attendu :** le nom de l’application, le sujet et la navigation apparaissent sans serveur. Si une ressource manque, restaurez tout le dossier d’aide depuis le paquet de la même version de l’application.

## Notes ou favoris manquent {#notes}

Ouvrez **Mon espace** en haut du manuel. Vérifiez que vous utilisez le même emplacement de manuel et le même navigateur ou lecteur intégré. Navigation privée, suppression du stockage et restrictions d’origine des fichiers peuvent affecter la persistance. Ces notes sont distinctes des fichiers modifiés dans Reader ; elles ne sont pas une sauvegarde de l’application. Exportez les favoris et notes importants depuis Mon espace.

**Résultat attendu :** les éléments enregistrés sont visibles dans leur lecteur d’origine, ou vous identifiez le changement de navigateur/stockage. Le manuel ne promet pas de synchronisation entre navigateurs ou comptes.

## Problème de mise à jour ou de connexion MCP {#connections}

Pour un refus de mise à jour ou l’ancien message **Invalid update arguments**, suivez l’[installation et récupération](doc:updates#recovery). Une copie portable/de développement n’est pas une installation CyInstaller enregistrée ; voir la [migration](doc:updates#migrate). Ne remplacez pas un moteur manquant par l’ancien updater.

Pour MCP, vérifiez l’adresse copiée, si Reader est actif et le [profil d’accès](doc:mcp#access-profiles). Free se connecte par adresse sans jeton ; Protégé en exige un. La configuration du fournisseur de chat et **Autoriser les modifications de documents** sont distinctes. Gardez les identifiants secrets hors des captures et rapports.

**Résultat attendu :** le problème d’installation/profil correspondant est identifié. Préservez les modifications utiles avant de redémarrer une application ou un service.
