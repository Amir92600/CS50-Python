from plates import is_valid

def test_too_short_or_long():
    assert is_valid("A") == False
    assert is_valid("ABCDEFG") == False

def test_start_with_letters():
    assert is_valid("AA123") == True
    assert is_valid("A1234") == False
    assert is_valid("12AB") == False

def test_no_zero_as_first_number():
    assert is_valid("CS05") == False
    assert is_valid("CS50") == True

def test_numbers_at_end_only():
    assert is_valid("AAA22") == True
    assert is_valid("AA22A") == False
    assert is_valid("CS50P") == False

def test_only_alphanumeric():
    assert is_valid("PI3.14") == False
    assert is_valid("CS!50") == False
    assert is_valid("CS50") == True
