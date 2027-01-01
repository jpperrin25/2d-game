# ORPHEUS V2.1 — Exploration et atmosphère

Objectif: rendre la traversée ludique et le monde étrange, sans dégrader la lisibilité des collisions ni écraser l'alpha V2 ou les sauvegardes. Rester sur Godot 4.8 Compatibility, cible HP 8 Go. L'approche retenue est une amélioration couche par couche, inspirée de la méthode du Reel de Denis Holc (https://www.instagram.com/reel/DhbFapateJF/); ni portage Three.js, ni copie de la démo rallye ou des assets Metroid. Les techniques 3D ne sont pas toutes pertinentes: ombres de contact peintes, matière procédurale, parallax, particules, faux rayons et colorimétrie sont légers en 2D; éclairage normal/speculaire complexe reste optionnel.

- Armure et animations originales: silhouette lisible et puissante, visière distincte, émetteur fictif, pas de copie de Samus.
- Plateformes: chemins graduels de difficultés, sauts précis, échelles et grappin progressif, conservation des portes, modules et sauvegardes existants.
- Profondeur: silhouettes et textures par biome, câbles et végétation, deux plans indépendants de la collision, contraste suffisant sous l'armure.
- Radar rond en bas à gauche: position exacte, topographie de salle réelle, sorties connues et checkpoint, aucune révélation des secrets. Carter entièrement visible même dans une salle longue/haute.
- Récit environnemental: indices propres aux 20 salles, sans exposer la révélation finale prématurément. Les archives restent la preuve; signal sensoriel et inscription physique sont des indices.
- Menu, pause, Game Over: présentation cinématique spécifique à chaque état, fond visible et lisibilité de tous les contrôles clavier/manette.

Critères: tests de gameplay physiques et régression V2, radar sans secrets, contrôles et états UI, capture de scènes originales réellement rendues, résultat versionné sur branche personnelle, V1 intacte.
