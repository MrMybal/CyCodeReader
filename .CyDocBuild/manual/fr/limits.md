---
id: limits
title: Capacités et limites
description: Comprenez les limites de taille, recherche, plugins et projets.
section: Aide et référence
order: 310
parent: troubleshooting
sourceRevision: 4
kind: guide
previous: troubleshooting#troubleshooting
next:
---

## Portée {#limits}

Reader est un éditeur de code et de texte, pas l’IDE CyCode complet. Il ne fournit ni compilation de projets, serveurs de langage, refactorisation sémantique, débogueur ou recherche récursive de dossiers. Le profil ordinaire est limité à 4 Mio ; les grands UTF-8 utilisent le [profil paginé](doc:paged-text#limits), avec ses budgets et fonctions propres. La recherche est littérale, avec casse ASCII seulement et sans expressions régulières. La récupération après incident et restauration complète de session ou d’annulation ne sont pas fournies. Les plugins natifs s’exécutent en confiance dans le processus sans déchargement à chaud ni bac à sable.

## Langues {#translations}

Ce manuel est complet en anglais et français. Les identifiants d’API, noms littéraux de fichiers et exemples conservent leur écriture technique. Les captures existantes montrent des documents d’exemple dans une interface anglaise ; leurs explications sont traduites.

## Lecteur {#reader}

Le manuel entier fonctionne localement sans serveur, CDN ou connexion. Ctrl+K le parcourt. Ses six thèmes sont indépendants de celui de l’application. Les images s’agrandissent dans la fenêtre et Échap les réduit. Le stockage du navigateur gère favoris, notes et positions de lecture. Les liens externes de licences et dépôts sont des destinations en ligne facultatives.
