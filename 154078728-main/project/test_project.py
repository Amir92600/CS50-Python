import pytest
from project import fetch_character, calculate_bmi, format_character_info
from unittest.mock import Mock, patch


def test_calculate_bmi():
    """Test du calcul du BMI avec différentes valeurs"""
    # Test valide
    assert calculate_bmi("180", "75") == 23.15

    # Test avec des valeurs décimales
    assert calculate_bmi("175.5", "70.5") == 22.89

    # Test avec masse nulle (devrait retourner None)
    assert calculate_bmi("180", "0") is None

    # Test avec taille nulle (devrait retourner None)
    assert calculate_bmi("0", "75") is None

    # Test avec valeurs négatives (devrait retourner None)
    assert calculate_bmi("-180", "75") is None
    assert calculate_bmi("180", "-75") is None

    # Test avec valeurs non numériques (devrait retourner None)
    assert calculate_bmi("unknown", "75") is None
    assert calculate_bmi("180", "unknown") is None

    # Test cas réel Star Wars
    # Luke Skywalker: 172cm, 77kg
    assert calculate_bmi("172", "77") == 26.03


def test_format_character_info():
    """Test du formatage des informations d'un personnage"""
    # Test avec données complètes
    character_data = {
        "name": "Luke Skywalker",
        "height": "172",
        "mass": "77",
        "birth_year": "19BBY",
        "gender": "male"
    }

    result = format_character_info(character_data)

    # Vérifications
    assert "Luke Skywalker" in result
    assert "172 cm" in result
    assert "77 kg" in result
    assert "19BBY" in result
    assert "Masculin" in result  # Traduction
    assert "BMI" in result  # Le BMI devrait être calculé

    # Test avec données None
    result_none = format_character_info(None)
    assert "Aucune donnée" in result_none

    # Test avec données incomplètes
    incomplete_data = {
        "name": "Test Character",
        "height": "unknown",
        "mass": "unknown"
    }

    result_incomplete = format_character_info(incomplete_data)
    assert "Test Character" in result_incomplete
    assert "?" in result_incomplete  # Les valeurs manquantes

    # Test de la traduction des genres
    female_character = {
        "name": "Leia Organa",
        "height": "150",
        "mass": "49",
        "birth_year": "19BBY",
        "gender": "female"
    }

    result_female = format_character_info(female_character)
    assert "Féminin" in result_female


@patch('project.requests.get')
def test_fetch_character(mock_get):
    """Test de la récupération d'un personnage via l'API"""
    # Test avec succès (status 200)
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = {
        "name": "Luke Skywalker",
        "height": "172",
        "mass": "77"
    }
    mock_get.return_value = mock_response

    result = fetch_character(1)
    assert result is not None
    assert result["name"] == "Luke Skywalker"
    assert result["height"] == "172"

    # Test avec erreur (status 404)
    mock_response_404 = Mock()
    mock_response_404.status_code = 404
    mock_get.return_value = mock_response_404

    result_404 = fetch_character(999)
    assert result_404 is None

    # Test avec exception réseau
    mock_get.side_effect = Exception("Network error")
    result_error = fetch_character(1)
    assert result_error is None


def test_fetch_character_url():
    """Test que l'URL correcte est appelée"""
    with patch('project.requests.get') as mock_get:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"name": "Test"}
        mock_get.return_value = mock_response

        fetch_character(5)

        # Vérifier que l'URL correcte a été appelée
        called_url = mock_get.call_args[0][0]
        assert "https://swapi.dev/api/people/5/" in called_url


def test_calculate_bmi_edge_cases():
    """Test des cas limites pour le BMI"""
    # Test avec très grande personne
    assert calculate_bmi("250", "150") == 24.0

    # Test avec très petite personne
    assert calculate_bmi("50", "20") == 80.0

    # Test avec espaces dans les valeurs
    assert calculate_bmi(" 180 ", " 75 ") == 23.15

    # Test avec valeurs string vides
    assert calculate_bmi("", "75") is None
    assert calculate_bmi("180", "") is None


def test_format_character_info_special_cases():
    """Test des cas spéciaux pour le formatage"""
    # Test avec personnage sans genre défini
    character_na = {
        "name": "R2-D2",
        "height": "96",
        "mass": "32",
        "birth_year": "33BBY",
        "gender": "n/a"
    }

    result = format_character_info(character_na)
    assert "R2-D2" in result
    assert "Non applicable" in result

    # Test avec dictionnaire vide
    empty_data = {}
    result_empty = format_character_info(empty_data)
    assert "Inconnu" in result_empty
```

