from twttr import shorten

def test_shorten_standard_vowels():
    """
    Teste la suppression des voyelles dans des mots standards, y compris les majuscules et minuscules.
    """
    # Voyelles minuscules
    assert shorten("twitter") == "twttr"
    # Voyelles majuscules
    assert shorten("AEIOU") == ""
    # Mélange
    assert shorten("CS50") == "CS50" # Aucune voyelle à enlever
    assert shorten("PYTHON") == "PYTHN"
    assert shorten("AEiou") == ""

def test_shorten_mixed_case():
    """
    Teste la suppression des voyelles dans des chaînes avec un mélange de casse.
    """
    assert shorten("What is your name?") == "Wht s yr nm?"
    assert shorten("Hello World") == "Hll Wrld"
    assert shorten("Programming") == "Prgrmmng"

def test_shorten_numbers_punctuation():
    """
    Teste si les chiffres et les signes de ponctuation sont conservés.
    """
    # Chiffres
    assert shorten("12345") == "12345"
    # Ponctuation
    assert shorten("!@#$%,.") == "!@#$%,."
    # Mélange
    assert shorten("C50a.i") == "C50."

def test_shorten_empty_string():
    """
    Teste le cas limite d'une chaîne vide.
    """
    assert shorten("") == ""

def test_shorten_all_vowels():
    """
    Teste le cas limite d'une chaîne ne contenant que des voyelles.
    """
    assert shorten("OIEAuoeaiu") == ""
