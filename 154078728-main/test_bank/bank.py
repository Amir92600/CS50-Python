def main():
    # Demander à l'utilisateur de saisir le message d'accueil
    # On suppose que l'utilisateur ne saisit pas d'espace de début,
    # mais on supprime l'espace de fin si présent pour la propreté.
    greeting = input("Greeting: ").strip()

    # Obtenir la valeur en utilisant la fonction value
    fee = value(greeting)

    # Afficher le montant dû
    print(f"${fee}")

def value(greeting):
    """
    Détermine le montant des frais de bienvenue en fonction du message d'accueil.

    Args:
        greeting (str): Le message d'accueil saisi par le client.

    Returns:
        int: Les frais de bienvenue (0, 20 ou 100).
    """
    # Convertir en minuscules pour traiter sans distinction de casse
    normalized_greeting = greeting.lower()

    # Cas 1 : Commence par "hello" (0 $)
    if normalized_greeting.startswith("hello"):
        return 0

    # Cas 2 : Commence par "h" mais pas par "hello" (20 $)
    elif normalized_greeting.startswith("h"):
        return 20

    # Cas 3 : Ne commence pas par "h" (100 $)
    else:
        return 100

if __name__ == "__main__":
    main()
