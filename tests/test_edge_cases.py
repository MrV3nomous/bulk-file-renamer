import os
import pytest
import tempfile
from pathlib import Path
from bulkfilerenamer import rename_files


def test_empty_folder():
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)

        result = rename_files(folder)

        assert result == []
        assert os.listdir(folder) == []


def test_invalid_path():
    with pytest.raises(ValueError):
        rename_files("invalid/path")


def test_ignores_directories():
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        (folder / "subdir").mkdir()
        (folder / "file.txt").write_text("data")

        rename_files(folder)

        assert (folder / "subdir").exists()