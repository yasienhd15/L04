# Bug report for exercise4.py

Line: 4
Problem: Admin credential is hard-coded
Example: A configured dummy environment password should be accepted
Fix: Read ADMIN_PASSWORD from the environment and deny missing configuration

Line: 14
Problem: Username is interpolated into SQL
Example: Looking up ana should pass a statement and a separate parameter tuple to the database
Fix: Use a bound SQL parameter
