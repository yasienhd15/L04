# Bug report for exercise3.py

Line: 3
Problem: Empty list divides by zero
Example: average([]) should return 0
Fix: Guard an empty input

Line: 8
Problem: Blank text indexes an empty list
Example: first_word("") should return an empty string
Fix: Return an empty string if split yields no words

Line: 13
Problem: Zero total divides by zero
Example: percent(1, 0) should return 0
Fix: Guard total == 0
