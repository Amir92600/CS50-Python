def main():
    plate = input("Plate: ").strip()
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(s):
    # Vérifie la longueur (entre 2 et 6 caractères)
    if len(s) < 2 or len(s) > 6:
        return False

    # Vérifie que les deux premiers caractères sont des lettres
    if not s[0].isalpha() or not s[1].isalpha():
        return False

    # Vérifie qu'il n'y a pas de ponctuation, d'espaces ou de points
    if not s.isalnum():
        return False

    # Vérifie que le premier chiffre n'est pas un "0"
    first_digit_pos = -1
    for i, char in enumerate(s):
        if char.isdigit():
            first_digit_pos = i
            break

    if first_digit_pos != -1:
        if s[first_digit_pos] == '0':
            return False
        # Vérifie qu'il n'y a pas de lettres après les chiffres
        if not all(char.isdigit() for char in s[first_digit_pos:]):
            return False

    return True

if __name__ == "__main__":
    main()
