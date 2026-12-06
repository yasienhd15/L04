# Bug reports for exercise2.py

Line: 3
Problem: `grade > 5` excludes a grade of exactly 5, which should count as passing.
Example: is_passing(5) returns False, but it should return True.
Fix: return grade >= 5

Line: 8
Problem: `len(password) > 8` rejects passwords with exactly eight characters, even when they contain a digit.
Example: is_valid_password("abcdefg1") returns False, but it should return True.
Fix: return len(password) >= 8 and any(c.isdigit() for c in password)

Line: 13
Problem: The expression uses `low` for both bounds, so `clamp` always returns `low`.
Example: clamp(10, 5, 15) returns 5, but it should return 10.
Fix: return max(low, min(x, high))