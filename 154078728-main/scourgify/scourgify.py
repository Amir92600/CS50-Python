import sys
import csv

def main():
    # Vérifier le nombre d'arguments
    if len(sys.argv) != 3:
        sys.exit("Usage: python scourgify.py input.csv output.csv")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    # Lire le CSV d'entrée
    try:
        with open(input_file, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            rows = list(reader)
    except FileNotFoundError:
        sys.exit(f"Could not read {input_file}")

    # Préparer le CSV de sortie
    fieldnames = ["first", "last", "house"]
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for row in rows:
            # Extraire last et first depuis "name"
            # Le format est "Last, First"
            last_first = row["name"].split(", ")
            if len(last_first) != 2:
                sys.exit(f"Unexpected name format: {row['name']}")
            last, first = last_first

            # Écrire la ligne dans le CSV de sortie
            writer.writerow({
                "first": first,
                "last": last,
                "house": row["house"]
            })

if __name__ == "__main__":
    main()

