import os
from hmac import compare_digest


def check_admin(password):
    """Return True if password matches the configured admin password."""
    configured = os.environ.get("ADMIN_PASSWORD")
    return bool(configured) and isinstance(password, str) and compare_digest(
        password.encode("utf-8"), configured.encode("utf-8")
    )


def find_user(db, username):
    """Return the user's row, or None if the username does not exist."""
    return db.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
