# Zone 1 — reprise des essais gameplay dans Render

## État de départ

- Les cartes des salles A01–A10 sont dans `assets/maps/Zone01_salleXX/AXX.tmx`; elles utilisent une grille de 16 px et conservent leurs dimensions spécifiques.
- Les couloirs avec leur propre carte sont C01, C02, C03, C05 et C09 dans `assets/maps/Zone01_couloirs/`. C04 et C06 sont des passages directs; C07/C08/C10 sont des transferts représentés par les salles et les stations d’ascenseur.
- Les références visuelles et les layouts de platforming restent séparés et inchangés. La revue de toutes les salles est `Zone01_TMX_assembly_preview_v008.png`. Pour A10, la comparaison dédiée est `rooms/Zone01_salle10/concept/A10_visual_platforming_review_v009.png`.
- Les portes mécaniques vérifiées ont un appui continu sous toute leur largeur (rapport `ZONE01_DOOR_SUPPORT_AUDIT_v008.json`). La sortie A10 → Zone B se fait par l’arche ouverte à droite (`Exit_2_right`) avec fondu noir et barre de chargement prévue; l’ancre de retour A10 est `A10_FromZoneB_Return`.
- Les données TMX ont été vérifiées structurellement. Les sensations de déplacement et les transferts réels ne sont pas encore validés.

## Séquence de test

1. **Départ A01 :** apparition près de la capsule; course, saut simple, collision avec le sol et les plateformes; sortie vers A02.
2. **Route de départ :** jouer A02–A06 avec les capacités de base et l’échelle normale/glace. Vérifier les portes au sol ou sur leurs paliers, les chutes, les arrivées, et que les trous restent franchissables ou volontairement mortels selon le plan. Aucun morph ni double saut ne doit être requis sur la route principale.
3. **Carte d’accès et salle de commande :** récupérer la clé de sécurité dans A02, atteindre le terminal A07 et confirmer que l’alimentation des ascenseurs dépend de son interaction.
4. **Ascenseurs :** appeler les ascenseurs existants dans A08/A09 et A08/A03, vérifier départ/arrivée, position du joueur, panneaux, collisions du plateau et retour. Les références C08/C10 ne créent pas de deuxième plateforme ou panneau.
5. **Transitions :** tester A01↔C01↔A02, A02↔C02↔A03, A03↔C03↔A04, A03↔C04↔A05, A05↔C05↔A06, A06↔C06↔A07, A07↔C07↔A08 et A09↔C09↔A10. Les sorties et ancres sont reliées dans les TMX; le runtime doit encore appliquer les fondus et placer le joueur correctement. Les passages ouverts restent sans écran noir.
6. **Sortie de Zone 1 :** traverser A10 jusqu’à la grande arche à droite et confirmer l’écran de chargement avec barre vers Zone B. Au retour, utiliser la sortie de grotte cassée du mur gauche de Zone B et vérifier l’arrivée sur `A10_FromZoneB_Return`. Si Zone B n’est pas encore chargée, relever le point d’arrivée manquant.

## À noter pour chaque anomalie

Indiquer la salle et le point de départ, les touches utilisées, l’endroit où le joueur se trouvait, le résultat attendu et le résultat observé. Ajouter une capture si possible. Ne pas corriger les coordonnées au hasard pendant la session de test : ces observations serviront à faire une révision ciblée des TMX.

## Critères de validation

La passe est concluante quand le jeu charge les cartes, les collisions suivent visuellement sols et plateformes, les sauts principaux passent avec le saut simple, les échelles fonctionnent avec les deux armures, chaque porte a un appui et une arrivée jouable, et les interactions A07/C08/C10 conduisent au bon palier. Les sorties vers une zone non encore intégrée peuvent rester en attente, mais leur déclencheur ne doit pas envoyer le joueur dans le vide.
