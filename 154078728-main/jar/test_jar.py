import pytest
from jar import Jar

def test_init():
    jar = Jar()
    assert jar.capacity == 12
    assert jar.size == 0

    jar2 = Jar(5)
    assert jar2.capacity == 5
    assert jar2.size == 0

    with pytest.raises(ValueError):
        Jar(0)
    with pytest.raises(ValueError):
        Jar(-1)
    with pytest.raises(ValueError):
        Jar("a string")

def test_str():
    jar = Jar(3)
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(2)
    assert str(jar) == "🍪🍪🍪"

def test_deposit():
    jar = Jar(3)
    jar.deposit(2)
    assert jar.size == 2
    jar.deposit(1)
    assert jar.size == 3
    with pytest.raises(ValueError):
        jar.deposit(1)  # dépassement de capacité
    with pytest.raises(ValueError):
        jar.deposit(-1)  # dépôt négatif
    with pytest.raises(ValueError):
        jar.deposit("a")  # dépôt non entier

def test_withdraw():
    jar = Jar(5)
    jar.deposit(3)
    jar.withdraw(2)
    assert jar.size == 1
    with pytest.raises(ValueError):
        jar.withdraw(2)  # pas assez de cookies
    with pytest.raises(ValueError):
        jar.withdraw(-1)  # retrait négatif
    with pytest.raises(ValueError):
        jar.withdraw("a")  # retrait non entier

def test_combined_operations():
    jar = Jar(5)
    jar.deposit(3)
    jar.withdraw(1)
    jar.deposit(2)
    assert jar.size == 4
    assert str(jar) == "🍪🍪🍪🍪"
