import os
import sqlite3
import subprocess

import pytest

import exercise1
from exercise1 import *


# bug report 1
def test_r1_is_even():
    """Test that is_even returns True for even numbers like 4."""
    assert is_even(4) == True, "is_even(4) should return True for even number 4"


# bug report 2
def test_r2_rectangle_area():
    """Test that rectangle_area calculates the area correctly (width * height)."""
    assert rectangle_area(5, 3) == 15


# bug report 3
def test_r3_double_function():
    """Test that double(n) returns twice the number, not n + 2."""
    assert double(5) == 10, "double(5) should return 10, but returns 7"
