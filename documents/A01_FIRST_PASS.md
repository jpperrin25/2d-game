# A01 / Lot 1 — première inspection visuelle

## Sources inspectées
- `assets/visuals/references/zone_a_a01_blueprint.png` — planche Zone A/A01, 1536 × 1024 RGBA.
- `assets/visuals/references/lot_01_industrial_tileset.png` — planche Lot 1, 1536 × 1024 RGBA.
- `assets/maps/Zone01_salle01/A01.tmx` — carte orthogonale vide, 32 × 20 cases, tuiles 16 × 16 px.

## Lecture de la salle
Le blueprint indique une entrée à gauche, une sortie vers A02 à droite, un sol principal irrégulier, quelques plateformes, des éléments décoratifs non solides et des couches de profondeur. Les familles visuelles prioritaires sont : sol et bords de plateforme, murs/angles, supports, éclairages décoratifs, puis objets comme le terminal.

Le schéma est une référence de composition, pas un plan pixel-perfect : la forme dessinée n’est pas à la même échelle apparente que les 32 × 20 cases indiquées. Il faudra reconstruire le blockout dans la vraie grille au lieu de recopier ses contours au pixel près.

## Lecture du Lot 1
Le Lot 1 regroupe les familles nécessaires (sols, plateformes, murs, raccords, supports et lumières), mais la planche contient aussi titres, cadres et exemples de montage. Elle ne doit pas être importée directement comme tileset. Les miniatures sont intégrées à une mise en page sombre et ne constituent pas encore des PNG transparents de tuiles 16 × 16.

## Remise à zéro au format Tiled

- L’erreur indiquait `Corrupt layer data for layer 'Ground'` à la fin de sa section de données. La passe précédente avait réécrit le CSV sans la virgule terminale utilisée dans le fichier vierge d’origine. J’avais d’abord incriminé l’ordre du tileset; ce diagnostic était incomplet.
- `assets/maps/Zone01_salle01/A01.tmx` a été restauré depuis le fichier vierge du projet. Il est orthogonal, 32 × 20 tuiles de 16 × 16 px (512 × 320 px), sans tileset attaché et avec `Ground`, `Structures`, `Details`, `Foreground` vides.
- Sauvegarde du brouillon erroné : `assets/maps/Zone01_salle01/backups/A01_before_clean_empty_reset.tmx`.
- Le dossier de la salle ne contient plus que `A01.tmx` et `backups/`, pour éviter de sélectionner les sauvegardes dans Tiled.

## Échelle d’affichage du jeu

- Vue logique LibGDX : 512 × 320 unités, fenêtre bureau : 1024 × 640, donc échelle 2×.
- `GameScreen` utilise `FitViewport(512, 320)` afin de conserver les proportions; les valeurs de monde sont exprimées en pixels logiques (le personnage 64 × 64 correspond à 4 × 4 tuiles).
- Copies des sources avant changement : `documents/backups/20261105_pre_2x_window_fit/`.

## État de l’extraction Lot 1

L’atlas `assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.png` et son TSX restent isolés et ne sont pas reliés à A01. Les six cellules ont été réduites de zones 48 × 48 à 16 × 16; elles sont floues et gardent des halos de fond. Ne pas les placer dans la map en l’état. Il faut sélectionner/découper des modules cohérents, conserver leur taille réelle en multiples de 16, nettoyer les bords alpha, puis créer un TSX séparé avec une grille de 16 × 16. Aucun sprite joueur n’a été modifié.

Statut : A01 vierge restauré d’après le template Tiled du projet; échelle de jeu réglée à 2×; extraction Lot 1 encore à nettoyer.

## Correction du chargement Tiled

Le tileset externe du blockout était après les couches, contrairement au format TMX, et ses lignes CSV avaient aussi été réécrites sans la ponctuation du fichier source. Ces brouillons sont conservés sous `assets/maps/Zone01_salle01/backups/`; ils ne sont pas la carte actuelle. `A01.tmx` reprend maintenant le fichier vierge. Les anciennes copies redondantes ont été rangées dans le sous-dossier `backups/`.
