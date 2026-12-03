from exercise4 import *

from unittest.mock import Mock

def test_configured_admin(monkeypatch):
    monkeypatch.setenv('ADMIN_PASSWORD', 'fixture-password')
    assert check_admin('fixture-password')
    assert not check_admin('wrong')
    monkeypatch.delenv('ADMIN_PASSWORD')
    assert not check_admin('')

def test_bound_username():
    db = Mock()
    db.execute.return_value.fetchone.return_value = ('ana',)
    assert find_user(db, 'ana') == ('ana',)
    db.execute.assert_called_once_with('SELECT * FROM users WHERE username = ?', ('ana',))
