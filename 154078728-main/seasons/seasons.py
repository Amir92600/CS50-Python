from datetime import date
import sys
import inflect

def main():
    birth_input = input("Date of birth (YYYY-MM-DD): ")
    try:
        year, month, day = map(int, birth_input.split('-'))
        birth_date = date(year, month, day)
    except ValueError:
        sys.exit()  # Sortir si le format n'est pas YYYY-MM-DD

    today = date.today()
    delta = today - birth_date
    minutes = delta.days * 24 * 60  # minutes depuis la naissance

    print(number_to_words(minutes))


def number_to_words(n):
    p = inflect.engine()
    # number_to_words sans "and"
    words = p.number_to_words(n, andword="")  # Supprime "and"
    words = words.replace("  ", " ")  # Nettoyer double espaces si nécessaire
    # Mettre la première lettre en majuscule et ajouter " minutes"
    words = words[0].upper() + words[1:] + " minutes"
    return words


if __name__ == "__main__":
    main()
