import pytest
from datetime import date
import builtins
import seasons

def test_known_dates(monkeypatch, capsys):
    # Test 1 : 1999-01-01 -> 2000-01-01 = 525600 minutes
    monkeypatch.setattr(builtins, 'input', lambda _: "1999-01-01")
    monkeypatch.setattr(date, 'today', classmethod(lambda cls: date(2000,1,1)))
    seasons.main()
    captured = capsys.readouterr()
    assert captured.out.strip() == "Five hundred twenty-five thousand, six hundred minutes"

def test_multiple_years(monkeypatch, capsys):
    # Test 2 : 2001-01-01 -> 2003-01-01
    monkeypatch.setattr(builtins, 'input', lambda _: "2001-01-01")
    monkeypatch.setattr(date, 'today', classmethod(lambda cls: date(2003,1,1)))
    seasons.main()
    captured = capsys.readouterr()
    assert captured.out.strip() == "One million, fifty-one thousand, two hundred minutes"

def test_invalid_date(monkeypatch):
    # Test 3 : entrée invalide doit faire sys.exit
    monkeypatch.setattr(builtins, 'input', lambda _: "February 6th, 1998")
    with pytest.raises(SystemExit):
        seasons.main()

def test_large_difference(monkeypatch, capsys):
    # Test 4 : 1995-01-01 -> 2000-01-01
    monkeypatch.setattr(builtins, 'input', lambda _: "1995-01-01")
    monkeypatch.setattr(date, 'today', classmethod(lambda cls: date(2000,1,1)))
    seasons.main()
    captured = capsys.readouterr()
    assert captured.out.strip() == "Two million, six hundred twenty-nine thousand, four hundred forty minutes"

def test_recent_birth(monkeypatch, capsys):
    # Test 5 : 2020-06-01 -> 2032-01-01
    monkeypatch.setattr(builtins, 'input', lambda _: "2020-06-01")
    monkeypatch.setattr(date, 'today', classmethod(lambda cls: date(2032,1,1)))
    seasons.main()
    captured = capsys.readouterr()
    assert captured.out.strip() == "Six million, ninety-two thousand, six hundred forty minutes"
