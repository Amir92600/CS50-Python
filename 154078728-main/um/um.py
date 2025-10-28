import re
import sys

def main():
    print(count(input("Text: ")))

def count(s):
    """
    Compte le nombre d'occurrences de "um" comme mot entier, sans distinction de casse.
    """
    # \b = limite de mot ; re.IGNORECASE = insensible à la casse
    matches = re.findall(r"\bum\b", s, re.IGNORECASE)
    return len(matches)

if __name__ == "__main__":
    main()
