# ORPHEUS — proposition d’architecture de progression de la Zone 1

**Statut : concepts de décor A02–A10 archivés; plans de platforming A01–A10 en cours de validation avant extraction des lots.**  
**DA verrouillée :** métal bleu/bleu-gris, sécurité orange/ambre, éclairages cyan. La Zone A reste majoritairement industrielle ; les signes organiques apparaissent d’abord par indices discrets.

## Références de conception

- La bible établit une progression guidée mais interconnectée : voie principale, branches utiles, voies conditionnelles, secrets et raccourcis. Chaque zone doit avoir une identité, des obstacles cohérents avec les compétences et des retours intéressants.
- La carte Super Metroid fournie sert uniquement de référence de lisibilité : régions distinctes, nœuds de sauvegarde, embranchements, portes de capacité, boucles de retour et récompenses. Nous ne reprenons ni son plan exact ni ses personnages, ses noms ou ses salles.
- Pour l’ordre du monde ORPHEUS, cette proposition suit la liste de régions de la section 5.5 de la bible : A arrivée, B cavités organiques, C laboratoire biologique, D réseau aquatique, E secteur cryogénique, F installations profondes, G cœur du phénomène. L’annexe de progression est explicitement un exemple et emploie des noms différents ; elle ne fixe donc pas l’ordre des régions.

## Ordre macro proposé

```mermaid
flowchart LR
  A[Zone A · Complexe d’arrivée] --> B[Zone B · Cavités organiques]
  B --> C[Zone C · Laboratoire biologique]
  C --> D[Zone D · Réseau aquatique]
  D --> E[Zone E · Secteur cryogénique]
  E --> F[Zone F · Installations profondes]
  F --> G[Zone G · Cœur du phénomène]
  B -. Morphose ouvre un conduit de retour .-> A
  D -. Impulsion électrique réactive un raccourci .-> C
  E -. Protection contre le froid ouvre les secteurs gelés .-> F
```

Cette chaîne donne une direction claire, mais chaque région doit avoir au moins une connexion de retour ou une branche facultative quand elle apporte une vraie récompense. Les connexions conditionnelles restent visibles avant d’être franchissables, pour que le joueur se rappelle où revenir.

## Zone A — ordre local des salles

| Ordre | Salle proposée | Rôle de jeu et narration |
|---|---|---|
| A01 | Sas d’arrivée | Salle sûre d’introduction. Entrée à gauche, sortie à droite vers A02, fenêtre panoramique, terminal et quelques éléments industriels. Pas de combat ni de compétence obligatoire. Le premier écran montre l’installation encore lisible. |
| A02 | Contrôle d’accès | Apprentissage des portes, des interrupteurs et du retour court vers A01. Une anomalie est visible derrière une cloison ou une vitre avant la première rencontre hostile. |
| A03 | Nœud des opérations | Premier point de sauvegarde et de recharge, carte locale, puis embranchement vers archives/laboratoire et maintenance. Ce nœud limite les allers-retours et rend les sorties compréhensibles. |
| A04 | Archives et laboratoire de transit | Première trace narrative facultative : rapport incomplet sur une anomalie, sans expliquer l’incident. Une salle latérale récompense l’exploration avec une ressource ou un document. |
| A05 | Couloir de quarantaine | Première rencontre avec une petite créature terrestre. Espace assez large pour lire ses déplacements et apprendre le combat ; la créature est placée là où l’installation semble l’avoir contenue, pas au hasard. |
| A06 | Maintenance | Couloir de service et liaison technique vers la salle des machines. Un conduit étroit et une plateforme haute sont visibles comme futurs raccourcis, sans bloquer la voie principale. |
| A07 | Salle des machines | Le terminal principal rétablit l’accès aux ascenseurs; deux puits et leurs contrepoids rendent l’objectif évident. Cette activation ouvre la liaison verticale et un futur raccourci vers le hub. |
| A08 | Palier des ascenseurs | Premier trajet vertical après le rétablissement électrique. Plusieurs niveaux sont lisibles; une liaison de retour vers A03 pourra raccourcir les trajets. |
| A09 | Dépôt logistique | Zone de fret avec cache facultative et dernier ravitaillement avant le seuil organique. La voie principale mène vers A10. |
| A10 | Seuil des cavités | Sas de transition vers la Zone B. L’acier reste présent côté Zone A tandis que racines, membranes et lueurs apparaissent progressivement au-delà du seuil. |

### Salle A01 assemblée — référence de production

`A01.tmx` est une salle de **48 × 20 tuiles de 16 × 16 px**, soit **768 × 320 px**, avec une caméra de **512 × 320 px**. La nouvelle composition s’inspire du blueprint fourni : capsule de réveil à gauche, grande baie panoramique, terminal animé, vapeur, machines et sortie A02 à droite. Le fond v002 donne le décor d’ensemble; les sprites interactifs restent séparés et les anciennes couches de tuiles restent disponibles comme guides cachés.

A01 est une salle d’arrivée calme. Les nouveaux blockouts donnent à chaque salle une taille et une géométrie propres; trous et plateformes sont indiqués sur une grille de 16 px. La route principale est prévue avec le saut de base, sans capacité non acquise. A04 reste une branche facultative et le terminal d’A07 rétablit l’accès aux ascenseurs. Les lots attendent la validation de ces plans de platforming.

## Concepts visuels et plans de platforming A01–A10

La planche d’ambiance `rooms/Zone01_A02-A10_neuf_visuels_contact_v001.png` présente les neuf références A02–A10. La géométrie de jeu se valide d’abord sur `rooms/Zone01_A01-A10_platforming_layouts_v003.png`; le réseau et ses couloirs sont dans `rooms/Zone01_connectivite_couloirs_v003.png`. Les images d’ambiance ne sont pas des sprites ou fonds de jeu validés. Les quatre lots par salle restent en attente; voir `ROOMS_A02_A10_INDEX.md`.

## Compétences, portes et ennemis

| Capacité de la bible | Région / moment proposé | Règle de placement |
|---|---|---|
| Morphose | Récompense du boss L’Aranéide en Zone B | Montrer en Zone A un conduit trop étroit comme raccourci ou secret de retour. Il ne bloque jamais la sortie initiale. |
| Impulsion électrique | Récompense de La Murène en Zone D | Faire apparaître auparavant un mécanisme inactif et identifiable ; réouverture d’un raccourci vers une région connue après obtention. |
| Protection contre le froid | Récompense du Gardien cryogénique en Zone E | Garder les premières vraies zones froides dans E ; ne pas imposer une protection thermique en Zone A. |
| Double saut, dash, saut mural, protection contre la chaleur, adaptation aquatique | À répartir plus tard avec leurs rencontres et régions | Les capacités restent provisoires dans la bible : ne pas créer de porte principale qui en dépend avant d’avoir défini leur acquisition. |

En Zone A, limiter les créatures visibles et combattues : absence d’ennemi en A01, premier contact prévu en A05, puis une transition organique graduelle à A10. Les nouveaux concepts ne contiennent aucun sprite d’ennemi ou de personnage. Les monstres doivent être liés à la fonction des salles ou à la catastrophe, et les premiers documents doivent susciter des questions plutôt que livrer toute l’histoire.

## Règles de mise en carte

1. Une salle correspond à un fichier Tiled dédié ; les liaisons entre salles sont explicites et nommées.
2. Le chemin principal se lit rapidement. Les branches secondaires donnent une archive, une ressource, un point de vue ou un raccourci concret.
3. Les portes de capacités sont visibles tôt, mais aucune compétence encore non acquise ne bloque la progression initiale.
4. Placer les points de sauvegarde/recharge avant les séquences de combat ou les boss, et les raccourcis près des hubs.
5. Les collisions sont définies par la géométrie jouable, pas déduites automatiquement des sprites décoratifs.
6. Construire l’ensemble d’une salle seulement après validation des pièces nécessaires ; conserver les planches de référence intactes.

## Vérification de dimensions

À 16 px par tuile, la salle A01 de 48 × 20 tuiles fait **768 × 320 px**. La vue caméra reste de **512 × 320 px** à l’échelle logique. Le visuel de kit A01 imprime aussi « 612 × 320 px », valeur incompatible avec sa grille; la source est conservée intacte.

## Transitions de salles et visuels de validation

Les neuf nouvelles ambiances sont réunies dans `Zone01_A02-A10_concepts_v002.png`; leur détail par salle reste dans les dossiers `rooms/Zone01_salleXX/concept/`. Les modes de passage (sas automatique, porte de proximité, ascenseur interactif d’A07, seuil ouvert sans porte) et les changements d’éclairage de couloir sont spécifiés dans `ZONE01_TRANSITIONS.md`. Ces choix restent à valider avant fabrication des quatre lots et intégration dans Tiled.
