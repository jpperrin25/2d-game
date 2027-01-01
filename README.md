# ORPHEUS — Néréide-7 / Lost Signal

**V2.3 alpha personnelle · Godot 4.8 · GDScript**

Une station scientifique silencieuse, un réseau organique incompris, des archives contradictoires. ORPHEUS est un metroidvania 2D original dont l'exploration repose sur des capacités, des connexions et le retour dans les anciennes salles.

![Station de surface, capture du moteur Godot](v2/docs/previews/arrival.webp)

## Jouer en ligne

[ORPHEUS dans le portfolio](https://jpperrin25.github.io/html/projet-metroidvania.html#gm-live) — export Web Godot, jeu individuel local au navigateur. Pas de service multijoueur et pas de compte. Clavier/manette ou commandes tactiles (paysage recommandé ; appareil iOS physique non testé).

## Jouer localement

Sur Linux x86_64, depuis ce dépôt :

```bash
./v2/tools/install-godot-linux.sh
./v2/tools/run.sh
```

Le script installe un moteur Godot portable officiel et vérifie son SHA-512. Si Godot 4.8 est déjà installé, on peut ouvrir `v2/project.godot` et lancer F5 directement ou définir `GODOT_BIN`.

- Clavier : Q/D ou A/D/flèches, espace saut, F tir, E interaction, TAB carte, I archives, Esc pause, V audio, Z/S ou Haut/Bas échelles, G maintenu grappin après Basalte.
- Les commandes complètes sont dans le menu principal et la pause. Sur téléphone, sélection automatique ou manuelle du tactile.
- Aucun service cloud ni compte nécessaire pour jouer. Sauvegarde locale ; le jeu ne collecte pas de données.

## Première campagne V2

| État de l’alpha | Contenu |
|---|---|
| Monde | 4 régions, 20 salles connectées ; traversée de 3840 × 780 et puits de 1550 × 1800 |
| Défis | 5 boss, 5 modules, 4 clés/terminaux indépendants, 4 secrets, 20 archives |
| Graphismes | 4 fonds panoramiques originaux, 13 sprites de base, 8 poses de déplacement, 4 matières de terrain, 14 décors à couches, 10 icônes |
| Son | 4 ambiances environnementales et 6 effets originaux, désactivables |
| Systèmes | Combat fictif à trois phases, sept comportements d’ennemis ordinaires, sauts/plateformes, échelles avec sortie naturelle, six conduits Morphose, grappin, guidage, journal, radar, atlas, sauvegarde |

## Recette et extension

```bash
./v2/tools/test.sh
python3 -B v2/tools/world_report.py --output v2/docs/atlas-maps.html
```

Recette automatisée : voir les résultats V2.3 dans le document de validation, dont les tests spécifiques aux phases des boss, aux conduits, aux échelles, au guidage et au tactile. Les tests de moteur simulent des entrées, des interactions et un accès préparé aux salles ; ils ne sont pas un playthrough humain complet. La carte et les captures sont des preuves de l’alpha et non des promesses de produit commercial fini.

Les dossiers [v2/README.md](v2/README.md), [audit et direction](v2/docs/AUDIT-ET-DIRECTION-V2.md), [recette](v2/docs/VALIDATION-ALPHA.md) et [atlas de conception](v2/docs/atlas-maps.html) décrivent l'architecture et la façon d'ajouter un biome, des pièces et des accès depuis le registre de données.

## Historique et limites

La V1 Java/LibGDX a été réalisée en binôme à Epitech. Elle est conservée à l’identique sur [archive/v1-epitech](https://github.com/jpperrin25/2d-game/tree/archive/v1-epitech) ; le dépôt école n’est pas modifié. Cette branche constitue le nouveau chantier personnel, pas la réattribution du travail étudiant.

La V2 est une **alpha jouable** : davantage d'animations image par image pour les créatures et les combats, des terrains plus détaillés, l'équilibrage humain complet, les réglages d’accessibilité et les exports autonomes Linux/Windows sont des chantiers de production. Aucun asset d’un jeu commercial n’a été repris. Voir les documents de provenance dans `v2/assets/`.

Auteur du chantier personnel : Jean-Philippe Perrin. Aucune licence générale de redistribution n'est attribuée par ce document.
