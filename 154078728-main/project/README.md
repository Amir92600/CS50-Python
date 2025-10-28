# STAR WARS ENCYCLOPEDIA CLI
#### Video : <URL HERE>
#### Description:

## Vue d'ensemble

Star Wars Encyclopedia CLI est une application interactive en ligne de commande qui permet aux fans de Star Wars d'explorer l'univers galactique de manière ludique et éducative. Ce projet utilise l'API publique SWAPI (Star Wars API) pour récupérer des données authentiques sur les personnages, planètes et autres éléments de la saga.

L'application offre quatre fonctionnalités principales : la recherche de personnages avec calcul automatique de leur BMI (Body Mass Index), un quiz interactif pour tester ses connaissances, une comparaison détaillée entre deux personnages, et l'affichage de statistiques sur les planètes de la galaxie.

## Fonctionnalités détaillées

### 1. Recherche de personnages
Cette fonctionnalité permet à l'utilisateur de rechercher un personnage Star Wars en entrant son identifiant (de 1 à 83). Le programme récupère alors les informations suivantes via l'API SWAPI :
- Nom complet du personnage
- Taille en centimètres
- Masse en kilogrammes
- Année de naissance (selon le calendrier BBY/ABY)
- Genre (avec traduction en français)
- BMI calculé automatiquement

La fonction `fetch_character()` gère toute la communication avec l'API, incluant la gestion des erreurs de connexion et des timeouts. La fonction `format_character_info()` transforme les données brutes JSON en un affichage élégant et lisible avec des émojis pour une meilleure expérience utilisateur.

### 2. Quiz interactif
Le mode quiz génère aléatoirement 5 questions basées sur des personnages différents. Pour chaque question, l'utilisateur doit deviner la taille exacte d'un personnage dont le nom est révélé. Ce choix de design a été motivé par le fait que la taille est une information objective et vérifiable, contrairement à d'autres attributs plus subjectifs.

Le système de scoring évalue la performance avec trois niveaux : "Maître Jedi" pour un score parfait de 5/5, "Padawan" pour 3-4 bonnes réponses, et un message d'encouragement pour les scores inférieurs. L'utilisation du module `random` garantit que chaque session de quiz est unique.

### 3. Comparaison de personnages
Cette fonctionnalité permet de comparer côte à côte deux personnages Star Wars. L'utilisateur entre deux identifiants et le programme affiche un tableau de comparaison généré avec la bibliothèque `tabulate`, présentant de manière claire les différences et similitudes entre les caractéristiques physiques et biographiques.

Cette fonction démontre l'utilisation avancée de la manipulation de données structurées et de leur présentation visuelle dans un environnement CLI.

### 4. Statistiques des planètes
Cette section récupère et affiche les informations sur les 10 premières planètes de la base de données SWAPI. Les données incluent le nom de la planète, son climat et sa population. Cette fonctionnalité illustre la capacité du programme à gérer des ensembles de données multiples et à les présenter de manière organisée.

## Architecture du code

### Fichier principal : project.py

Le fichier `project.py` contient 9 fonctions distinctes, chacune ayant une responsabilité claire et unique, suivant ainsi le principe de "single responsibility" :

1. **main()** : Point d'entrée du programme qui affiche le menu principal et gère la navigation entre les différentes fonctionnalités.

2. **fetch_character(character_id)** : Fonction cruciale qui communique avec l'API SWAPI. Elle inclut une gestion robuste des erreurs avec try-except pour capturer les exceptions réseau, les timeouts (fixés à 10 secondes) et les codes de statut HTTP invalides.

3. **calculate_bmi(height, mass)** : Calcule le Body Mass Index selon la formule standard (masse / taille²). Cette fonction inclut une validation extensive des entrées pour gérer les cas où les données sont "unknown" dans l'API, ainsi que les valeurs négatives ou nulles qui causeraient des erreurs mathématiques.

4. **format_character_info(character_data)** : Transforme les données brutes JSON en chaîne de caractères formatée et lisible. Cette fonction intègre également un système de traduction pour convertir les genres anglais en français (male → Masculin, female → Féminin, etc.).

5. **search_character()** : Fonction interactive qui guide l'utilisateur dans la recherche d'un personnage, avec validation de l'input.

6. **star_wars_quiz()** : Implémente la logique complète du quiz, de la sélection aléatoire des questions à l'affichage du score final.

7. **compare_characters()** : Orchestre la comparaison entre deux personnages en récupérant leurs données et en générant un tableau comparatif.

8. **planet_statistics()** : Récupère et affiche les statistiques des planètes dans un format tabulaire.

### Fichier de tests : test_project.py

Le fichier de tests contient 6 fonctions de test qui couvrent les trois fonctions principales requises (et plus) :

1. **test_calculate_bmi()** : Suite de tests exhaustive couvrant les cas normaux, les valeurs limites, les valeurs invalides (zéro, négatif, non-numérique), et un cas réel avec les mensurations de Luke Skywalker.

2. **test_format_character_info()** : Vérifie que le formatage fonctionne correctement avec des données complètes, incomplètes, ou None. Teste également la traduction des genres.

3. **test_fetch_character()** : Utilise `unittest.mock` pour simuler les appels API, testant ainsi les cas de succès (200), d'erreur (404), et d'exception réseau, sans dépendre de la disponibilité réelle de l'API.

4. **test_fetch_character_url()** : Vérifie que l'URL construite pour l'API est correcte.

5. **test_calculate_bmi_edge_cases()** : Tests supplémentaires pour les cas limites extrêmes.

6. **test_format_character_info_special_cases()** : Tests pour les personnages robots (genre n/a) et les dictionnaires vides.

L'utilisation de `@patch` et de `Mock` démontre une compréhension avancée du testing en Python, permettant de tester le code de manière isolée sans dépendance externe.

## Choix de conception

### Pourquoi l'API SWAPI ?
J'ai choisi SWAPI car elle est gratuite, bien documentée, ne nécessite pas d'authentification, et fournit des données structurées et fiables sur l'univers Star Wars. Cela permet au projet d'avoir du contenu réel et intéressant sans nécessiter de maintenance d'une base de données locale.

### Pourquoi le calcul du BMI ?
L'ajout du calcul de BMI démontre la capacité à traiter et enrichir des données externes avec des calculs personnalisés. C'est une métrique objective qui ajoute une dimension éducative au projet, tout en montrant la maîtrise des opérations mathématiques et de la gestion des erreurs.

### Interface CLI vs GUI
J'ai opté pour une interface en ligne de commande plutôt qu'une interface graphique pour plusieurs raisons : elle est plus adaptée au contexte du cours CS50P, elle est plus facile à tester de manière automatisée, et elle correspond mieux à l'esthétique "technique" associée à l'univers Star Wars (pensez aux terminaux informatiques du Death Star).

### Gestion des erreurs
Une attention particulière a été portée à la robustesse du code. Chaque interaction avec l'API inclut des timeouts pour éviter que le programme ne se bloque indéfiniment. Toutes les entrées utilisateur sont validées avant traitement. Les fonctions de calcul vérifient la validité des données avant d'effectuer des opérations mathématiques.

## Dépendances

Le fichier `requirements.txt` liste trois bibliothèques essentielles :

- **requests** : Bibliothèque standard pour effectuer des requêtes HTTP vers l'API SWAPI
- **pytest** : Framework de testing moderne pour Python, requis par CS50P
- **tabulate** : Pour générer des tableaux ASCII élégants dans le terminal

## Installation et utilisation
```bash
# Installation des dépendances
pip install -r requirements.txt

# Exécution du programme
python project.py

# Exécution des tests
pytest test_project.py
```

## Améliorations futures possibles

Avec plus de temps, plusieurs fonctionnalités pourraient être ajoutées :
- Cache local des données pour réduire les appels API
- Export des résultats en JSON ou CSV
- Mode bataille où deux personnages s'affrontent selon leurs stats
- Intégration de données sur les vaisseaux et véhicules
- Système de favoris sauvegardé localement
- Graphiques de statistiques avec matplotlib

## Conclusion

Ce projet démontre une maîtrise complète des concepts enseignés dans CS50P : manipulation d'APIs REST, tests unitaires avec mocking, gestion des erreurs, formatage de données, et création d'une application interactive complète. Le code est modulaire, bien documenté, et respecte les bonnes pratiques de développement Python.

Que la Force soit avec vous ! 🌟
