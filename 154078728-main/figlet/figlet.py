import sys
import random
from pyfiglet import Figlet

def main():
    # Initialiser Figlet
    figlet = Figlet()

    # Obtenir la liste de toutes les polices disponibles
    font_list = figlet.getFonts()

    # Variable pour stocker la police choisie
    chosen_font = ""

    # --- 1. Gérer les arguments de ligne de commande ---

    # Cas 1 : Zéro argument (police aléatoire)
    if len(sys.argv) == 1:
        # Choisir une police au hasard dans la liste
        chosen_font = random.choice(font_list)

    # Cas 2 : Deux arguments (police spécifique)
    elif len(sys.argv) == 3:
        # Récupérer le drapeau (flag) et le nom de la police
        flag = sys.argv[1]
        font_name = sys.argv[2]

        # Valider les arguments
        # Le drapeau doit être '-f' ou '--font' ET la police doit exister
        if (flag == "-f" or flag == "--font") and (font_name in font_list):
            chosen_font = font_name
        else:
            # Si le drapeau est mauvais OU si la police n'existe pas
            sys.exit("Invalid usage")

    # Cas 3 : Nombre incorrect d'arguments (ni 0, ni 2)
    else:
        sys.exit("Invalid usage")

    # --- 2. Définir la police et demander l'entrée ---

    # Définir la police choisie (soit aléatoire, soit spécifiée)
    figlet.setFont(font=chosen_font)

    # Demander le texte à l'utilisateur
    try:
        text = input("Input: ")
    except EOFError:
        print() # Quitter proprement sur Ctrl-D
        sys.exit(0)

    # --- 3. Afficher le résultat ---

    # Générer et afficher l'art ASCII
    print(figlet.renderText(text))


# Appeler la fonction main
if __name__ == "__main__":
    main()
