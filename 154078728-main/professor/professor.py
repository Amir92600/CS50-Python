import random
import sys

def main():
    # Obtenir le niveau de difficulté souhaité par l'utilisateur (1, 2 ou 3)
    level = get_level()
    score = 0
    num_problems = 10

    # Boucle principale pour les 10 problèmes
    for _ in range(num_problems):
        # Générer aléatoirement les deux entiers X et Y
        try:
            X = generate_integer(level)
            Y = generate_integer(level)
        except ValueError:
            # Cette erreur ne devrait pas se produire si get_level est correct, mais par sécurité
            sys.exit("Erreur interne : Niveau de difficulté invalide.")

        # Déterminer la bonne réponse
        correct_answer = X + Y

        # Initialiser le compteur d'erreurs pour ce problème
        attempts = 0

        # Boucle pour gérer les tentatives de l'utilisateur (max 3)
        while attempts < 3:
            problem = f"{X} + {Y} = "

            try:
                # Demander la réponse à l'utilisateur
                user_answer = int(input(problem))

                # Vérification de la réponse
                if user_answer == correct_answer:
                    # Bonne réponse : Incrémenter le score et passer au problème suivant
                    score += 1
                    break
                else:
                    # Mauvaise réponse : Afficher "EEE" et augmenter le compteur
                    print("EEE")
                    attempts += 1

            except ValueError:
                # Saisie non numérique
                print("EEE")
                attempts += 1

        # Si l'utilisateur a échoué les 3 tentatives
        if attempts == 3:
            # Afficher la bonne réponse
            print(f"{problem}{correct_answer}")

    # Afficher le score final
    print(f"Score: {score}")


def get_level():
    """
    Invite l'utilisateur à entrer le niveau de difficulté (1, 2 ou 3) et le renvoie.
    Réinvite jusqu'à ce que la saisie soit valide.
    """
    while True:
        try:
            n = input("Level: ")
            level = int(n)
            # Vérifier si le niveau est 1, 2 ou 3
            if 1 <= level <= 3:
                return level
            # Si l'entier est hors plage (ex: 5), la boucle continue
        except ValueError:
            # Si l'entrée n'est pas un entier (ex: 'cat'), la boucle continue
            pass


def generate_integer(level):
    """
    Renvoie un entier non négatif généré aléatoirement avec 'level' chiffres.
    Déclenche une ValueError si 'level' n'est pas 1, 2 ou 3.
    """
    if level == 1:
        # 1 chiffre : [0, 9]
        return random.randint(0, 9)
    elif level == 2:
        # 2 chiffres : [10, 99]
        return random.randint(10, 99)
    elif level == 3:
        # 3 chiffres : [100, 999]
        return random.randint(100, 999)
    else:
        # Déclencher une erreur pour tout autre niveau
        raise ValueError("Niveau doit être 1, 2 ou 3")


if __name__ == "__main__":
    main()
