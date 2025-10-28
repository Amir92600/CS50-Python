import inflect

def main():
    # Initialiser le moteur inflect
    p = inflect.engine()

    # Initialiser une liste vide pour stocker les noms
    names = []

    # Boucle infinie pour demander des noms à l'utilisateur
    while True:
        try:
            # Obtenir le nom de l'utilisateur (sans prompt)
            name = input()
            names.append(name)

        except EOFError:
            # L'utilisateur a appuyé sur Ctrl-D

            # Imprimer une nouvelle ligne pour un affichage propre
            print()

            # Quitter la boucle
            break

    # Le prompt garantit au moins un nom
    if names:
        # Formater la liste des noms
        name_list_str = p.join(names)

        # Afficher la phrase d'adieu finale
        print(f"Adieu, adieu, to {name_list_str}")

# Appeler la fonction main
if __name__ == "__main__":
    main()
