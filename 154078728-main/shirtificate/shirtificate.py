from fpdf import FPDF

def main():
    # Demander le nom de l'utilisateur
    name = input("Name: ").strip()
    if not name:
        print("You must enter a name.")
        return

    # Créer une instance FPDF
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=False)  # éviter un saut de page automatique
    pdf.add_page()

    # Définir la police pour le titre
    pdf.set_font("Arial", "B", 24)
    pdf.set_text_color(0, 0, 0)  # noir
    # Ajouter le titre centré en haut
    pdf.cell(0, 20, "CS50 Shirtificate", align="C", ln=True)

    # Ajouter l'image du t-shirt centrée
    # Assurez-vous que shirtificate.png se trouve dans le même dossier que ce script
    # Taille de l'image adaptée : largeur 120 mm
    pdf.image("shirtificate.png", x=(210-120)/2, y=50, w=120)

    # Ajouter le nom de l'utilisateur sur le t-shirt
    pdf.set_font("Arial", "B", 20)
    pdf.set_text_color(255, 255, 255)  # blanc
    # La position y dépend de l'image du t-shirt ; ajuster selon votre image
    y_position = 110
    pdf.set_xy(0, y_position)
    pdf.cell(0, 10, name, align="C")

    # Sauvegarder le PDF
    pdf.output("shirtificate.pdf")
    print("shirtificate.pdf generated successfully!")

if __name__ == "__main__":
    main()
