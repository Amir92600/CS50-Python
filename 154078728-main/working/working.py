import re
import sys

def main():
    print(convert(input("Hours: ")))

def convert(s):
    """
    Convertit un horaire au format 12h (AM/PM) en format 24h.
    Formats acceptés :
      9:00 AM to 5:00 PM
      9 AM to 5 PM
      9:00 AM to 5 PM
      9 AM to 5:00 PM
    """
    # Regex pour extraire heures et minutes (minutes optionnelles)
    pattern = r'^(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)$'
    match = re.search(pattern, s)

    if not match:
        raise ValueError("Invalid format")

    h1, m1, period1, h2, m2, period2 = match.groups()

    # Convertir les valeurs en int, minutes à 0 si non précisées
    h1, h2 = int(h1), int(h2)
    m1 = int(m1) if m1 else 0
    m2 = int(m2) if m2 else 0

    # Vérifications de validité
    if not (1 <= h1 <= 12) or not (1 <= h2 <= 12):
        raise ValueError("Hour out of range")
    if not (0 <= m1 <= 59) or not (0 <= m2 <= 59):
        raise ValueError("Minute out of range")

    # Conversion en format 24h
    start_hour = h1 % 12 + (12 if period1 == 'PM' else 0)
    end_hour = h2 % 12 + (12 if period2 == 'PM' else 0)

    start = f"{start_hour:02}:{m1:02}"
    end = f"{end_hour:02}:{m2:02}"

    return f"{start} to {end}"

if __name__ == "__main__":
    main()
