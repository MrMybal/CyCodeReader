---
id: version-control
title: Comparer fichiers et révisions Git
description: Examinez des instantanés en lecture seule des onglets et du dépôt.
section: Travailler sur les fichiers
order: 120
parent: editing
sourceRevision: 3
kind: guide
previous: search#results
next: settings#appearance
---

## Comparer {#providers}

Comparer choisit deux onglets en mémoire, un fichier externe sur disque ou la dernière version enregistrée. Le texte non enregistré est inclus. Choisissez la disposition côte à côte ou unifiée, la recherche et le changement précédent/suivant. Les deux côtés partagent le défilement. Sources et fichiers disque restent inchangés. Actualisez les instantanés périmés après édition.

## Essayer avec deux brouillons {#compare-practice}

**Objectif :** voir une différence de texte sans modifier les sources. Deux documents ordinaires suffisent ; ni Git ni fichiers enregistrés ne sont nécessaires.

```steps
{"items":[{"title":"Préparer deux documents","body":"Utilisez deux fois Ctrl+N. Saisissez `status = draft` dans un onglet et `status = ready` dans l’autre.","result":"Deux onglets modifiables distincts sont ouverts.","troubleshooting":"La comparaison intégrale n’utilise pas les documents paginés ; utilisez de petits brouillons ici."},{"title":"Choisir les deux côtés","body":"Ouvrez Comparer → Comparer les fichiers. Sélectionnez les deux onglets comme Document gauche et Document droit, puis choisissez Comparer.","result":"Une comparaison en lecture seule met la ligne modifiée en évidence.","troubleshooting":"Choisissez deux onglets différents. Voir les [vérifications de comparaison](doc:troubleshooting#git) pour les fournisseurs Git facultatifs."},{"title":"Examiner sans appliquer","body":"Passez entre les vues côte à côte/unifiée et entre les changements. Fermez la comparaison après l’examen.","result":"Les brouillons conservent leurs textes d’origine. Comparer ne les fusionne ni ne les enregistre. Actualisez l’instantané après de nouvelles modifications."}]}
```

## Comparaisons Git {#git}

Installez Git dans PATH et gardez actif le plugin fourni de comparaison Git. Son menu détecte le dépôt local du fichier actif. Comparez le texte avec HEAD ou l’index, ou examinez les changements indexés de HEAD à l’index. Le menu contextuel du code ou des lignes ouvre l’historique du fichier ou de la sélection, suit les renommages et compare avec un parent, le texte courant ou une autre révision.

Ces opérations sont locales et en lecture seule. Reader ne prépare pas de commit, ne valide pas et ne lance ni push ni pull. Les fournisseurs utilisent le [contrat de comparaison](doc:comparison-api#contract) ; Git absent, fichiers non suivis et contenus non pris en charge sont signalés.
