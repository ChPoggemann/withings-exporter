import os
import subprocess
import sys
from pathlib import Path

import pytest

from withings_exporter import __version__
from withings_exporter.config import Config


def test_home_resolved_at_instantiation(tmp_path, monkeypatch):
    first = Config()
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("USERPROFILE", str(tmp_path))
    second = Config()
    assert first.database_path != second.database_path
    assert second.database_path == tmp_path / ".withings/health_data.db"
    assert second.credentials_file == tmp_path / ".withings/credentials.json"
    assert not second.database_path.exists()


@pytest.mark.parametrize("flag", ["--help", "--version"])
def test_module_cli_without_credentials(flag):
    result = subprocess.run(
        [sys.executable, "-m", "withings_exporter", flag],
        capture_output=True,
        text=True,
        check=True,
    )
    assert (__version__ if flag == "--version" else "export") in result.stdout
    assert not (Path(os.environ["HOME"]) / ".withings").exists()
