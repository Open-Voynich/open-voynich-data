"""Checks this download and shows what is in it.

python3 examples/read_data.py                     lists all tables
python3 examples/read_data.py glyph-frequencies   shows the first records of one dataset
"""
import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def check():
    """Stops if a file is missing or differs from the list of checksums."""
    lines = (ROOT / "checksums.sha256").read_text(encoding="utf-8").splitlines()
    for line in lines:
        expected, name = line.split("  ", 1)
        if hashlib.sha256((ROOT / name).read_bytes()).hexdigest() != expected:
            sys.exit(f"{name} is damaged. Download it again.")
    print(f"{len(lines)} files are complete.")


def tables(dataset):
    for file in dataset["files"]:
        if file["format"] == "csv" and file["path"]:
            with open(ROOT / file["path"], encoding="utf-8", newline="") as stream:
                yield file, list(csv.DictReader(stream))


def main():
    check()
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    wanted = sys.argv[1] if len(sys.argv) > 1 else None
    if wanted and wanted not in [d["id"] for d in catalog["datasets"]]:
        sys.exit(f"There is no dataset {wanted}.")
    for dataset in catalog["datasets"]:
        if wanted in (None, dataset["id"]):
            for file, rows in tables(dataset):
                assert len(rows) == file["recordCount"]
                print(f"{file['path']}: {len(rows)} records, {', '.join(rows[0])}")
                for row in rows[:3] if wanted else []:
                    print("  ", row)


if __name__ == "__main__":
    main()
