# Brief sprites — platforming et interactions Zone 1

À utiliser dans la conversation dédiée aux sprites. Il décrit les besoins issus des plans A01–A10; il ne donne pas lieu à une modification des frames joueur déjà approuvées.

## Échelle et références

- Grille décor : 16 × 16 px. Les frames joueur existantes observées sont en 64 × 64 px RGBA.
- Références à conserver : `assets/sprites/player/normal/` et `assets/sprites/player/ice_armor/`. Garder la silhouette, l’ancrage des pieds et le niveau de détail cohérents.
- Livrer les nouveaux états à part, sans remplacer les frames existantes : feuilles transparentes et exports séparés, avec ordre, durée, point d’ancrage et hitbox documentés.

## 1. Échelle de plateforme

Créer le même comportement pour l’armure classique et l’armure glace : boucle de montée/descente (6–8 frames), prise de l’échelle (2 frames), sortie en haut et lâcher en bas (2 frames chacun). Vue de côté cohérente avec le jeu, mains et bottes lisibles sur les barreaux. Le joueur garde son cadre 64 × 64; l’échelle du décor fait environ 16 px de large. Faire une vraie variante glace assortie à la palette existante, pas une recoloration automatique.

## 2. Interaction réutilisable du joueur

Pour les deux armures, produire une courte animation de face/profil (6–8 frames) : arrêt, main vers le panneau, validation, retour à l’état neutre. Une pose immobile d’attente peut être séparée. Les deux armures déclenchent le même événement logique.

## 3. Objets activables à produire dans les lots décor

Créer des objets distincts avec un langage visuel commun : contrôleur d’ascenseurs A07; contrôleur de portail/verrou; terminal de déverrouillage de missile/capacité; station de recharge/armement du canon plasmique de base. Le personnage réutilise la même animation d’interaction. Le pickup missile peut être au contact si le gameplay le préfère, mais son terminal/étui doit rester lisible comme un objet interactif.

## 4. États du contrôleur d’A07

Prévoir hors tension (écran éteint, ambre faible), interaction en cours (progression cyan), alimenté (cyan stable, pictogramme ascenseur) et refus/porte scellée (ambre). Terminal accessible depuis un palier stable; le point d’ancrage est repéré `CTRL` dans le plan A07 v002.

## 5. Événements à distinguer

Le geste d’interaction est commun, l’événement reste propre à chaque objet : `elevator_power`, `portal_unlock`, `missile_acquired`, `plasma_cannon_charged`. Les barreaux sont des objets du décor; ne pas les dessiner dans le sprite du joueur.
