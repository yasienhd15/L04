# Bug reports for exercise4.py

Line: 4
Problem: The admin password is hard-coded in the source.
Example: The test configures a temporary password and verifies that check_admin accepts it, rejects a wrong password, and rejects an empty password when no password is configured.
Fix: Read ADMIN_PASSWORD from the environment and reject authentication when it is missing or empty.

Line: 14
Problem: The username is inserted directly into the SQL text.
Example: The mock database test verifies that the ordinary username alice is passed separately from the query text.
Fix: Use a placeholder in the SQL query and pass the username as a parameter.
