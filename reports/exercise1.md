# Bug reports for exercise1.py

Line: 3
Problem: The docstring says "true for even numbers", but the function returns `n % 2 == 1`, which is true for odd numbers, not even numbers. For even numbers, `n % 2` should be 0, so the condition should be `n % 2 == 0`.
Example: is_even(4) returns False, but it should return True; is_even(3) returns True, but it should return False.
Fix: return n % 2 == 0

Line: 8
Problem: The docstring says "area of a rectangle", but the function returns `width + height`, which is the sum of the sides, not the area. The area should be `width * height`.
Example: rectangle_area(4, 5) returns 9, but it should return 20.
Fix: return width * height

Line: 13
Problem: The docstring says "twice the number n", but the function returns `n + 2`, which adds 2, not doubles the number. To double a number, it should be multiplied by 2.
Example: double(5) returns 7, but it should return 10.
Fix: return n * 2
