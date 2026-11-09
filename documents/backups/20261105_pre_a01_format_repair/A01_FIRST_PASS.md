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

## État et suite
- Les deux planches de référence restent inchangées.
- A01.tmx reste inchangée et vide à ce stade.
- Aucun sprite joueur n’a été modifié.
- Première passe d’atlas créée dans `assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft.png` : 6 découpes provisoires, 96 × 16 px au total, cellules de 16 × 16 px.
- Les noms, rectangles source, méthode d’alpha et empreinte de la planche sont dans `assets/tilesets/production/Zone01_A01/extraction_manifest.json`. L’aperçu agrandi est `assets/tilesets/production/Zone01_A01/lot1_a01_extraction_draft_preview.png`.
- L’extracteur reproductible est `scripts/extract_a01_lot1_draft.py`. Il refuse d’écrire dans un dossier de sortie déjà rempli.
- Cette première découpe est uniquement une étude : elle réduit des vignettes de 48 × 48 à 16 × 16 et retire le fond sombre par masque de couleur connecté. Les bords, détails et niveaux d’alpha demandent encore une revue manuelle; aucun fichier Tiled n’a été créé.
- Prochaine étape : ajuster les découpes/masques jusqu’à obtenir des tuiles lisibles à 1× sur fond contrasté, puis seulement après validation construire le blockout A01 dans les couches Tiled existantes (`Ground`, `Structures`, `Details`, `Foreground`) et définir séparément les collisions/objets.


## Correction du chargement Tiled

Le tileset externe est maintenant listé avant les couches, conformément au format TMX. Les copies de sécurité sont rangées dans `assets/maps/Zone01_salle01/backups/` afin que seul `A01.tmx` apparaisse comme carte principale dans le dossier. Sauvegarde de l’état précédant la correction : `assets/maps/Zone01_salle01/backups/A01_before_tileset_order_fix.tmx`.
