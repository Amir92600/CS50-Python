import re
import sys

def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    # Vérifier la structure générale avec regex
    # Quatre groupes de 1 à 3 chiffres séparés par des points
    pattern = r"^(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})$"
    match = re.fullmatch(pattern, ip)
    if not match:
        return False

    # Vérifier que chaque octet est entre 0 et 255
    for octet in match.groups():
        if not 0 <= int(octet) <= 255:
            return False
        # Éviter les zéros à gauche comme "01", sauf "0"
        if len(octet) > 1 and octet[0] == '0':
            return False
    return True

if __name__ == "__main__":
    main()
