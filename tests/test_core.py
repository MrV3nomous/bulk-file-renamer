import os
import tempfile
from pathlib import Path
from bulkfilerenamer import rename_files


def createFiles(folder, names):
    for name in names:
        (folder / name).write_text("data")


def testBasicRename():
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        createFiles(folder, ["a.txt", "b.txt"])

        rename_files(folder, prefix="file_")

        assert sorted(os.listdir(folder)) == ["file_1.txt", "file_2.txt"]


def testStartNumber():
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        createFiles(folder, ["a.txt"])

        rename_files(folder, prefix="x_", start_num=10)

        assert os.listdir(folder) == ["x_10.txt"]


def testPadding():
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        createFiles(folder, ["a.txt", "b.txt"])

        rename_files(folder, prefix="img_", padding=3)

        assert sorted(os.listdir(folder)) == ["img_001.txt", "img_002.txt"]