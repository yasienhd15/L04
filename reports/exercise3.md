# Bug reports for exercise3.py

Line: 3
Problem: The function does not handle the case of an empty list correctly; when the list is empty, `len(numbers)` will be 0, leading to a division by zero error.
Example: average([]) returns ZeroDivisionError, but the docstring states that an empty list has an average of 0.
Fix: return sum(numbers) / len(numbers) if numbers else 0

Line: 8
Problem: The function uses `split()[0]` which will raise an IndexError if the text is empty or contains only whitespace, as `split()` returns an empty list in such cases.
Example: first_word("") returns IndexError, but the docstring states that it should return "" if the text is empty.
Fix: return text.split()[0] if text.split() else ""

Line: 13
Problem: The function does not handle the case where total is 0; it will raise a ZeroDivisionError, but the docstring specifies that if total is 0, the result should be 0.
Example: percent(5, 0) returns ZeroDivisionError, but the docstring states the result should be 0.
Fix: return part / total * 100 if total != 0 else 0
