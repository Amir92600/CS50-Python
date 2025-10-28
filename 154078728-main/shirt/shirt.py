import sys
import os
from PIL import Image, ImageOps

def main():
    # Vérifier qu'il y a exactement 2 arguments
    if len(sys.argv) != 3:
        sys.exit("Usage: python shirt.py input output")

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    # Vérifier les extensions
    valid_exts = (".jpg", ".jpeg", ".png")
    input_ext = os.path.splitext(input_path)[1].lower()
    output_ext = os.path.splitext(output_path)[1].lower()

    if input_ext not in valid_exts or output_ext not in valid_exts:
        sys.exit("Files must be .jpg, .jpeg, or .png")

    if input_ext != output_ext:
        sys.exit("Input and output must have the same extension")

    # Vérifier que le fichier d'entrée existe
    if not os.path.isfile(input_path):
        sys.exit(f"Input file {input_path} does not exist")

    try:
        # Ouvrir l'image d'entrée et la chemise
        photo = Image.open(input_path)
        shirt = Image.open("shirt.png")

        # Redimensionner et recadrer l'image d'entrée pour correspondre à la chemise
        photo = ImageOps.fit(photo, shirt.size)

        # Superposer la chemise (avec transparence)
        photo.paste(shirt, (0, 0), shirt)

        # Sauvegarder le résultat
        photo.save(output_path)

    except FileNotFoundError:
        sys.exit("shirt.png not found")
    except Exception as e:
        sys.exit(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
