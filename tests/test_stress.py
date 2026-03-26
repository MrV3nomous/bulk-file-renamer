import os
import tempfile
from pathlib import Path
from bulkfilerenamer import rename_files


def test_large_batch():
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)

        for i in range(1000):
            (folder / f"file_{i}.txt").write_text("data")

        rename_files(folder, prefix="renamed_")

        files = os.listdir(folder)

        assert len(files) == 1000
        assert "renamed_1.txt" in files
        assert "renamed_1000.txt" in files