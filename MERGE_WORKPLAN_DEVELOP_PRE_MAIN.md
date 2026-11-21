# MERGE_WORKPLAN_DEVELOP_PRE_MAIN

**Projet :** ORPHEUS / NÉRÉIDE-7 — 2D Game  
**Objectif :** Intégrer sélectivement le système de combat de la collègue dans le développement actuel.  
**Priorité absolue :** Préserver le système actuel de sol, de collisions et de transitions entre salles.

---

## 1. CONTEXTE ET RÉFÉRENCES

Worktree actif de référence : `/home/cobras/2DGame_develop_worktree`

Commit identifié lors de l’audit : `47827e5` — `fix: integrate player health with collision system`

Branche observée lors de l’audit : `feature/health-regression-tests`.

Travail de la collègue : `origin/feature/player`, commit `3f5f687` — `feat: implement player health, enemy damage, HUD and respawn system`.

Le développement actuel comprend les collisions Tiled, les conversions de coordonnées Y, les transitions de salles, les spawns TMX multi-ennemis et les animations gérées par `AnimationManager`.

Le travail de la collègue apporte les projectiles plasma, le tir avec F, les dégâts, l’invulnérabilité, le HUD, le Game Over et le redémarrage avec R.

**Les deux architectures sont différentes : adapter les fonctionnalités de la collègue au projet actuel. Ne pas copier ses anciens fichiers intégralement.**

## 2. FONDATIONS À PRÉSERVER

| Élément | Décision |
|---|---|
| `CollisionManager.java` | Conserver la version actuelle et ses conversions Y |
| `MapCatalog.java` | Conserver les conversions de coordonnées et les spawns TMX |
| `GameScreen.java` | Conserver l’architecture actuelle multi-salles |
| `Entity.java` | Conserver la structure actuelle |
| `Enemy.java` | Préserver l’architecture actuelle et `Damageable` |
| `BasicEnemy.java` | Préserver les animations et adapter la physique |
| `AnimationManager.java` | Conserver le système générique actuel |
| Transitions Zone 1 | Ne pas modifier leur fonctionnement |
| Sol et plateformes | Aucun retour en arrière sur les collisions |

Ne pas importer directement les anciennes versions de `CollisionManager.java`, `MapCatalog.java`, `GameScreen.java`, `Player.java`, `Enemy.java` ou `BasicEnemy.java`.

## 3. MATRICE D’INTÉGRATION

### À conserver

- Le système actuel de collisions et les conversions Tiled / LibGDX.
- Les transitions entre salles et le chargement des ennemis depuis les TMX.
- L’architecture multi-ennemis.
- `AnimationManager<EnemyState>` et les cinq états actuels : IDLE, MOVE, ATTACK, HURT, DEATH.
- La logique de mort animée et les limites de patrouille.
- Le système actuel de santé et d’invulnérabilité.

### À adapter

**`BasicEnemy.java`**

Intégrer la gravité, le déplacement vertical, les collisions horizontales et verticales, la détection du sol et les limites de patrouille en utilisant le `CollisionManager` actuel.

Conserver les animations, les cinq états, l’animation de mort et `RENDER_Y_OFFSET = -5`.

**`Player.java`**

Intégrer les fonctionnalités de combat sans supprimer les déplacements, collisions, la santé, l’invulnérabilité ni le positionnement utilisé lors des transitions.

**`GameScreen.java`**

Intégrer projectiles, impacts, dégâts et HUD dans la boucle actuelle. Ne pas remplacer la gestion existante des salles, ennemis, objets ou transitions.

### À ajouter ou intégrer

- `Projectile.java` pour le projectile plasma.
- Tir du joueur avec F.
- Détection des collisions projectile/décor et projectile/ennemi.
- Dégâts aux ennemis et dégâts de contact si compatibles.
- HUD de santé du joueur.
- Game Over et redémarrage avec R si leur adaptation reste compatible.

Les projectiles doivent être désactivés après un impact ou lorsqu’ils sortent de la carte.

## 4. POINTS TECHNIQUES

### Physique des ennemis

`Enemy` possède déjà `gravity`, `jumpStrength`, `onGround` et hérite de `collisionManager` depuis `Entity`. En revanche, le `BasicEnemy` actuel n’applique pas encore la physique verticale.

Intégrer cette physique sans réécrire toute la classe. Vérifier que `GameScreen` continue de fournir le `CollisionManager` actuel à chaque ennemi.

### Santé et redémarrage

La classe `Health` actuelle gère les points de vie, les dégâts, l’invulnérabilité, les soins et la mort, mais ne possède pas de méthode `reset()`.

Si le redémarrage est intégré, ajouter une réinitialisation compatible avec le système actuel, sans supprimer la gestion de l’invulnérabilité.

Le redémarrage doit restaurer la santé, la position et la vélocité du joueur, son état de vie, les ennemis concernés et les projectiles actifs.

### Projectiles

Valeurs de la version auditée, à considérer comme point de départ et non comme paramètres définitifs :

- Vitesse : `450f`.
- Taille : `8f`.
- Dégâts : `1`.

Le projectile doit être créé à la position du joueur, respecter son orientation, avancer dans la bonne direction, détecter les collisions avec le décor et les ennemis, infliger les dégâts une seule fois, puis être désactivé.

### HUD et ennemis

Le HUD affiche la santé du joueur. Ne pas ajouter de barre de vie individuelle aux ennemis ordinaires : ces barres sont réservées aux mini-boss.

## 5. ORDRE DE TRAVAIL

### Étape 1 — Vérifier l’environnement

Avant toute modification :

- Vérifier le dépôt, la branche, le dernier commit et `git status`.
- Identifier les modifications locales existantes.
- Ne supprimer ni écraser aucun travail existant.

Vérifier si `develop-pre-main` existe. Si elle n’existe pas, ne pas changer de branche automatiquement : signaler la situation.

### Étape 2 — Adapter `BasicEnemy`

Intégrer la physique verticale et les collisions. Vérifier que l’ennemi tombe, atterrit sur le sol, ne traverse pas les plateformes, patrouille correctement, conserve ses animations et termine son animation de mort.

### Étape 3 — Intégrer le projectile

Ajouter le projectile plasma et son cycle de vie. Intégrer le tir dans le système actuel du joueur et de `GameScreen`. Vérifier les collisions avec le décor et les ennemis.

### Étape 4 — Intégrer dégâts et santé

Vérifier les dégâts aux ennemis, les dégâts de contact, l’invulnérabilité du joueur et la mort des ennemis. Ajouter `Health.reset()` si nécessaire au redémarrage.

### Étape 5 — HUD et redémarrage

Intégrer le HUD. Ajouter Game Over et le redémarrage uniquement si leur adaptation est compatible avec le fonctionnement actuel.

### Étape 6 — Vérification ciblée

Ne pas engager une campagne de tests disproportionnée. Effectuer uniquement les validations minimales ci-dessous.

## 6. VALIDATIONS MINIMALES

Compilation :

```bash
./gradlew :core:compileJava
```

Vérifications en jeu :

| Vérification | Résultat attendu |
|---|---|
| Chargement A01 | La salle se charge normalement |
| Sol A01 | Le joueur reste correctement sur le sol |
| Plateformes | Les collisions fonctionnent |
| Ennemi | Il tombe puis reste sur le sol |
| Patrouille | L’ennemi reste dans ses limites |
| Tir | Le joueur peut tirer avec F |
| Projectile | Il respecte les collisions du décor |
| Impact | L’ennemi reçoit les dégâts |
| Mort | L’animation de mort se termine |
| HUD | La santé du joueur est affichée |
| Redémarrage | L’état initial est restauré si cette fonction est intégrée |
| Transition A01-A02 | La transition fonctionne toujours |

Ne pas multiplier les tests unitaires sans nécessité. En cas d’échec, corriger le problème identifié et refaire uniquement la vérification concernée.

## 7. INTERDICTIONS ET PRÉCAUTIONS

L’agent ne doit pas :

- Remplacer intégralement `GameScreen.java`.
- Remplacer les conversions de coordonnées actuelles.
- Réintroduire l’ancienne architecture des couloirs supprimés ou les anciens systèmes de collision.
- Supprimer les transitions entre salles.
- Remplacer le système d’animations actuel.
- Réduire le jeu à un seul ennemi codé en dur.
- Écraser les modifications locales.
- Supprimer des assets ou fichiers sans validation.
- Lancer un merge global sans autorisation.
- Créer un commit ou effectuer un push sans autorisation.

Toute modification doit rester ciblée et compatible avec le travail existant.

## 8. CRITÈRES DE FIN

Le travail est prêt lorsque :

1. Le système actuel de sol et de collisions fonctionne toujours.
2. Les ennemis utilisent correctement la physique verticale.
3. Le combat de base fonctionne.
4. Les projectiles interagissent correctement avec le décor et les ennemis.
5. La santé du joueur fonctionne.
6. Le HUD et le redémarrage fonctionnent s’ils ont été intégrés.
7. Les transitions Zone 1 restent opérationnelles.
8. La compilation ciblée passe.
9. L’agent fournit la liste des fichiers modifiés et un résumé des changements.

## 9. COMPTE RENDU ATTENDU

À la fin, l’agent fournit :

- La liste des fichiers modifiés.
- Les fonctionnalités intégrées et celles reportées.
- Le résultat de la compilation.
- Le résultat des vérifications manuelles.
- Les problèmes restant à traiter.
- La confirmation qu’aucun merge, commit ou push n’a été effectué.

Aucune opération Git de publication ne doit être réalisée sans validation explicite.

## 10. PRINCIPE DE TRAVAIL

L’objectif n’est pas de reconstruire le projet, mais de réunir deux travaux complémentaires :

- Le système de déplacement, de sol, de collisions et de transitions développé dans le worktree actuel.
- Le système de combat, de projectiles, de santé et de HUD développé par la collègue.

On conserve les fondations actuelles, on adapte les fonctionnalités nécessaires et on évite les régressions.

**Priorité : intégration propre, rapide, compréhensible et fonctionnelle.**
