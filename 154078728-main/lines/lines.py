import sys
import os

def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python lines.py <filename.py>")

    filename = sys.argv[1]

    if not filename.endswith(".py"):
        sys.exit("Not a Python file")

    if not os.path.isfile(filename):
        sys.exit("File does not exist")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        sys.exit("File not found")

    print(count_code_lines(lines))


def count_code_lines(lines):
    code_lines = 0
    in_docstring = False

    for line in lines:
        stripped = line.strip()

        # Ignore les lignes vides
        if not stripped:
            continue

        # Ignore les commentaires purs
        if stripped.startswith("#"):
            continue

        # Si on est dans une docstring
        if in_docstring:
            # Ferme la docstring si elle se termine ici
            if stripped.endswith('"""') or stripped.endswith("'''"):
                in_docstring = False
            continue

        # Si la ligne commence par """ ou ''' seule → début de docstring
        if stripped.startswith(('"""', "'''")) and not stripped.endswith(('"""', "'''")):
            in_docstring = True
            continue

        # Si c’est une docstring sur une seule ligne ("""texte""")
        if (stripped.startswith(('"""', "'''")) and stripped.endswith(('"""', "'''"))
            and stripped.count('"""') == 2 or stripped.count("'''") == 2):
            # Seule une vraie docstring commence la ligne
            if stripped.startswith(('"""', "'''")) and len(stripped.split()) == 1:
                continue
            # sinon, c’est du code avec triple quotes, donc compte-le
            else:
                code_lines += 1
                continue

        # Tout le reste est du code exécutable
        code_lines += 1

    return code_lines


if __name__ == "__main__":
    main()
