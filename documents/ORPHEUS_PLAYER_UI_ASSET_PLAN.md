# ORPHEUS — plan d’assets attaques, armures et HUD

Règles de clés, terminaux, endurance et capacités : voir ORPHEUS_PROGRESSION_RULES.md.

Les plans d’intake et la pipeline sont en place. Les atlas UI v1 et les deux variantes du brise-paroi sont générés; les planches d’attaque de production restent à compléter depuis des sources avec alpha, grille mesurable et provenance.

## 1. Feuilles d’attaque : une par combattant

Oui, une feuille d’attaque séparée par combattant est la bonne organisation. Elle isole les poses offensives des feuilles de locomotion et permet d’ajuster chaque pattern sans refaire marche/saut. Le lot comporte bien **10 feuilles distinctes** : les 7 ennemis de base (dont les trois prototypes qui avaient été étiquetés boss/miniboss), Kérak et Aeralith comme minibosses, puis L’Écho comme boss final.

Chaque plan est dans `assets/character-pipeline/plans/attacks/<id>.json`; les images source iront dans `assets/character-pipeline/sources/attacks/<id>/`. Une feuille contient une rangée par pattern, découpée en deux rangées de quatre poses (8 frames) : anticipation 1, anticipation 2, engagement, contact 1, contact 2, suivi, récupération vulnérable, retour au repos. La hitbox par défaut est active uniquement aux frames 4–5; elle devra être personnalisée par pattern après les prototypes. Les effets de projectile restent des assets VFX séparés afin qu’on puisse ajuster leur trajectoire et leur durée indépendamment du sprite.

| Personnage | Patterns prévus dans la feuille dédiée | Canvas runtime de référence |
|---|---|---:|
| `aeralith` (miniboss) | wing_sweep, dive_strike, updraft_burst | 256×256 |
| `cryo_warden` (enemy_prototype) | cryo_beam, ground_slam | 128×128 |
| `echo_sans_reponse` (final_boss) | ground_pulse, appendage_sweep, focused_beam, phase_shard_burst | 320×320 |
| `glasswing_drifter` (enemy) | dive_slash | 64×64 |
| `kerak_araignee7` (miniboss) | silk_snare, ball_roll, wall_rebound | 256×256 |
| `nacre_mite` (enemy) | acid_spit | 64×64 |
| `nacre_weaver` (enemy_prototype) | web_snare, pounce | 128×128 |
| `orpheus_sentinel` (enemy) | aimed_burst, sweep_burst | 64×64 |
| `resonant_heart` (enemy_prototype) | pulse_wave, tendril_sweep | 192×192 |
| `trench_siphon` (enemy) | pressure_jet, coil_lunge | 64×64 |

Les contrats sont des plans d’intake, pas des configs exécutables : on génèrera les configs d’extraction exactes après réception des planches sources et mesure de leurs grilles. Le pipeline accepte maintenant une sortie imbriquée `attacks/<pattern>`, ce qui gardera les frames hors des dossiers `idle`, `move`, etc.

## 2. Armures et capacités du joueur

| Set | Type | Sortie prévue | Contrat visuel |
|---|---|---|---|
| Armure de glace | Variante complète du joueur | `assets/sprites/player/ice_armor/` | 17 animations calées sur les mêmes canvas 64×64, pivots et noms que le joueur de base; accents glacier/cyan dans sa DA orange/rouge/verte. Aucun sprite de base n’est remplacé. |
| Module brise-paroi | Capacité visuelle par état | `assets/sprites/player/normal/abilities/wall_breaker/` et `assets/sprites/player/ice_armor/abilities/wall_breaker/` | Deux sets de 32 frames 64×64 : charge, bélier en Morph Ball, impact, récupération et fissure séparée. Consommation d’endurance liée à l’impact seulement. |

Les briefs techniques sont dans `assets/character-pipeline/plans/player_variants/`. Les futures sources seront déposées dans `assets/character-pipeline/sources/player_variants/`. Le miniboss qui récompense l’armure et celui qui récompense le brise-paroi restent à concevoir; leurs visuels ne sont pas produits dans cette passe. L’endurance du brise-paroi se régénère automatiquement dans le temps selon un paramètre du code, sans terminal.

## 3. HUD, inventaire et mini-carte

| Asset | Atlas v1 | État initial / règle de visibilité |
|---|---|---|
| Barre de vie (`health_bar`) | `assets/sprites/ui/hud/health/health_bar_v001.png` | à définir — Découpage visuel segmenté proposé; maximum de vie et nombre de segments restent à décider. |
| Jauge d’endurance (`stamina_bar`) | `assets/sprites/ui/hud/stamina/stamina_bar_v001.png` | locked_empty — Masquée avant l’obtention du brise-paroi; après usage, régénération passive au rythme paramétré dans le code. Aucun terminal de recharge. |
| Jauge armure de glace (`ice_armor_bar`) | `assets/sprites/ui/hud/ice_armor/ice_armor_bar_v001.png` | hidden_locked — Visible après acquisition seulement; décider si elle mesure protection, énergie ou résistance thermique. |
| Mini-carte (`minimap`) | `assets/sprites/ui/minimap/minimap_tiles_v001.png` | à définir — Carte par pièces découvertes; les zones non explorées restent masquées. Emplacement HUD à confirmer sur maquette. |
| Icône arme et compteur missiles (`weapon_missile_panel`) | `assets/sprites/ui/hud/weapons/weapon_missile_atlas_v001.png` | à définir — Le compteur varie de 0 à 4; capacité confirmée comme hypothèse de travail, départ et emplacements de munitions restent à décider. |
| Jauge de charge du rayon plasma (`plasma_charge_meter`) | `assets/sprites/ui/hud/plasma_charge/plasma_charge_bar_v001.png` | hidden_locked — Révélée après la clé utilisée au terminal de déblocage du tir plasma chargé. La charge du tir progresse pendant son utilisation; aucun terminal ne recharge le plasma. |

Le JSON complet avec états, tailles de travail et symboles de carte est `assets/character-pipeline/plans/ui_hud_assets.json`. Les décisions confirmées ici sont : endurance vide/masquée avant le brise-paroi, jauge glace masquée avant acquisition, tir plasma chargé masqué jusqu’au terminal à clé, compteur missiles borné à 0–4. La régénération d’endurance est passive et paramétrée dans le code; il n’y a aucun terminal de recharge plasma ou endurance. La quantité initiale de missiles, le nombre de segments de vie, les couleurs exactes de jauges et l’ancrage écran du HUD restent ouverts à la maquette. La mini-carte n’affiche que les salles découvertes et prévoit portes, ascenseurs, sauvegardes, secrets et salle de boss.

## 4. Prochaines étapes

1. Terminer les cartes et leurs connexions avant l’intégration au jeu.
2. Vérifier la continuité des animations joueur; le set normal a actuellement 7 frames de course et 7 de saut, contre 8 anciennes frames suivies dans Git.
3. Quand les briefs narratifs seront prêts, verrouiller les patterns des ennemis spécialisés et minibosses, puis recevoir leurs planches sources.
4. Intégrer cartes, HUD et animations dans LibGDX après validation des assets et des comptes de frames.
