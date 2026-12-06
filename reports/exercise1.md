# Bug reports for exercise1.py

Line: 3
Problem: The condition `n % 2 == 1` checks if a number is odd, not even. For even numbers, the remainder when divided by 2 should be 0, not 1.
Example: is_even(4) → current result: False (since 4 % 2 == 0, not 1), expected result: True (4 is even).
Fix: return n % 2 == 0

Line: 8
Problem: The function incorrectly returns the sum of width and height instead of the product, which is the correct formula for rectangle area.
Example: rectangle_area(5, 3) → current result: 8, expected result: 15.
Fix: return width * height

Line: 13
Problem: The function adds 2 to n instead of doubling it. "Twice the number" means multiplying by 2, not adding 2.
Example: double(5) → current result: 7, expected result: 10.
Fix: return n * 2
