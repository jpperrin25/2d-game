# A07 — Lot 2 — Profondeur et décor de salle

Statut : **fond plein cadre et profondeur préparés pour revue Tiled**. Les images restent sans collision.

| Calque | Fichier | Taille | Usage |
|---|---|---:|---|
| Scène lointaine | `a07_background_far_v001.png` | 1024 × 512 px | Panorama sous l’architecture, origine (0,0) |
| Architecture de salle | [`a07_room_backdrop_v001.png`](a07_room_backdrop_v001.png) | 1024 × 512 px | Cadre, baie, murs et ambiance composés dans l’esprit d’A01; découpes transparentes pour le sol, les trous et les chutes |
| Intermédiaire (réserve) | `a07_background_mid_v001.png` | 1024 × 512 px | Couche indépendante conservée pour les variantes |
| Cadre modulaire v002 (réserve) | `a07_foreground_trim_v002.png` | 1024 × 512 px | Ancien kit de cadre conservé séparément |

Dans le TMX, les calques d’image sont alignés sur (0,0), sans décalage de parallaxe dans l’éditeur. Les plateformes et le sol sont sur `Ground` et `Structures`; les collisions se trouvent dans le groupe masqué `Collision`. Les interactions et éléments animés restent séparés. `reference_crop_v001.png` est une référence cachée et ne sert pas de décor de jeu.

La pièce demeure en statut brouillon : vérifier son cadrage et la lisibilité du platforming dans Tiled avant approbation.
