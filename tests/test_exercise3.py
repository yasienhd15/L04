import os
import sqlite3
import subprocess

import pytest

import exercise3
from exercise3 import *


# bug report 1
def test_r1_average():
    assert average([]) == 0
    assert average([1, 2, 3]) == 2.0
    assert average([10, 20]) == 15.0


# bug report 2
def test_r2_first_word():
    assert first_word("") == ""
    assert first_word("hello world") == "hello"
    assert first_word("  hello world  ") == "hello"
    assert first_word("   ") == ""


# bug report 3
def test_r3_percent():
    assert percent(5, 0) == 0
    assert percent(5, 10) == 50.0
    assert percent(0, 10) == 0.0
    assert percent(10, 10) == 100.0
