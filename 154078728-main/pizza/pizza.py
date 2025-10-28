import sys
import csv
from tabulate import tabulate


def main():
    # Vérification du nombre d'arguments
    if len(sys.argv) != 2:
        sys.exit("Usage: python pizza.py filename.csv")

    filename = sys.argv[1]

    # Vérification de l'extension
    if not filename.endswith(".csv"):
        sys.exit("Not a CSV file")

    # Lecture du fichier CSV
    try:
        with open(filename, "r", encoding="utf-8") as file:
            reader = csv.reader(file)
            table = list(reader)
    except FileNotFoundError:
        sys.exit("File does not exist")

    # Affichage avec tabulate (format 'grid')
    print(tabulate(table[1:], headers=table[0], tablefmt="grid"))


if __name__ == "__main__":
    main()
