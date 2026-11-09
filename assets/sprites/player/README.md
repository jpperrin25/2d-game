# États visuels du joueur

Les animations sont regroupées par état du même personnage :

- `normal/` contient les frames du joueur en armure normale, chargées par défaut.
- `ice_armor/` contient les 17 animations du même personnage avec l’armure de glace.
- Les capacités qui modifient leur apparence sont rangées sous leur état : `normal/abilities/wall_breaker/` et `ice_armor/abilities/wall_breaker/`.
- Les planches à la racine restent des sources/références; elles ne sont pas toutes des frames runtime.

L’index `player_states.json` décrit les deux états. Le chargeur actuel sélectionne l’état normal par défaut; l’armure de glace n’est pas encore sélectionnée par le jeu. Les sources d’origine et les variantes générées sont conservées séparément.
