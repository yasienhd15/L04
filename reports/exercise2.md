# Bug report for exercise2.py

Line: 3
Problem: Passing grade excludes 5
Example: is_passing(5) should be True
Fix: return grade >= 5

Line: 8
Problem: Length rule excludes exactly eight characters
Example: is_valid_password("abcdefg1") should be True
Fix: Use len(password) >= 8

Line: 13
Problem: Clamp uses the lower bound twice
Example: clamp(15, 0, 10) should be 10
Fix: return max(low, min(x, high))
