def main():
    # Demander à l'utilisateur de saisir du texte
    word = input("Input: ")

    # Afficher le résultat de la fonction shorten
    print(f"Output: {shorten(word)}")

def shorten(word):
    """
    Supprime toutes les voyelles (A, E, I, O, U), qu'elles soient en majuscules ou minuscules,
    d'une chaîne donnée.
    """
    # Définir l'ensemble des voyelles (en majuscules pour simplifier la comparaison)
    vowels = "AEIOUaeiou"

    # Créer une nouvelle chaîne en excluant les voyelles
    new_word = ""
    for char in word:
        # Si le caractère N'EST PAS une voyelle, l'ajouter à la nouvelle chaîne
        if char not in vowels:
            new_word += char

    return new_word

if __name__ == "__main__":
    main()
