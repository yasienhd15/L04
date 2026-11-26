# Bug reports for exercise1.py

Line: 3
Problem: The condition `n % 2 == 1` checks if a number is odd, not even. For even numbers, the remainder when divided by 2 should be 0, not 1.
Example: Input: 4, actual result: False, expected result: True
Fix: Line 3: `return n % 2 == 0`

Line: 8
Problem: The function calculates the sum of width and height, not the area of a rectangle, which should be width multiplied by height.
Example: Input: width=5, height=3, actual result: 8, expected result: 15
Fix: Line 8: `return width * height`

Line: 13
Problem: The function `double(n)` adds 2 to n, but it should return twice the number, i.e., n + n or 2 * n.
Example: Input: 5, actual result: 7, expected result: 10
Fix: Line 13: `return n + n`
