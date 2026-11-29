---
id: overview
title: CyCodeReader
description: Commencez à modifier des fichiers et trouvez le guide de votre prochaine tâche.
section: Commencer
order: 0
sourceRevision: 7
kind: guide
previous:
next: quickstart#first-work
---

## Commencer {#getting-started}

CyCodeReader est un éditeur natif de code et de texte. Ouvrez des fichiers ou créez un brouillon ; aucune solution, importation de projet ni compilation n’est nécessaire. Il sert à modifier, rechercher et comparer des documents. Il ne fournit pas les compilations de projets, serveurs de langage ou débogueur de l’IDE CyCode.

| Votre objectif | Commencer par |
| --- | --- |
| Créer un brouillon, rechercher du texte et enregistrer | [Votre première modification](doc:quickstart#first-work) |
| Repérer onglets, minicarte et commandes de comparaison | [Visite illustrée](doc:tour#interface) |
| Modifier prudemment, annuler et gérer les changements externes | [Modifier et enregistrer](doc:editing#documents) |
| Rechercher dans un fichier ou tous les documents ouverts | [Rechercher et remplacer](doc:search#find) |
| Examiner deux fichiers ou une révision Git | [Comparaisons](doc:version-control#providers) |
| Changer taille du texte, thème ou langue | [Configurer Reader](doc:settings#appearance) |
| Comprendre un refus, une fonction absente ou un problème d’aide | [Aide et dépannage](doc:troubleshooting#troubleshooting) |

Le parcours sous cette page mène d’une première modification aux comparaisons et préférences. Les rubriques restent directement accessibles dans l’arbre. Les auteurs d’extensions et clients MCP disposent d’une [référence des opérations publiques](doc:api-links#contract) séparée.

## Plateformes {#platforms}

Les paquets Windows 10/11 x64 et Linux Ubuntu 24.04 x64 contiennent l’éditeur natif, le compagnon console, l’interface de chat et le manuel hors ligne complet ; Python n’est pas nécessaire pour les utiliser. L’affichage nécessite OpenGL 3.3. Linux demande glibc 2.39, libcurl et les bibliothèques X11/OpenGL. Configurez un fournisseur compatible pour l’assistant. Aucun paquet macOS n’est publié. Consultez [installation et mises à jour](doc:updates#updates).

Choisissez une [édition installée ou portable](doc:updates#updates) avant de déplacer les réglages. Gardez les documents à leurs emplacements. Les nouvelles connexions MCP utilisent **Free**, sauf choix explicite d’un autre profil ; voir les [profils d’accès](doc:mcp#access-profiles). L’autorisation de modification dans le chat est distincte.

## Lire ce manuel {#using-manual}

F1 ouvre le manuel et Shift+F1 l’aide contextuelle. Le champ en haut et Ctrl+K recherchent un sujet ; affinez ensuite par type de contenu ou langage du code si nécessaire. Un résultat peut mener directement à la section correspondante. Effacez un filtre pour rechercher à nouveau dans tout le manuel.

Changer entre français et anglais conserve le sujet. **Précédent** et **Suivant** suivent le parcours conseillé ; l’arbre et le fil d’Ariane indiquent la place de la rubrique. L’icône **Mon espace** donne accès aux favoris, pages récentes et notes personnelles. Ils appartiennent au manuel et au navigateur, indépendamment des documents de Reader et de l’historique de l’assistant ; exportez les notes importantes depuis Mon espace.

Images et schémas s’agrandissent dans la fenêtre du manuel. Échap ferme l’agrandissement. La description d’un schéma et son alternative textuelle repliable permettent aussi de lire son déroulement. Les six thèmes du manuel sont indépendants du thème de l’application Reader. La lecture ne demande ni serveur ni connexion ; les liens facultatifs de dépôt/licence mènent sur Internet.

## Licence {#licensing}

CyCodeReader est sous **GPL-3.0-only**. CyDoc et les autres dépendances conservent leurs licences ; voir les [licences](doc:licences#licence).
