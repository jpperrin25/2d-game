# ORPHEUS — Néréide-7, Lost Signal
## Audit initial et direction V2 — 1er janvier 2027

### 1. Point de départ vérifié
- Dépôt personnel : jpperrin25/2d-game (public, propriétaire Jean-Philippe Perrin). La copie personnelle existait déjà. La tête distante main a été vérifiée : a326d39131aeb3a4edfdd6a1805ffb9f5365872f.
- La copie de récupération locale possède les références école/main et origin/main sur ce même commit ; la source école est laissée intacte. Aucune nouvelle publication d'artefacts scolaires privés.
- La V1 Java 21 / LibGDX 1.14.2 contient réellement deux salles jouables : A01 laboratoire et A02, Aeralith, déblocage du double saut. Santé, tir, collisions et portes animées existent ; pas de sauvegarde persistante. Le catalogue contient un nombre important de cartes, configurations et assets, mais leur présence ne prouve pas qu'ils sont jouables. Aucun test Java suivi sous core/src/test dans le commit.
- Le dossier local original comporte plusieurs copies aux états différents : MyFirstLibGDXGame_SYNC comportait 710 suppressions, 28 modifications et 9 chemins non suivis ; autres copies ont aussi des changements étudiants. Pas de reset, restauration, déplacement ou suppression. Le rangement consiste à isoler la nouvelle copie ORPHEUS-V2 ; préserver les archives jusqu'à décision explicite.
- Refonte dans feature/orpheus-v2, nouvelle application dans v2/ pendant la migration. Après validation complète, conserver V1 dans une branche/tag de référence, puis mettre la nouvelle version au premier plan sur le dépôt personnel ; ne jamais écraser l'historique ou le dépôt école.

### 2. Canon narratif et ludique retrouvé
Références : Bible Narrative Artistique V1 (2/11/2026), GDD, fiches ORPHEUS ennemis/boss, règles de progression confirmées.
- Néréide-7 : planète isolée ; expédition disparue ; signal « Ne rétablissez pas le contact. Nous ne sommes pas seuls ici. »
- Programme ORPHEUS : interface biologique/énergétique, Le Réseau, expérience de communication bidirectionnelle et catastrophe. ARGOS conserve des archives imparfaites. Dr Elias Venn et Dr Sera Voss sont les voix contradictoires. Le protagoniste est un spécialiste en exploration technologique.
- Intrigue en cinq actes : Le silence, Les expériences, Les traces, La connexion, La vérité. Les indices restent partiels jusqu’au dénouement ; conclusion principale unique, secrets facultatifs.
- Sept ennemis ordinaires canons : Nacre Mite, Glasswing Drifter, Trench Siphon, ORPHEUS Sentinel, Nacre Weaver, Cryo Warden, Resonant Heart. Kérak l'Aranéide-7 débloque la morphose ; Aeralith le Porte-Courant débloque le double saut ; L'Écho sans réponse est le boss final. V2 : boss complémentaires de glace et brise-paroi, à créer et équilibrer.
- Quatre terminaux indépendants : securityKeyA/ascenseurs, portalKeyB/portails, missileKeyC/arsenal énergétique à projectiles limités, plasmaChargeKeyD/plasma chargé. Clés persistantes, distinctes des capacités boss. Endurance du brise-paroi régénérée naturellement.
La bible historique envisageait sept régions et le GDD plusieurs régions proposées ; la V2 démarre avec quatre macro-zones, pas une réduction irréversible de la carte. Les noms et branches supplémentaires restent extensibles.

### 3. Périmètre recommandé
| Région | Intention visuelle et gameplay | Arc |
| --- | --- | --- |
| Complexe d’arrivée | Métal froid, hublots, alarme, corridors de quarantaine | Le silence ; première archive ARGOS |
| Cavités organiques | Bioluminescence nacrée, réseau de membranes et conduits | Les expériences ; morphose et raccourcis |
| Réseau cryogénique | Glace, faisceaux pâles, structures fracturées | Les traces ; protection et passages verticaux |
| Cœur du Réseau | Machines fusionnées aux organismes, énergie pourpre et rouge | La connexion et la vérité ; L’Écho sans réponse |
L'espace narratif s'étend ensuite vers les zones aquatiques, laboratoires secondaires, installations profondes et sanctuaires. Un secret doit apporter une archive, un raccourci ou une amélioration réelle. Pas de remplissage aléatoire.

### 4. Technologie et choix d'architecture
- Godot 4.8 stable, GDScript typé lorsque possible, renderer GL Compatibility sur HP ProBook 8 Go. Moteur portable officiel vérifié par SHA-512 ; version observée 4.8.stable.official.6b1d9928d. Pas de binaire moteur suivi dans Git.
- Alternative LibGDX : intéressante pour l'apprentissage Java mais davantage de code d'outillage d'éditeur, d'animation et de pipeline de contenu. Alternative Unity : plus lourde pour le poste et inutile ici. Godot offre les scènes, physique, shaders, particules, outils de carte et export indépendant.
- Principes : scène joueur réutilisable, simulation de physique au tick fixe, rendu découplé, états ennemis/boss et télégraphes, données monde séparées, graphe d'accès, sauvegarde versionnée, test de l'accessibilité des zones. La V2 initiale peut employer des plateformes programmatiques ; TileMapLayer et éditeur de salles constituent l'évolution de production, pas une promesse de fonctionnalité déjà codée.
- Extension de zone : nouvel identifiant unique dans registre ; palette et décor ; salles, géométrie, sorties et points d'arrivée ; conditions d'accès déclaratives ; récompenses, archives, secrets et ennemis ; ajout des tests du graphe, du trajet de retour et de la sauvegarde. Aucun switch géant sur les zones dans le moteur.
- Cibles PC Linux/Windows ; export web optionnel, non affirmé avant recette. Prise en charge manette et remappage à valider.

### 5. Référence de rythme et qualité
Metroid Dread (Nintendo Switch, 2021) inspire la clarté des contrôles, l'agilité, les capacités qui recontextualisent les anciens chemins, la navigation et la qualité des transitions. Ce sont des principes généraux ; aucune reproduction de personnages, musique, graphismes, cartes, dialogues, créations identifiables ou code. La direction est originalement ORPHEUS, plus froide, organique et scientifique. Sources : https://www.nintendo.com/fr-fr/Jeux/Jeux-Nintendo-Switch/Metroid-Dread-1987653.html ; https://metroid.nintendo.com/dread/fr/news/metroid-dread-report-vol-3/ ; https://metroid.nintendo.com/dread/news/metroid-dread-report-vol-10/ ; https://docs.godotengine.org/en/stable/tutorials/2d/2d_lights_and_shadows.html ; https://godotengine.org/download/linux/.

### 6. Qualité par étapes, et publication
1. Socle jouable : déplacement, combat, transitions, quatre macro-zones, accès/revenir, sauvegarde, victoire/défaite, première conclusion. Tests du graphe et parcours complet.
2. Direction artistique : quatre fonds originaux, silhouette de joueur originale, contrastes/animations/FX lisibles, HUD propre. Aucun asset externe sans droit vérifié ; pas de musique protégée.
3. Vertical slices : développer chaque zone (plusieurs salles, mini-boss, secrets), équilibrage des combats, exploration, manette et accessibilité.
4. Recette : lancement headless + graphique sur HP, sauvegarde/reprise, traversée des gates, secrets, boss et fin de partie ; performance et export Linux/Windows mesurés. Rapport de ce qui est réellement validé.
5. Version personnelle : sauvegarder la V1, commit/branche V2, PR et main uniquement si recette suffisante. Portfolio : actualiser moteur, périmètre et images de jeu réelles ; conserver attribution du projet V1 fait en binôme. Ne pas annoncer de contenu ou plateforme non testé.
