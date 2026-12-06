import os
import sqlite3
import subprocess

import pytest

import exercise2
from exercise2 import *


# bug report 1
def test_r1_is_passing():
    assert is_passing(5) is True


# bug report 2
def test_r2_is_valid_password():
    assert is_valid_password("abcdefg1") == True
    assert is_valid_password("password") == False
    assert is_valid_password("12345678") == True
    assert is_valid_password("1234567") == False
    assert is_valid_password("abcdefgh") == False
    assert is_valid_password("123456789") == True


# bug report 3
def test_r3_clamp():
    assert clamp(10, 5, 15) == 10
    assert clamp(3, 5, 15) == 5
    assert clamp(20, 5, 15) == 15
    assert clamp(5, 5, 15) == 5
    assert clamp(15, 5, 15) == 15
