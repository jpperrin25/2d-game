# Zone 1 — transitions entre salles (proposition à valider)

Les portes s’ouvrent automatiquement quand c’est logique; le joueur n’a pas à appuyer sur un bouton à chaque passage. Les sas fermés et les ascenseurs utilisent un bref écran noir. Le changement de zone par la grande arche A10 utilise un écran de chargement avec barre. Les seuils ouverts à l’intérieur de la Zone 1 enchaînent les salles sans rupture.

Les couloirs horizontaux gardent une hauteur de 8 tuiles (128 px), avec des longueurs propres à chaque liaison. Les passages verticaux gardent une largeur de 8 tuiles et des hauteurs variables; les puits d’ascenseur restent lisibles comme espaces verticaux. Lumière, câbles, conduits, joints et traces d’usure varient selon la fonction.

| Liaison | Passage | Déclenchement | Transition visuelle |
|---|---|---|---|
| A01 → A02 | C01 · Sas pressurisé automatique · 14×8 | Aucune; détecteur de proximité | Fondu noir très bref entre les salles, puis fondu d’entrée. |
| A02 → A03 | C02 · Contrôle d’accès · 18×8 | Aucune; détecteur de proximité | Volet sombre en iris pendant le passage vers la galerie des lecteurs. |
| A03 → A04 | C03 · Escalier vitré des archives · 8×16 | Ouverture automatique à l’approche | Fondu noir bref; arrivée sur le palier haut des archives. |
| A03 → A05 | C04 · Galerie vitrée ouverte · 12×8 | Aucune | Passage caméra continu, sans écran noir. |
| A05 → A06 | C05 · Sas de quarantaine automatique · 20×8 | Aucune; capteur d’approche | Alerte ambre, fermeture du sas derrière le joueur et fondu noir court. |
| A06 → A07 | C06 · Galerie de puissance ouverte · 16×8 | Aucune | Passage continu; l’éclairage de service devient progressivement plus cyan. |
| A07 → A08 | C07 · Galerie des contrepoids · 10×8 | Interaction sur l’ordinateur d’A07 pour alimenter le réseau; la porte C07 s’ouvre automatiquement ensuite. | Porte automatique après activation d’A07; la galerie C07 mène au palier A08. |
| A08 → A09 | C08 · Ascenseur de fret · 8×18 | Interaction au panneau d’appel du palier A08 ou A09, réseau alimenté requis. | Montée dans le puits; bref noir à l’alignement du palier, puis arrivée au quai cargo. |
| A09 → A10 | C09 · Sas de transition · 22×8 | Aucune; détecteur de proximité | Balayage lumineux ambre, ouverture et fondu sombre court; l’acier cède aux racines violettes. |
| A10 → Zone B | Grande arche de grotte ouverte à droite | Entrée dans l’arche | Fondu noir, écran de passage avec barre de chargement, puis arrivée dans Zone B. |
| A08 → A03 | C10 · Ascenseur de retour · 8×14 | Appel interactif aux panneaux A08/A03 après activation d’A07. | Fermeture des portes, bref noir, puis fondu à A03 près de la trappe haute du hub. |

## Variantes de couloir

- C01 a ses joints pressurisés; C02 ses lecteurs et câbles; C03 ses paliers vitrés; C04 reste un passage ouvert; C05 combine hublot scellé et purge.
- C06 est une galerie de puissance traversante; C07 met en scène les contrepoids et reste verrouillé par le contrôleur A07; C08 et C10 sont des puits d’ascenseur de tailles différentes.
- C09 passe progressivement de l’acier aux racines. Le seuil A10 → Zone B reste une grande arche ouverte; l’écran de chargement marque le changement de zone. La sortie de retour de Zone B devra être une brèche de grotte dans le mur gauche, rappelant la forme de l’arche A10.

## Salle de commande A07

Le terminal accessible depuis le sol est le seul déclencheur manuel obligatoire de cette chaîne. Il rétablit les ascenseurs. L’écran indique hors tension en ambre, activation en cours en cyan, puis réseau alimenté en cyan stable. La porte A07 → A08 et les raccourcis d’ascenseur restent verrouillés tant que le contrôleur n’est pas activé.

Les dix décors de liaison disposent d’aperçus et gabarits dédiés v003; les couloirs horizontaux gardent 8 tuiles de haut et des longueurs variées, C03 est un escalier d’archives 8×16, et C08/C10 sont des références de puits sans plateforme dupliquée. Les huit vrais couloirs C01–C07 et C09 sont raccordés aux sorties et ancres d’arrivée dans les TMX; les ascenseurs C08/C10 réutilisent ceux déjà posés dans A08/A09/A03. Les versions précédentes sont sauvegardées. Le runtime des changements de carte, des fondus et des interactions reste à relier et tester dans le jeu. Aperçus: `Zone01_Corridor_TMX_preview_v003.png` et schéma réseau `Zone01_connectivite_couloirs_v004.png`; audit des liens: `ZONE01_CORRIDOR_CONNECTION_AUDIT_v001.json`.


## Passe gameplay à faire

Les cartes et connecteurs sont préparés; les transferts ne sont pas considérés validés en jeu. Suivre [`ZONE01_RENDER_GAMEPLAY_HANDOFF_v001.md`](ZONE01_RENDER_GAMEPLAY_HANDOFF_v001.md) pour la séquence de test dans Render.
