import pytest
from numb3rs import validate

def test_valid_ips():
    assert validate("0.0.0.0") is True
    assert validate("255.255.255.255") is True
    assert validate("192.168.1.1") is True
    assert validate("1.2.3.4") is True

def test_invalid_ips():
    # Octets hors plage
    assert validate("256.0.0.1") is False
    assert validate("192.168.1.999") is False
    assert validate("275.3.6.28") is False
    # Format invalide
    assert validate("192.168.1") is False
    assert validate("192.168.1.1.1") is False
    assert validate("abc.def.ghi.jkl") is False
    # Zéros à gauche
    assert validate("01.2.3.4") is False
    assert validate("001.2.3.4") is False
