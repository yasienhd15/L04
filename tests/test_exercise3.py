from exercise3 import *

def test_average_empty():
    assert average([]) == 0
    assert average([4, 5]) == 4.5

def test_first_word_empty():
    assert first_word('') == ''
    assert first_word('hello world') == 'hello'

def test_percent_zero_total():
    assert percent(1, 0) == 0
    assert percent(1, 4) == 25
