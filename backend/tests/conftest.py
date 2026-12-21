import urllib.error
import urllib.parse
import urllib.request

import pytest
import requests

from app.apps.stocks import db as stocks_db
from app.core import database, runtime_scope

_LOOPBACK_HOSTS = {"", "localhost", "127.0.0.1", "::1", "testserver"}


def _is_allowed_url(raw_url: object) -> bool:
    url_str = str(raw_url or "").strip()
    if not url_str:
        return True
    parsed = urllib.parse.urlparse(url_str)
    if parsed.scheme in ("file", "data", ""):
        return True
    return (parsed.hostname or "").strip().lower() in _LOOPBACK_HOSTS


@pytest.fixture(autouse=True)
def _isolate_test_environment(tmp_path, monkeypatch):
    monkeypatch.setenv("CREDENZA_TESTING", "1")
    monkeypatch.setenv("ALPHA_STANDALONE", "1")
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "alpha_core.db")
    monkeypatch.setattr(stocks_db, "ALPHA_DB_PATH", None)
    runtime_scope.set_app_scope_override("stocks")
    stocks_db.reset_alpha_db_state()

    orig_session_request = requests.Session.request
    orig_urllib_open = urllib.request.OpenerDirector.open

    def guarded_session_request(self, method, url, *args, **kwargs):
        if not _is_allowed_url(url):
            raise requests.exceptions.ConnectionError(f"Blocked unmocked HTTP in tests: {url}")
        return orig_session_request(self, method, url, *args, **kwargs)

    def guarded_urllib_open(self, fullurl, *args, **kwargs):
        target = getattr(fullurl, "full_url", fullurl)
        if not _is_allowed_url(target):
            raise urllib.error.URLError(f"Blocked unmocked HTTP in tests: {target}")
        return orig_urllib_open(self, fullurl, *args, **kwargs)

    monkeypatch.setattr(requests.Session, "request", guarded_session_request)
    monkeypatch.setattr(urllib.request.OpenerDirector, "open", guarded_urllib_open)
