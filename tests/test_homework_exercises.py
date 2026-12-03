import pytest
from homework_exercises import square, eligible, median, merge_ranges, dependency_order


def test_square():
    assert square(3) == 9


def test_eligible_boundary():
    assert eligible(65)
    assert not eligible(64)


def test_median():
    assert median([5, 1]) == 3
    assert median([]) is None
    assert median([5, 3, 1]) == 3


def test_merge_touching():
    assert merge_ranges([(2, 4), (1, 2), (8, 9)]) == [(1, 4), (8, 9)]


def test_dependency_cycle():
    assert dependency_order({'a': ['b']}, 'a') == ['b', 'a']
    with pytest.raises(ValueError):
        dependency_order({'a': ['b'], 'b': ['a']}, 'a')
