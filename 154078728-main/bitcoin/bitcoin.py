import sys
import requests
import json

# Clé API fournie par l'utilisateur
API_KEY = "05eb156e73d786878656ee6f63c68e56b51b449a4fe5284a9b9b782162fe6df6"
API_URL = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}"

def main():
    # 1. Gérer et valider l'argument de ligne de commande (n)

    # Vérifier s'il y a exactement un argument (nombre de bitcoins)
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")

    try:
        # Tenter de convertir l'argument en float (n)
        n = float(sys.argv[1])
    except ValueError:
        # Si la conversion échoue (ex: 'cat')
        sys.exit("Command-line argument is not a number")

    # 2. Interroger l'API CoinCap
    try:
        response = requests.get(API_URL)
        # S'assurer que la requête a réussi (code 200)
        response.raise_for_status()

        # Récupérer les données JSON
        data = response.json()

        # Le chemin vers le prix est data -> "data" -> "priceUsd"
        # Le prix est retourné comme une chaîne (string)
        price_usd_str = data["data"]["priceUsd"]

        # Convertir le prix en float
        price_usd = float(price_usd_str)

    except requests.RequestException:
        # Gérer les erreurs de connexion, DNS, timeout, statut HTTP non 200, etc.
        sys.exit("Error fetching Bitcoin price from API.")
    except (json.JSONDecodeError, KeyError, TypeError):
        # Gérer les erreurs si la structure JSON est incorrecte
        sys.exit("Error processing API response data.")

    # 3. Calculer et afficher le coût

    # Calculer le coût total
    total_cost = n * price_usd

    # Afficher le coût actuel avec le formatage requis :
    # $ : Symbole monétaire
    # , : Séparateur de milliers
    # .4f : Quatre décimales
    print(f"${total_cost:,.4f}")

if __name__ == "__main__":
    main()
