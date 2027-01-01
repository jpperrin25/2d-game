# ORPHEUS V2 — Armure X-NE7, mouvement (révision profondeur)

Nouvelle direction artistique originale, créée le 1 janvier 2027 pour le jeu ORPHEUS : exoarmure de recherche lourde graphite et céramique ivoire, asymétrie protectrice, visière étroite cyan, émetteur énergétique fictif intégré à l'avant-bras. Aucun personnage ni asset commercial repris. Le prototype antérieur est conservé dans l'historique Git.

Une planche transparente originale de 1254 × 1254 pixels contient huit poses de mouvement distinctes (avec une ancienne pose de repos non retenue). La pose de repos/visée a été créée séparément d'après cette planche originale pour mieux conserver l'émetteur à l'horizontale. Les neuf poses ont été recadrées et normalisées en 128 × 128 RGBA; alignement du torse vers x=65; sol vers y=121; les pieds sont relevés volontairement dans les poses aériennes. Les neuf images sont visuellement distinctes et ont été redécodées et vérifiées, sans pixels de silhouette coupés aux bords. 
| Sprite | Bas prévu | Boîte alpha |
|---|---:|---|
| player.png | 121 | 25, 7, 110, 121 |
| player_run_01.png | 121 | 10, 15, 103, 121 |
| player_run_02.png | 121 | 19, 30, 107, 121 |
| player_run_03.png | 112 | 12, 6, 107, 111 |
| player_run_04.png | 121 | 4, 18, 104, 121 |
| player_run_05.png | 121 | 9, 33, 108, 121 |
| player_run_06.png | 112 | 3, 6, 104, 112 |
| player_jump.png | 104 | 13, 19, 113, 104 |
| player_land.png | 121 | 21, 47, 109, 121 |
Les fichiers WebP runtime sont des transcodages sans perte des PNG source. Le cycle de course comporte six poses, avec une pose de saut et une pose d'atterrissage; les autres actions spéciales ne constituent pas encore des cycles entièrement illustrés.
