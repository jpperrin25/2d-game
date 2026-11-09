# ORPHEUS / MyFirstLibGDXGame_SYNC — repères du projet

## Emplacements confirmés

- Dossier de travail : `~/pré-msc jean-philippe perrin/2D Game/`
- Projet : `~/pré-msc jean-philippe perrin/2D Game/MyFirstLibGDXGame_SYNC/`
- Sources des planches de référence : `~/pré-msc jean-philippe perrin/2D Game/map/Zone01_salle01/`
- Carte Tiled A01 : `assets/maps/Zone01_salle01/A01.tmx`
- Joueur, état normal : `assets/sprites/player/normal/<animation>/`
- Joueur, état armure glace supplémentaire : `assets/sprites/player/ice_armor/<animation>/`
- Références de tilesets dans le projet : `assets/tilesets/source/`

## Référence Lot 1 copiée

- Original conservé : `~/pré-msc jean-philippe perrin/2D Game/map/Zone01_salle01/Orpheus Industrial Metroidvania Tileset.png`
- Copie du projet : `assets/tilesets/source/Orpheus Industrial Metroidvania Tileset.png`
- Dimensions : 1536 × 1024 pixels, PNG RGBA.
- La planche porte le titre « LOT 1 – TILESET INDUSTRIEL » et annonce une grille de 16 × 16 px.
- Il s'agit d'une planche de conception/référence présentant des familles de modules, pas d'un atlas uniforme prêt à être importé directement dans Tiled. La carte A01 est de 32 × 20 tuiles de 16 × 16 px.

## Structure utile

```text
MyFirstLibGDXGame_SYNC/
├── assets/
│   ├── maps/Zone01_salle01/A01.tmx
│   ├── sprites/player/
│   │   ├── normal/          # animations normales, chargées par défaut
│   │   │   └── abilities/wall_breaker/
│   │   ├── ice_armor/       # état glace supplémentaire, séparé
│   │   │   └── abilities/wall_breaker/
│   │   └── player_states.json
│   └── tilesets/source/Orpheus Industrial Metroidvania Tileset.png
├── core/src/main/java/com/metroidvania/
├── lwjgl3/src/main/java/com/metroidvania/lwjgl3/
├── documents/
└── scripts/
```

Les prochains travaux de création ou de découpe du tileset doivent partir de la référence copiée, sans remplacer les sprites du joueur ni l'original conservé dans `map/Zone01_salle01/`. Les frames normales et glace du joueur restent rangées comme deux états distincts du même personnage.
