import requests
import json
import random
import sys
from tabulate import tabulate


def main():
    """
    Point d'entrée principal du programme Star Wars Encyclopedia.
    Affiche un menu interactif pour explorer l'univers Star Wars.
    """
    print("\n" + "="*50)
    print("🌟  STAR WARS ENCYCLOPEDIA  🌟".center(50))
    print("="*50 + "\n")

    while True:
        print("\n📋 MENU PRINCIPAL:")
        print("1. Rechercher un personnage")
        print("2. Quiz Star Wars")
        print("3. Comparer deux personnages")
        print("4. Statistiques des planètes")
        print("5. Quitter")

        choice = input("\n👉 Votre choix (1-5): ").strip()

        if choice == "1":
            search_character()
        elif choice == "2":
            star_wars_quiz()
        elif choice == "3":
            compare_characters()
        elif choice == "4":
            planet_statistics()
        elif choice == "5":
            print("\n✨ Que la Force soit avec vous! ✨\n")
            sys.exit(0)
        else:
            print("❌ Choix invalide. Réessayez.")


def fetch_character(character_id):
    """
    Récupère les données d'un personnage depuis l'API SWAPI.

    Args:
        character_id (int): L'ID du personnage (1-83)

    Returns:
        dict: Données du personnage ou None si erreur
    """
    try:
        url = f"https://swapi.dev/api/people/{character_id}/"
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            return response.json()
        else:
            return None
    except requests.exceptions.RequestException:
        return None


def calculate_bmi(height, mass):
    """
    Calcule le BMI (Body Mass Index) d'un personnage.

    Args:
        height (str): Taille en centimètres
        mass (str): Masse en kilogrammes

    Returns:
        float: BMI arrondi à 2 décimales, ou None si calcul impossible
    """
    try:
        h = float(height) / 100  # Conversion en mètres
        m = float(mass)

        if h <= 0 or m <= 0:
            return None

        bmi = m / (h ** 2)
        return round(bmi, 2)
    except (ValueError, ZeroDivisionError):
        return None


def format_character_info(character_data):
    """
    Formate les données d'un personnage pour un affichage lisible.

    Args:
        character_data (dict): Données brutes du personnage

    Returns:
        str: Informations formatées du personnage
    """
    if not character_data:
        return "❌ Aucune donnée disponible"

    name = character_data.get("name", "Inconnu")
    height = character_data.get("height", "?")
    mass = character_data.get("mass", "?")
    birth_year = character_data.get("birth_year", "?")
    gender = character_data.get("gender", "?")

    # Traduction du genre
    gender_fr = {
        "male": "Masculin",
        "female": "Féminin",
        "n/a": "Non applicable",
        "hermaphrodite": "Hermaphrodite"
    }.get(gender, gender)

    info = f"\n{'='*50}\n"
    info += f"🎭 NOM: {name}\n"
    info += f"📏 TAILLE: {height} cm\n"
    info += f"⚖️  MASSE: {mass} kg\n"
    info += f"🎂 ANNÉE DE NAISSANCE: {birth_year}\n"
    info += f"⚧️  GENRE: {gender_fr}\n"

    # Calcul du BMI si possible
    bmi = calculate_bmi(height, mass)
    if bmi:
        info += f"📊 BMI: {bmi}\n"

    info += f"{'='*50}\n"

    return info


def search_character():
    """Fonction interactive pour rechercher un personnage"""
    print("\n🔍 RECHERCHE DE PERSONNAGE")
    print("(Il existe 83 personnages dans la base)")

    try:
        char_id = input("\n👉 Entrez l'ID du personnage (1-83): ").strip()
        char_id = int(char_id)

        if not 1 <= char_id <= 83:
            print("❌ L'ID doit être entre 1 et 83")
            return

        print("\n⏳ Recherche en cours...")
        character = fetch_character(char_id)

        if character:
            print(format_character_info(character))
        else:
            print("❌ Personnage introuvable")

    except ValueError:
        print("❌ Veuillez entrer un nombre valide")


def star_wars_quiz():
    """Lance un quiz interactif sur Star Wars"""
    print("\n🎯 QUIZ STAR WARS")
    print("Répondez aux questions sur les personnages!\n")

    # Sélection de 5 personnages aléatoires
    quiz_ids = random.sample(range(1, 84), 5)
    score = 0

    for i, char_id in enumerate(quiz_ids, 1):
        character = fetch_character(char_id)
        if not character:
            continue

        name = character.get("name")
        height = character.get("height")

        print(f"\n📝 Question {i}/5:")
        print(f"Quelle est la taille de {name}?")

        answer = input("👉 Votre réponse (en cm): ").strip()

        if answer == height:
            print("✅ Correct!")
            score += 1
        else:
            print(f"❌ Incorrect. La réponse était: {height} cm")

    print(f"\n🎊 RÉSULTAT FINAL: {score}/5")

    if score == 5:
        print("🏆 Parfait! Vous êtes un Maître Jedi!")
    elif score >= 3:
        print("👍 Bien joué, jeune Padawan!")
    else:
        print("💪 Continuez à vous entraîner!")


def compare_characters():
    """Compare deux personnages Star Wars"""
    print("\n⚔️  COMPARAISON DE PERSONNAGES")

    try:
        id1 = int(input("\n👉 ID du premier personnage (1-83): ").strip())
        id2 = int(input("👉 ID du second personnage (1-83): ").strip())

        if not (1 <= id1 <= 83 and 1 <= id2 <= 83):
            print("❌ Les IDs doivent être entre 1 et 83")
            return

        print("\n⏳ Chargement des données...")
        char1 = fetch_character(id1)
        char2 = fetch_character(id2)

        if not char1 or not char2:
            print("❌ Erreur lors du chargement des personnages")
            return

        # Création du tableau de comparaison
        table = [
            ["Caractéristique", char1.get("name"), char2.get("name")],
            ["Taille (cm)", char1.get("height"), char2.get("height")],
            ["Masse (kg)", char1.get("mass"), char2.get("mass")],
            ["Année naissance", char1.get("birth_year"), char2.get("birth_year")],
            ["Genre", char1.get("gender"), char2.get("gender")]
        ]

        print("\n" + tabulate(table, headers="firstrow", tablefmt="grid"))

    except ValueError:
        print("❌ Veuillez entrer des nombres valides")


def planet_statistics():
    """Affiche des statistiques sur les planètes Star Wars"""
    print("\n🌍 STATISTIQUES DES PLANÈTES")
    print("⏳ Chargement des données...\n")

    try:
        url = "https://swapi.dev/api/planets/"
        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            print("❌ Erreur de connexion à l'API")
            return

        data = response.json()
        planets = data.get("results", [])

        # Extraction des données
        planet_data = []
        for planet in planets[:10]:  # Premiers 10 résultats
            name = planet.get("name", "?")
            climate = planet.get("climate", "?")
            population = planet.get("population", "?")
            planet_data.append([name, climate, population])

        headers = ["Planète", "Climat", "Population"]
        print(tabulate(planet_data, headers=headers, tablefmt="pretty"))

    except requests.exceptions.RequestException:
        print("❌ Erreur de connexion à l'API")


if __name__ == "__main__":
    main()
