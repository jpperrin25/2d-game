# Metroidvania

ORPHEUS — Metroidvania 2D

Projet de jeu de plateforme / action en 2D réalisé dans le cadre du module Java d'Epitech, avec Java et LibGDX.

Présentation

Le joueur explore un complexe scientifique de science-fiction, affronte des créatures extraterrestres et débloque de nouvelles capacités pour progresser.

Cette version est une démo jouable composée des salles A01 et A02 :

- A01 — Laboratoire : introduction avec sortie de stase, déplacements, plateformes, trois ennemis et porte de transition animée.

- A02 — Chambre de confinement : affrontement contre le miniboss Aeralith, dont la défaite débloque le double saut et permet d'atteindre une sortie surélevée.
Fonctionnalités

- Déplacements, course, saut, accroupissement et tir.

- Animations du personnage selon ses actions.

- Collisions avec le sol et les plateformes définies dans les fichiers Tiled (.tmx).

- Ennemis avec patrouille, points de vie, dégâts et réapparition lors du retour dans A01.

- Miniboss Aeralith : déplacement aérien, préparation, plongeon, phase de vulnérabilité et dégâts au contact.

- Déblocage du double saut après la victoire contre Aeralith.

- Transitions entre les salles et portes animées.

- Interface affichant la santé du joueur et système de réapparition.

Progression : aucune sauvegarde de partie. La progression et la victoire contre le boss sont conservées pendant la session, puis réinitialisées au redémarrage du jeu.

Commandes
Action	Touche
Déplacer le personnage	Flèches gauche / droite
Courir	Maj gauche (Shift)
Sauter / double sauter (après déblocage)	Espace
Tirer	F
Réapparaître après une mort	R


L'accroupissement est également disponible via le contrôleur du joueur.

Prérequis

- JDK 21

- Un système compatible avec le backend de bureau LibGDX / LWJGL3
Le projet inclut le Gradle Wrapper : il n'est pas nécessaire d'installer Gradle séparément.

Installation et lancement

Depuis la racine du dépôt :

./gradlew lwjgl3:run
Pour vérifier uniquement la compilation Java :

./gradlew core:compileJava

Sous Windows, utiliser gradlew.bat à la place de ./gradlew.

Organisation du projet

assets/                      Cartes TMX, images, sprites et animations

core/src/main/java/         Logique du jeu Java
  com/metroidvania/

    characters/             Joueur, ennemis et miniboss

    animation/              États et gestion des animations

    combat/                 Projectiles

    doors/                  Portes animées

    physics/                Collisions

    screens/                Écran de jeu et déroulement de la partie

    world/                  Chargement et rendu des cartes

lwjgl3/                     Lanceur de la version bureau

État de la démo

Cette version représente un premier niveau jouable, et non un jeu complet. Certains éléments visuels, notamment l'alignement et les transitions graphiques des panneaux des portes d'A02, restent perfectibles. Les fonctionnalités de combat, de déplacement et de progression sont prioritaires dans cette livraison.
Réalisation
Projet étudiant réalisé en binôme dans le cadre d'Epitech.