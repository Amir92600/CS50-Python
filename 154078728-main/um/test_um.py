from um import count

def test_basic():
    assert count("hello, um, world") == 1
    assert count("Um, can you help me?") == 1
    assert count("um um um") == 3

def test_ignore_substrings():
    assert count("yummy, crum, umbrella") == 0
    assert count("Umbridge is tricky") == 0

def test_edge_cases():
    assert count("um.") == 1
    assert count("Um!") == 1
    assert count("Is this, um, correct?") == 1
    assert count("") == 0
    assert count(" ") == 0
