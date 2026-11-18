# ORPHEUS — règles de progression confirmées

## Quatre déblocages par clé et terminal

La carte contient quatre terminaux physiques réutilisant le même visuel de contrôleur et la même animation joueur d’interaction. Chaque terminal a sa propre clé, son propre type et un déblocage permanent :

| Clé | Terminal | Déblocage |
|---|---|---|
| securityKeyA | Commande ascenseurs | elevatorsUnlocked |
| portalKeyB | Commande portails | portalsUnlocked |
| missileKeyC | Console armurerie | missilesUnlocked |
| plasmaChargeKeyD | Console de puissance | chargedPlasmaUnlocked — tir plasma chargé du canon de base |

La clé est trouvée avant d’activer le terminal correspondant. Le terminal reste verrouillé sans sa clé. Les clés sont des drapeaux persistants, conformément au modèle booléen déjà fourni; l’activation ne les consomme pas. Le type d’objet Tiled détermine le résultat avec terminal_id, terminal_type, required_key et unlock_event.

Le déblocage du système missiles est distinct des munitions : capacité prévue de quatre, puis munitions trouvées dans des emplacements de carte. Le terminal plasma débloque une capacité de tir chargé; il ne recharge pas une réserve et il n’existe aucune station de recharge plasma.

## Endurance

L’endurance sert à l’impact du brise-paroi. Elle se régénère automatiquement avec le temps selon un taux paramétrable dans le code (staminaRegenPerSecond, valeur à régler). Aucun terminal ne la remplit. Les capacités et le taux exact restent à équilibrer.

## Récompenses des boss

Les récompenses de miniboss sont une progression indépendante des quatre terminaux : Morph Ball après Kérak et double saut après Aeralith. Le boss final ne donne aucune compétence; sa défaite clôt la progression et révèle l’histoire. Les pouvoirs brise-paroi et armure de glace sont des boss futurs distincts, encore à concevoir.

## Hooks préparés dans le code

GameProgress garde les quatre clés et les quatre drapeaux de déblocage séparés, avec une méthode d’activation de terminal qui refuse l’activation si la bonne clé manque. Les méthodes de récompense boss restent séparées. Ces hooks ne signifient pas que les événements d’interaction/combat sont déjà raccordés au gameplay.
