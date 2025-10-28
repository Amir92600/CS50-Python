def main():
    time = input("Quelle heure est-il ? ").strip()
    hour = convert(time)

    if 7.0 <= hour <= 8.0:
        print("breakfast time")
    elif 12.0 <= hour <= 13.0:
        print("lunch time")
    elif 18.0 <= hour <= 19.0:
        print("dinner time")

def convert(time):
    # Gestion des formats 12h (ex: "7:30 a.m." ou "12:45 p.m.")
    time = time.lower().replace(" ", "")

    # Suppression de "am" ou "pm" pour le traitement
    is_pm = "pm" in time
    time = time.replace("am", "").replace("pm", "")

    hours, minutes = time.split(":")
    hours = float(hours)
    minutes = float(minutes) / 60.0

    total_hours = hours + minutes

    # Conversion en 24h si nécessaire
    if is_pm and hours != 12:
        total_hours += 12.0
    elif not is_pm and hours == 12:
        total_hours = 0.0  # minuit

    return total_hours

if __name__ == "__main__":
    main()
