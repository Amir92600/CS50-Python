# Liste des mois en format textuel
MONTHS = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

def main():
    # Boucle infinie pour redemander la date si elle est invalide
    while True:
        try:
            # Demander la date à l'utilisateur et nettoyer les espaces blancs
            date_input = input("Date: ").strip()

            # Initialiser les variables
            month, day, year = 0, 0, 0

            # --- CAS 1 : Format MM/DD/YYYY (ex: 9/8/1636) ---
            if "/" in date_input:
                parts = date_input.split("/")

                # S'assurer qu'il y a 3 parties
                if len(parts) != 3:
                    continue # Recommence la boucle

                month = int(parts[0])
                day = int(parts[1])
                year = int(parts[2])

            # --- CAS 2 : Format "Month DD, YYYY" (ex: September 8, 1636) ---
            elif "," in date_input:
                # Remplacer la virgule et séparer par les espaces
                # .split() gère automatiquement les espaces multiples
                parts = date_input.replace(",", "").split()

                # S'assurer qu'il y a 3 parties
                if len(parts) != 3:
                    continue # Recommence la boucle

                # Extraire le jour et l'année
                day = int(parts[1])
                year = int(parts[2])

                # Trouver le numéro du mois (ex: "September" -> 9)
                # .index() renvoie l'indice (0-11), donc on ajoute 1
                month_name = parts[0]
                month = MONTHS.index(month_name) + 1

            else:
                # Le format n'est ni l'un ni l'autre
                continue # Recommence la boucle

            # --- Validation ---
            # Vérifier si le mois est valide (1-12)
            if not (1 <= month <= 12):
                continue # Recommence la boucle

            # Vérifier si le jour est valide (1-31)
            if not (1 <= day <= 31):
                continue # Recommence la boucle

            # --- Sortie ---
            # Si toutes les vérifications passent, formater et afficher
            # :02 ajoute un zéro non significatif (padding)
            print(f"{year}-{month:02}-{day:02}")
            break # Sortir de la boucle while True

        except EOFError:
            # L'utilisateur a appuyé sur Ctrl-D
            print() # Imprimer une nouvelle ligne pour un affichage propre
            break # Sortir de la boucle

        except (ValueError, IndexError):
            # ValueError : échec de int() (ex: "9/8th/1636") ou
            #               échec de MONTHS.index() (ex: "Sep 8, 1636")
            # IndexError : échec de parts[x] (ex: "9/8" ou "September, 1636")
            pass # Recommence la boucle pour redemander

# Appeler la fonction main
if __name__ == "__main__":
    main()
