from exercise2 import *

def test_passing_boundary():
    assert is_passing(5) is True
    assert is_passing(4) is False

def test_password_boundary():
    assert is_valid_password('abcdefg1')
    assert not is_valid_password('abcdefgh')

def test_clamp_uses_upper_bound():
    assert clamp(15, 0, 10) == 10
    assert clamp(-5, 0, 10) == 0
    assert clamp(5, 0, 10) == 5
