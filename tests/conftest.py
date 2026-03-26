import sys
from pathlib import Path
import pytest

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

@pytest.fixture(autouse=True)
def suppress_print(monkeypatch):
    monkeypatch.setattr("builtins.print", lambda *args, **kwargs: None)