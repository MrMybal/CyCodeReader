---
id: updates
title: Installer et mettre à jour
description: Choisissez une édition, migrez prudemment et utilisez les mises à jour gérées.
section: Aide et référence
order: 320
parent: troubleshooting
sourceRevision: 11
kind: guide
previous: troubleshooting#connections
next:
---

## Éditions {#updates}

La **0.1.11** fournit les installateurs Windows 10/11 x64 et les paquets Linux x64 pour Ubuntu 24.04 / glibc 2.39. Linux propose un `.run` hors ligne et un `.deb` installé par APT depuis le fichier local vérifié, sans ajout de dépôt APT éditeur. L’interface nécessite OpenGL 3.3. Aucun paquet macOS n’est publié.

Extrayez tout le ZIP portable dans un dossier accessible en écriture et conservez `portable.flag` ; les réglages restent dans `data/reader` et les données de l’assistant natif dans `data/automation`. Gardez `_cyinstall/` et tout `data/` avec le programme lors d’un déplacement. Chaque portable utilise son propre moteur et se met à jour sur place après déplacement. Téléchargez le **`-portable.zip`** utilisateur ; le **`-portable-payload.zip`** publié sert à l’updater. Gardez une sauvegarde indépendante des données. Ne mélangez pas les dossiers portables et installés.

## Choisir un dossier d’installation {#install-location}

Le dossier proposé s’appelle **CyCodeReader** : `%LOCALAPPDATA%/Programs/CyCodeReader` sous Windows et `~/.local/opt/CyCodeReader` pour une installation Linux utilisateur `.run`. Le dossier parent habituel est conservé. **Parcourir** permet de choisir une autre destination, sous réserve des droits d’écriture ; Program Files n’est pas imposé. Les raccourcis et l’entrée de désinstallation portent le nom **CyCodeReader**.

Les réglages Windows installés restent dans `%LOCALAPPDATA%/CyCodeReader/reader` et les profils/tâches de l’assistant natif dans le dossier voisin `automation`. Les données Linux restent dans `$XDG_DATA_HOME/CyCodeReader` ou `~/.local/share/CyCodeReader`. Le `.deb` conserve son organisation de paquet système et les données XDG par utilisateur ; choisissez `.run` pour sélectionner un dossier d’installation. Les documents gardent leurs emplacements. Les paquets contiennent le compagnon console natif, le chat et l’aide hors ligne, sans Python requis. Configurez un fournisseur pour le chat.

**Première installation Linux.** Téléchargez le paquet choisi et `SHA256SUMS.txt`
depuis la même release. Dans le dossier des téléchargements, vérifiez les fichiers :

```sh
sha256sum --check --ignore-missing SHA256SUMS.txt
```

Pour le `.run` utilisateur, rendez le fichier exécutable puis ouvrez-le :

```sh
chmod +x CyCodeReader-0.1.11-linux-x64-setup.run
./CyCodeReader-0.1.11-linux-x64-setup.run
```

Pour le paquet système, APT installe le fichier local vérifié et ses bibliothèques
système ; cette opération demande une autorisation administrateur :

```sh
sudo apt install ./CyCodeReader-0.1.11-linux-x64.deb
```

Pour un portable, extrayez tout le ZIP avec un outil conservant les permissions
d’exécution, puis lancez `./CyCodeReader` depuis le dossier extrait.

## Passer à l’édition CyInstaller {#migrate}

Fermez Reader, les clients console/MCP et les anciennes fenêtres de mise à jour. Sauvegardez les réglages/données installés hors du dossier du programme et vérifiez leur restauration. Pour un portable, gardez une sauvegarde indépendante de tout `data` et des extensions personnalisées.

Une première installation refuse une destination occupée **avant** les actions de migration. Si le dossier normal CyCodeReader contient une ancienne édition, utilisez d’abord son désinstalleur vérifié en conservant les données partagées, puis confirmez que la destination est disponible. Ne supprimez pas des fichiers utilisateur non identifiés et n’inventez pas de suffixe pour contourner ce contrôle. L’ancien désinstalleur Windows Inno appartient à son installation enregistrée ; n’inventez pas d’arguments silencieux. Gardez l’ancien installateur vérifié et la sauvegarde pour la récupération.

Téléchargez le **setup hors ligne** officiel et comparez son SHA-256 à `SHA256SUMS.txt`. Installez dans le dossier normal disponible, ou dans un autre emplacement choisi explicitement. Vérifiez Reader, les réglages et les documents avant de supprimer la sauvegarde indépendante. Ne restaurez des dossiers de profil absents qu’après l’arrêt de tous les écrivains ; n’écrasez pas un profil existant et ne fusionnez pas automatiquement les magasins de tâches.

## Déjà installé dans un dossier avec suffixe {#existing-installs}

Les premiers paquets 0.1.11 proposaient `CyCodeReader-CyInstaller`. Corriger le défaut ne **déplace pas** ces installations. Elles peuvent rester à cet emplacement ; les mises à jour gérées suivantes utilisent la racine enregistrée, pas le nouveau défaut. Une correction de paquetage à version identique n’est pas une nouvelle mise à jour applicative. Ne renommez pas le dossier dans l’Explorateur et ne modifiez pas les reçus/chemins du registre. Les portables conservent leur mécanisme distinct de déplacement du dossier complet.

Pour revenir au dossier normal : fermez tous les écrivains, sauvegardez les réglages/données réels hors des deux dossiers programmes, notez les préférences de mise à jour, le périmètre et la politique de confiance, puis lancez le moteur de **cette copie** : `_cyinstall/cyinstall.exe --yes uninstall` sous Windows ou `_cyinstall/cyinstall --yes uninstall` sous Linux. Ne purgez pas les données et ne réinitialisez pas le profil. Confirmez que la destination normale est disponible, installez le paquet hors ligne corrigé avec le même périmètre et la même confiance, puis vérifiez le profil conservé. Rétablissez au besoin les préférences relevées par les commandes de configuration prises en charge par CyInstaller. Gardez la sauvegarde jusqu’à validation. Une installation Ed25519/autorité racine doit conserver sa politique signée ; cette procédure n’autorise pas un retour au mode GitHub.

## Mises à jour gérées {#cyinstaller}

Dans une installation gérée valide, utilisez **Mises à jour → Vérifier les mises à jour** pour une recherche immédiate, ou activez **Vérifier les mises à jour au démarrage** pour les recherches périodiques en arrière-plan. Le premier démarrage géré conserve l’ancien choix de Reader. Les démarrages suivants utilisent le réglage enregistré par le moteur. La recherche manuelle reste explicite et n’attend pas l’intervalle automatique. Les compilations de développement peuvent désactiver les recherches en ligne.

Choisissez **Ouvrir CyInstaller** pour consulter les notes de version et les choix de mise à jour. CyInstaller gère le canal/la version, le téléchargement, l’installation, la relance et le retour arrière. Cette distribution utilise explicitement le **mode GitHub** : dépôt public configuré, HTTPS et empreintes SHA-256. Elle ne fournit ni signature Ed25519 ni Authenticode et n’embarque aucune clé. Une empreinte issue de la même release détecte une altération mais ne constitue pas une preuve indépendante du compte GitHub de l’éditeur. Ouvrir sa fenêtre laisse Reader actif. Choisissez **Plus tard** pour continuer à travailler. Si vous acceptez la mise à jour, Reader reçoit une demande de fermeture normale : les confirmations d’enregistrement/abandon restent actives et annuler la fermeture conserve le travail non enregistré. Terminez ou annulez une opération paginée en cours avant de fermer ; ne forcez pas l’arrêt du processus.

Un résultat hors ligne/en cache est indiqué comme tel. Un échec de recherche est une erreur, pas une confirmation que l’application est à jour. Une installation gérée incomplète nécessite son setup/réparation de confiance ; copier un moteur dans un dossier ne l’enregistre pas. Aucun jeton GitHub privé n’est demandé et l’ancien updater Reader n’est pas relancé en secours. Les éditions Linux `.run` et portable utilisent leur moteur local. Pour un `.deb`, CyInstaller vérifie le paquet GitHub avant qu’APT installe le fichier local ; une autorisation système peut être demandée. Ne lancez pas l’éditeur en root.

## Récupération au démarrage {#startup-recovery}

Après une mise à jour réussie, Reader confirme la fin de son initialisation et peut indiquer la version précédente. Si plusieurs démarrages n’ont pas été confirmés, CyInstaller peut proposer sa fenêtre de récupération pour revenir à la version précédente ou garder la nouvelle. Suivez les choix du moteur et conservez une sauvegarde indépendante des données. Désinstallez en conservant configuration/données ; les projets gardent leurs emplacements.

## Récupérer depuis un ancien lanceur {#recovery}

Si Reader 0.1.4 ou 0.1.5 affiche **Invalid update arguments**, son assistant s’est arrêté avant l’installation. Sauvegardez les données, fermez cette copie et suivez la procédure ci-dessus pour les dossiers occupés avec le setup hors ligne actuel. Ne dépendez plus de cet ancien updater. Les éditions publiques jusqu’à la 0.1.10 n’établissaient aucune politique CyInstaller. Si une installation personnalisée utilise déjà Ed25519 ou une autorité racine, une mise à jour ordinaire refuse le retour au mode GitHub : conservez sa politique ou effectuez une installation manuelle séparée et restaurez explicitement les données sauvegardées.

Les configurations MCP sans choix explicite utilisent Free ; les profils choisis sont conservés. Pour un jeton et des permissions lecture/édition contrôlées, choisissez Protégé puis redémarrez Reader. Voir les [profils d’accès](doc:mcp#access-profiles). La coloration Zig/ZON et les choix de syntaxe mémorisés restent disponibles ; voir les [modes](doc:syntax-plugins#zig-and-zon). La coloration ne fournit ni ZLS, ni compilation, ni débogage, ni services sémantiques.
