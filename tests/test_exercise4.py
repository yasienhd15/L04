import os
from unittest.mock import Mock, patch

from exercise4 import check_admin, find_user


def test_r1_check_admin():
    with patch.dict(os.environ, {"ADMIN_PASSWORD": "lab-only-test-value"}):
        assert check_admin("lab-only-test-value") is True
        assert check_admin("wrong-value") is False

    with patch.dict(os.environ, {"ADMIN_PASSWORD": ""}):
        assert check_admin("") is False


def test_r2_find_user():
    db = Mock()
    db.execute.return_value.fetchone.return_value = (1, "alice")

    assert find_user(db, "alice") == (1, "alice")
    db.execute.assert_called_once_with(
        "SELECT * FROM users WHERE username = ?", ("alice",)
    )
