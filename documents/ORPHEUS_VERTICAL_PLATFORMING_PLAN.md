# ORPHEUS — plan de platforming vertical et interactions décor

Progression à quatre terminaux et règles d’endurance : voir ORPHEUS_PROGRESSION_RULES.md.

## État du dépôt

La salle A01 reste une salle d’arrivée horizontale en brouillon; elle n’a pas été transformée. Les prochaines cartes verticales seront conçues séparément, après choix du parcours et validation des lots visuels.

- Carte actuelle à préserver : `assets/maps/Zone01_salle01/A01.tmx`.
- Les frames du joueur normal et de l’armure glace sont déjà séparées sous `assets/sprites/player/normal/` et `assets/sprites/player/ice_armor/`.
- Les terminaux muraux existent déjà : contrôleur 48×48 dans `assets/tilesets/production/Zone01/props/terminal_wall_console_3x3_v001.png`, animation 4 états dans `assets/sprites/zone1/animations/objects/terminal_4f/terminal_states_4f_v001.png`.

## Règles de circulation verticale

1. Chaque porte indique clairement son axe : sortie gauche/droite, porte haute ou porte basse. Une transition Tiled doit porter `target_room`, `target_spawn`, `direction` et `return_anchor`.
2. Une trappe/shaft de chute est un volume de transition distinct d’une porte. La zone d’entrée doit être lisible au sol; l’objet `drop_shaft` porte `target_room`, `target_spawn` et `safe_landing`.
3. Les fosses de chute ne doivent pas softlocker le joueur. Prévoir une plateforme d’arrivée, une échelle de retour ou un chemin retour clairement connecté. Les chutes mortelles seront réservées aux zones explicitement signalées.
4. Une échelle est un capteur non solide placé au centre de l’échelle; les plateformes gardent leurs collisions ordinaires. Les tuiles `top_anchor`, `repeatable_middle` et `bottom_foot` peuvent être empilées sans collage du personnage au décor.
5. Le joueur doit pouvoir entrer dans l’échelle depuis une plateforme, monter jusqu’au raccord supérieur et quitter l’échelle au pied. La transition marche/échelle ne doit pas exiger un saut double.
6. Les portes et les descentes relient des salles avec `room_id` et point d’apparition aller/retour. Les portes activées par clé ou terminal ont un état verrouillé visible et un retour valide.

## Tuiles et interactions prêtes

- Première tuile d’échelle 16×16, 3 modules (ancrage haut, segment répétable, pied) : `assets/tilesets/production/Zone01/traversal/ladder_core_v001.png` et `.tsx`. Le PNG est un brouillon visuel à vérifier sur les murs du lot Zone01.
- L’animation normale de terminal existante est regroupée dans `normal/interact/player_terminal_interact_6f_v001.png`; son pendant glace est dans `ice_armor/interact/ice_armor_terminal_interact_6f_v001.png`. Ce sont des planches nommées pour cet usage, assemblées depuis les 6 frames déjà présentes sans redessin.
- La même animation joueur sert aux quatre terminaux à clé : ascenseurs, portails, déblocage du système missiles et déblocage du tir plasma chargé. Le type d’action vient de la propriété Tiled terminal_type, pas d’une animation différente du joueur. Aucun terminal ne recharge l’endurance ou le plasma.
- L’animation de montée d’échelle du joueur reste à produire pour les deux états. Les dossiers d’arrivée et le plan 8 frames sont créés sous `assets/character-pipeline/plans/player_vertical_interactions.json`; aucune frame de marche n’a été recyclée.

## Parcours prototype à dessiner ensuite

Prévoir une salle verticale qui teste un enchaînement complet : porte basse d’entrée → plateforme sûre → échelle continue jusqu’au palier intermédiaire → porte latérale → retour par une descente contrôlée → arrivée sur une plateforme inférieure avec échelle de remontée → terminal d’ascenseur qui ouvre la porte haute. Ajouter une fosse de chute optionnelle avec un point d’arrivée sûr et un itinéraire de retour. Ce parcours est un brief, pas une carte Tiled finale; la géométrie et le chemin exact resteront à valider avant de créer un lot de tuiles complet.
