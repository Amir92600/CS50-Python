import pytest
from working import convert

# ---------- Tests pour les formats valides ----------

def test_format_hours_only():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("12 AM to 12 PM") == "00:00 to 12:00"
    assert convert("1 PM to 1 AM") == "13:00 to 01:00"

def test_format_with_minutes():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("9:15 AM to 5:45 PM") == "09:15 to 17:45"
    assert convert("12:30 PM to 12:30 AM") == "12:30 to 00:30"

def test_format_mixed():
    assert convert("9 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("9:00 AM to 5 PM") == "09:00 to 17:00"

# ---------- Tests pour les formats invalides ----------

def test_invalid_hour():
    with pytest.raises(ValueError):
        convert("0 AM to 5 PM")      # heure trop basse
    with pytest.raises(ValueError):
        convert("13 PM to 5 AM")     # heure trop haute

def test_invalid_minute():
    with pytest.raises(ValueError):
        convert("9:60 AM to 5 PM")   # minute trop haute
    with pytest.raises(ValueError):
        convert("9:-1 AM to 5 PM")   # minute négative

def test_invalid_format():
    with pytest.raises(ValueError):
        convert("9AM to 5PM")        # pas d'espace avant AM/PM
    with pytest.raises(ValueError):
        convert("9 to 5 PM")         # pas de AM/PM pour l'heure de début
    with pytest.raises(ValueError):
        convert("9 AM 5 PM")         # format incorrect
    with pytest.raises(ValueError):
        convert("random string")     # texte aléatoire

def test_edge_cases():
    assert convert("12 AM to 1 AM") == "00:00 to 01:00"
    assert convert("12 PM to 1 PM") == "12:00 to 13:00"
