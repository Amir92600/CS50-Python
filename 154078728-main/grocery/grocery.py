def main():
    # Initialiser un dictionnaire vide pour stocker les articles et leur quantité
    grocery_list = {}

    # Boucle infinie pour demander des articles à l'utilisateur
    while True:
        try:
            # Obtenir l'article de l'utilisateur
            item = input()

            # Convertir l'article en majuscules pour regrouper
            # les articles (ex: "Apple" et "apple" comptent comme "APPLE")
            item_upper = item.upper()

            # Mettre à jour le dictionnaire
            # Utiliser .get(key, 0) pour obtenir la valeur actuelle (ou 0 si la clé n'existe pas)
            # et y ajouter 1
            grocery_list[item_upper] = grocery_list.get(item_upper, 0) + 1

        except EOFError:
            # L'utilisateur a appuyé sur Ctrl-D
            # Imprimer une nouvelle ligne pour un affichage plus propre
            print()

            # Sortir de la boucle while
            break

        except KeyError:
            # Cette exception ne devrait pas se produire grâce à .get()
            # mais c'est une bonne pratique de l'anticiper
            pass

    # Une fois la boucle terminée, trier les clés (articles) par ordre alphabétique
    sorted_items = sorted(grocery_list.keys())

    # Parcourir la liste triée et afficher la quantité et l'article
    for item in sorted_items:
        # Obtenir la quantité à partir du dictionnaire
        count = grocery_list[item]

        # Afficher au format requis : QUANTITÉ ARTICLE
        print(f"{count} {item}")

# Appeler la fonction main pour exécuter le programme
if __name__ == "__main__":
    main()
