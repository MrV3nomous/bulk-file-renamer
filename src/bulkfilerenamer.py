import os
from pathlib import Path


def rename_files(
    folder_path,
    prefix="",
    suffix="",
    start_num=1,
    padding=0,
    test_drive=False
):
    folder = Path(folder_path)

    if not folder.exists() or not folder.is_dir():
        raise ValueError(f"Invalid folder path: {folder_path}")

    files = sorted([f for f in folder.iterdir() if f.is_file()])

    if not files:
        print("Sorry, no files found...")
        return []

    renamed_files = []
    counter = start_num

    for file in files:
        ext = file.suffix
        number = str(counter).zfill(padding) if padding > 0 else str(counter)
        new_name = f"{prefix}{number}{suffix}{ext}"
        new_path = folder / new_name


        if new_path.exists():
            raise FileExistsError(f"File already exists : {new_name}")

        if not test_drive:
            file.rename(new_path)

        print(f"{'[Test Drive] ' if test_drive else ''}Renamed : {file.name} → {new_name}")

        renamed_files.append((file.name, new_name))
        counter += 1

    print("\nDone.")
    return renamed_files


if __name__ == "__main__":
    try:
        folder = input("Enter folder path : ").strip()
        prefix = input("Prefix : ").strip()
        suffix = input("Suffix : ").strip()
        start_num = int(input("Starting number : ") or 1)
        padding = int(input("Number padding : ") or 0)

        testing = input("Test Drive? (y/n) : ").strip().lower() == "y"

        rename_files(
            folder,
            prefix=prefix,
            suffix=suffix,
            start_num=start_num,
            padding=padding,
            test_drive=testing
        )

    except Exception as e:
        print(f"Error : {e}")