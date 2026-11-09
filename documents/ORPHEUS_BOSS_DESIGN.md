# ORPHEUS — trois boss canons : gameplay, échelle et art

Statut : première proposition de production, basée sur le GDD v1 et l’échelle actuellement codée. Les trois planches sources ont été générées, les 20 rangées extraites et les contacts signatures revus. Les noms sont des noms de travail. Ces trois rencontres forment le roster canon demandé; les anciens Nacre Weaver, Cryo Warden et Resonant Heart sont conservés comme prototypes d’ennemis, pas comme boss.

## Échelle de référence

Le joueur est actuellement dessiné en 64×64 unités. La fenêtre logique visible fait 512×320 unités, soit environ 8 largeurs de joueur par 5 hauteurs. Les tailles ci-dessous séparent le canvas du sprite, la silhouette utile et la hurtbox : la collision ne doit pas couvrir les effets lumineux ni les appendices décoratifs.

| Rencontre | Biome / progression | Canvas par frame | Silhouette active visée | Arène de boss proposée |
|---|---|---:|---:|---:|
| Kérak, l’Aranéide-7 | Cavernes profondes; récompense Morph Ball | 256×256 | 224×192 hors boule; 160×160 en boule | 768×384, chambre large avec parois grimpables |
| Aeralith, le Porte-Courant | Puits vertical du Réseau; récompense double saut | 256×256 | 240×192, envergure jusqu’à 256 | 768×448, sol et deux corniches accessibles au saut simple |
| L’Écho sans réponse | Cœur énergétique / Sanctuaire ancien; boss final | 320×320 | 288×288; noyau vulnérable ~96×96 | 1024×640, caméra dézoomée en plusieurs temps |

Ces dimensions sont des recommandations pour le prototype. L’arène finale dépasse la fenêtre actuelle et demande un cadrage de combat dédié. Les futures collisions utiliseront une hurtbox centrale stable, une hitbox active courte pendant l’attaque et une hitbox séparée pour la boule de l’araignée.

## 1. Kérak, l’Aranéide-7 — boss Morph Ball

**Silhouette.** Arachnide quadrupède massif, huit pattes articulées, carapace segmentée indigo/vert minéral, poche ambre lumineuse sous le thorax. En défense, elle replie ses pattes et verrouille sa carapace en sphère roulante; cette forme reste lisible comme le motif de Morph Ball du joueur sans copier la planche de référence.

**Combat.** Arène horizontale avec murs grimpables et alcôves de sécurité. Phase 1 : patrouille mur-sol, jet de soie annoncé par la poche qui pulse, puis bond vers la dernière position du joueur. Le joueur apprend à traverser les ouvertures et à tirer dans le thorax après le bond. Phase 2 : l’araignée s’enroule, roule en ligne droite, rebondit sur un mur, puis se déroule étourdie. Les lignes de roulement sont télégraphiées; le joueur peut sauter par-dessus ou utiliser les reliefs. Une série de roulades courtes laisse une fenêtre de vulnérabilité plus longue.

**Lisibilité et taille.** Le corps hors boule fait environ 3× la largeur du joueur; les pattes donnent une silhouette totale de 3,5×3 joueurs. La boule fait 2,5 joueurs de diamètre. Les pattes décoratives ne blessent pas au repos; seuls le bond, le fil et la boule ont des hitboxes actives.

**Récompense.** À la défaite, le noyau libère le module Morph Ball; le hook `GameProgress.onSpiderDefeated()` correspond déjà à cette victoire.

**Rangées prévues.** Idle/guard, crawl, silk snare, pounce, ball roll, uncoil stagger, death.

## 2. Aeralith, le Porte-Courant — boss du double saut

**Silhouette.** Prédateur aérien original à quatre ailes en éventail, abdomen étroit et deux sacs de poussée cyan-ambre. Ses ailes tracent une forme en losange quand il plane; elles se ferment avant les attaques. Palette teal/jade, cyan lumineux et ambre, contour sombre pour rester lisible sur les cavernes.

**Combat.** Combat vertical, mais entièrement gagnable avec le saut simple actuel. Phase 1 : Aeralith plane entre deux corniches, plonge en diagonale et laisse le joueur punir son abdomen lorsqu’il se pose. Phase 2 : balayage horizontal bas (saut simple), puis courant ascendant lent (le joueur peut rester au sol dans une zone sûre). Une attaque de piqué frappe une corniche à la fois, jamais les deux issues. Les ailes repliées et les sacs éteints signalent la fenêtre de vulnérabilité. Après victoire, le joueur reçoit le double saut; les corniches hautes servent alors à une sortie secrète et au retour dans des zones précédentes.

**Taille.** Canvas 256×256, envergure proche de 4 largeurs joueur. La hurtbox suit le thorax/abdomen, pas les extrémités d’ailes. Arène 12 largeurs par 7 hauteurs de joueur, avec deux perchoirs fixes à portée du saut simple.

**Rangées prévues.** Hover/idle, flight reposition, wing sweep, dive attack, stagger/vulnerable, death.

## 3. L’Écho sans réponse — boss final

**Silhouette.** Entité immense mêlant coque minérale, fragments mécaniques et noyau énergétique cyan-ambre. Sa forme change sans devenir clairement animale ou artificielle. Les animations suggèrent une réaction au joueur et aux machines ORPHEUS, sans établir ce qu’est le Réseau.

**Combat.** Arène dédiée avec trois bandes de déplacement. Phase 1 : impulsions au sol et appendice balayé; les télégraphes alternent gauche/droite et laissent une voie sûre. Phase 2 : la coque s’ouvre, le noyau se déplace, et des faisceaux barrent une bande après un délai lisible. Le joueur doit employer Morph Ball pour passer sous certains balayages et le double saut pour franchir les lignes qui occupent le sol. Phase 3 : l’arène se rétrécit visuellement, mais garde une voie d’esquive; les attaques combinent une impulsion, un balayage, puis une courte vulnérabilité du noyau. Les patterns enseignent leur ordre avant d’accélérer.

**Taille.** Canvas 320×320, silhouette jusqu’à 4,5 joueurs de haut; le boss peut occuper près de 60 % de la hauteur visible au cadrage initial. Hurtbox principale de ~96×96 centrée sur le noyau, appendices activés comme hitboxes séparées uniquement pendant les balayages. La caméra commence à 512×320 puis dézoome/élargit progressivement vers une vue de 1024×640; les effets ne doivent jamais masquer le joueur.

**Rangées prévues.** Dormant/wake, phase-one pulse, phase-one sweep, phase transition, phase-two attack, core vulnerable, death.

## Boss futurs — pistes gameplay, pas de production d’art dans ce lot

- **Boss de rupture des murs :** un fouisseur cuirassé marque les parois fragiles avec ses impacts. Le joueur apprend à provoquer sa charge contre des zones fissurées; la récompense serait un module d’impact utilisable en Morph Ball pour ouvrir des murs marqués. Les murs doivent avoir un code visuel et ne pas se confondre avec le décor destructible ordinaire.
- **Boss de l’armure de glace :** une créature cryogénique contrôle des nappes de froid et crée des fenêtres de chaleur sûres. Le combat apprend à gérer le gel du sol et les ralentissements; la récompense pourrait protéger contre le froid ou permettre de traverser des zones cryogéniques. Le choix entre protection thermique inversée et armure de glace reste à arbitrer dans le GDD.

## Production graphique

Les planches sources originales sont dans `assets/character-pipeline/sources/bosses/`. Les configs par rangée sont dans `assets/character-pipeline/configs/boss_*.json`; les frames sont sous `assets/sprites/bosses/<slug>/<animation>/`. Les frames sont en 256×256 pour Kérak et Aeralith, 320×320 pour le final. Le passage à l’échelle joueur 64×64 est prévu au rendu LibGDX plutôt qu’en réduisant les sources boss. Les GIFs, planches de contact, manifests et rapports ont été créés dans les sorties du pipeline. L’art reste candidat jusqu’à validation en jeu. Les trois anciens concepts restent conservés comme prototypes d’ennemis; ils ne sont pas supprimés ni considérés comme boss canons.


## Récompenses et intégration

`GameProgress.onSpiderDefeated()` déverrouille déjà Morph Ball; Kérak est le boss qui devra appeler ce hook. `GameProgress.unlockDoubleJump()` est déjà disponible; la victoire sur Aeralith devra le déclencher. Ces hooks n’ont pas encore été reliés à des événements de combat, car les entités boss/IA ne sont pas implémentées. La progression des capacités est indépendante des quatre terminaux à clé. Kérak déverrouille Morph Ball et Aeralith déverrouille le double saut. L’Écho sans réponse est le boss final : il ne déverrouille aucune compétence; sa défaite conclut le jeu et révèle l’histoire. Les boss futurs du brise-paroi et de l’armure de glace restent à concevoir plus tard.
