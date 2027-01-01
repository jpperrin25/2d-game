# ORPHEUS V2 — direction artistique et contrat d'intégration

Illustrations originales pour le jeu personnel ORPHEUS, distinctes de toute franchise.
Sources de conception internes : bible narrative du 2 novembre 2026, GDD
`Project_Metroidvania_GDD_Cahier_des_Charges_v1.pdf` et fiches des ennemis.
Les images de production V2 sont de nouvelles créations et ne reproduisent pas les
personnages, silhouettes, cartes, interfaces, musiques ou décors d'un jeu existant.
Aucune ressource externe ou musique récupérée.

## Ambiance et lisibilité
- Art 2D rétro-moderne, rendu sombre, peinture atmosphérique et silhouettes franches.
- Deux univers, l'industrie humaine et la biologie minérale alien, se confondent
  progressivement à mesure que le joueur descend vers le Réseau.
- Les arrière-plans sont uniquement décoratifs et ne contiennent ni géométrie
  interactive ni collision. Le moteur apporte les obstacles et cibles lumineux.
- Le joueur et les cibles gardent un contraste fort par rapport aux fonds ;
  régler la modulation des fonds si nécessaire. Décalage de caméra (parallaxe)
  subtile : 0,08 à 0,15 de la vitesse horizontale, sans répétition visuelle agressive.
- L'éclairage de la scène, les particules et les flashes d'impact renforcent
  le mouvement ; aucun effet ne doit masquer les télégraphes de boss.

## Palette / lecture par biome
| Fond | Ambiance | Couleurs de gameplay recommandées |
|---|---|---|
| arrival.webp | Station de transfert, laboratoires, métal froid, balises d'urgence | bleu acier, cyan froid, ambre |
| organic.webp | Nacre, cavités, membranes et filaments lumineux | vert océan, indigo, vert nacré |
| cryo.webp | stockage cryogénique, givre et conduites gelées | bleu glacier, violet, blanc froid |
| core.webp | cathédrale vivante, réseaux hybrides et anneaux | prune, rouge sombre, magenta, or |

## Sprites de jeu
Profil droit du spécialiste d'exploration, silhouette originale (céramique ivoire,
graphite, cuivre, casque scellé/cyan). Les sprites de boss conservent les formes
de la bible : Kérak organisme arachnéen nacré, Aeralith vol aquatique aérien,
L'Écho coeur-réseau techno-organique. Les textures alpha sont cadrées et
préparées pour une mise à l'échelle indépendante de la hitbox. Les sprites
uniques sont des poses de base, pas un jeu complet d'animations. Les comportements
et transitions restent gérés par le moteur.

Les visuels d'interface vectoriels ont un style lapidaire, contrasté et indépendant
de la couleur seule. Les contours servent à la lecture des petites dimensions.

## Provenance
Créations générées pour ce projet via le générateur d'images intégré, puis
optimisées/cadrées pour usage Godot ; visuels vectoriels maison. Aucune source
graphique tierce incorporée. Inventaire de production généré à partir des fichiers
effectivement présents dans ASSET_MANIFEST.md.
