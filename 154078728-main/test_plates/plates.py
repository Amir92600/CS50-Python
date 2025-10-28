def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # Vérifie la longueur
    if len(s) < 2 or len(s) > 6:
        return False

    # Les deux premiers caractères doivent être des lettres
    if not s[0:2].isalpha():
        return False

    # Vérifie qu’il n’y a pas de caractères non alphanumériques
    if not s.isalnum():
        return False

    # Les chiffres (s’il y en a) doivent être à la fin
    for i, char in enumerate(s):
        if char.isdigit():
            # Le premier chiffre ne peut pas être un zéro
            if char == "0":
                return False
            # Tout ce qui suit doit être des chiffres
            if not s[i:].isdigit():
                return False
            break

    return True


if __name__ == "__main__":
    main()
