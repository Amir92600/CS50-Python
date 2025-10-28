# Importer la bibliothèque emoji
import emoji

def main():
    # 1. Demander à l'utilisateur de saisir un str
    text_input = input("Input: ")

    # 2. Utiliser la fonction emojize de la bibliothèque
    # Le paramètre language='alias' est crucial :
    # il permet à la fonction de reconnaître à la fois les
    # codes standards (ex: ":thumbs_up:") et les
    # alias plus courts (ex: ":thumbsup:")
    emojized_output = emoji.emojize(text_input, language='alias')

    # 3. Afficher le résultat
    print(f"Output: {emojized_output}")

# Appeler la fonction main
if __name__ == "__main__":
    main()
