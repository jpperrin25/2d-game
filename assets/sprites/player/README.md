# États visuels du joueur

Les animations sont regroupées par état du même personnage :

- `normal/` contient les frames du joueur en armure normale, chargées par défaut.
- Les capacités qui modifient leur apparence sont rangées sous leur état : `normal/abilities/wall_breaker/`.
- Les planches à la racine restent des sources/références; elles ne sont pas toutes des frames runtime.

L'index `player_states.json` décrit l'état normal. Le chargeur actuel sélectionne l'état normal par défaut. Les sources d'origine et les variantes générées sont conservées séparément.