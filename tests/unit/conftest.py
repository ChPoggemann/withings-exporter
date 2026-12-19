"""Isolate unit tests from user credentials, health records and external requests."""

import pytest
import requests


@pytest.fixture(autouse=True)
def isolated_user(tmp_path, monkeypatch):
    home = tmp_path / "isolated-home"
    home.mkdir()
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    monkeypatch.setenv("PYTHON_DOTENV_DISABLED", "1")
    for key in (
        "WITHINGS_CLIENT_ID",
        "WITHINGS_CLIENT_SECRET",
        "WITHINGS_CALLBACK_URI",
    ):
        monkeypatch.delenv(key, raising=False)
    monkeypatch.chdir(home)
    monkeypatch.delattr(requests.sessions.Session, "request")
