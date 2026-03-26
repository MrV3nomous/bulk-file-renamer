import pytest
import tempfile
from pathlib import Path
from bulkfilerenamer import rename_files


def createFiles(folder, names):
    for name in names:
        (folder / name).write_text("data")


def test_collision_raises():
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        createFiles(folder, ["a.txt", "b.txt"])

        (folder / "file_1.txt").write_text("exists")

        with pytest.raises(FileExistsError):
            rename_files(folder, prefix="file_")


def test_rerun_collision():
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        createFiles(folder, ["a.txt", "b.txt"])

        rename_files(folder, prefix="x_")

        with pytest.raises(FileExistsError):
            rename_files(folder, prefix="x_")