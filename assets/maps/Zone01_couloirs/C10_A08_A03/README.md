# C10_A08_A03 — A08 ↔ A03

- Gabarit: **8×14 tuiles** à 16 px; dimensions 128×224 px.
- Direction v003: ascenseur retour — cage étroite, rail cyan, raccourci A07.
- Transition: `return_elevator_shaft` / `short_black`.
- Le sol illustré fait partie du décor peint; la collision reste séparée et masquée. Aucun aplat gris n’est utilisé comme surface visible. Les portes latérales reposent sur la collision du sol.
- C08/C10 référencent l’ascenseur existant dans les salles et ne créent pas de plateforme ou de panneau d’appel supplémentaire. Le raccord aux salles se fait dans l’étape suivante.
