import random
import sys

def get_positive_int(prompt):
    """
    Demande à l'utilisateur un entier positif jusqu'à ce qu'il en fournisse un.
    """
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            # Si l'entrée est <= 0, la boucle continue
        except ValueError:
            # Si l'entrée n'est pas un entier (ex: 'cat'), la boucle continue
            pass

def main():
    # 1. Demander le niveau (n) jusqu'à obtenir un entier positif
    level = get_positive_int("Level: ")

    # 2. Générer aléatoirement l'entier cible (entre 1 et n, inclus)
    # random.randint(a, b) inclut les deux bornes.
    target = random.randint(1, level)

    # 3. Boucle de devinette
    while True:
        # Demander à l'utilisateur de deviner
        guess = get_positive_int("Guess: ")

        # 4. Comparer la devinette à l'entier cible

        # Si la devinette est inférieure
        if guess < target:
            print("Too small!")

        # Si la devinette est supérieure
        elif guess > target:
            print("Too large!")

        # Si la devinette est correcte
        else:
            print("Just right!")
            sys.exit(0) # Quitter le programme

if __name__ == "__main__":
    main()
