from bank import value

def test_value_starts_with_hello():
    """
    Teste les cas où le message d'accueil commence par "hello" (majuscule ou minuscule).
    Attendu : 0 $
    """
    # Cas en minuscules
    assert value("hello") == 0
    assert value("hello there") == 0
    # Cas avec mélange de casse
    assert value("Hello") == 0
    assert value("HELLO") == 0
    assert value("HeLlO my friend") == 0

def test_value_starts_with_h_only():
    """
    Teste les cas où le message d'accueil commence par 'h' mais PAS par 'hello'.
    Attendu : 20 $
    """
    # Cas avec 'h' en minuscule
    assert value("hi") == 20
    assert value("hey, what's up?") == 20
    # Cas avec 'H' en majuscule
    assert value("How's it going?") == 20
    assert value("H") == 20

def test_value_no_h():
    """
    Teste les cas où le message d'accueil ne commence ni par 'h' ni par 'hello'.
    Attendu : 100 $
    """
    # Cas sans 'h'
    assert value("Good morning") == 100
    assert value("What's up?") == 100
    assert value("123") == 100
    assert value("") == 100 # Chaîne vide
