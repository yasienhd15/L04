import os


def check_admin(password):
    """Return True if the password matches the configured admin password."""
    admin_password = os.environ.get("ADMIN_PASSWORD", "")
    return admin_password != "" and password == admin_password


def find_user(db, username):
    """Return the user's row, or None if the username does not exist."""
    return db.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,),
    ).fetchone()