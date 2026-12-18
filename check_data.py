"""Check the input data without fitting models or changing files."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_rows(filename, required):
    with (ROOT / filename).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = set(required).difference(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{filename}: missing columns {sorted(missing)}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"{filename}: empty dataset")
    for number, row in enumerate(rows, 2):
        if None in row or any(not (row[key] or "").strip() for key in required):
            raise ValueError(f"{filename}: incomplete record {number}")
    return rows


def main():
    import math

    rice = read_rows("Data_Tanaman_Padi_Sumatera_version_1.csv", ["Provinsi", "Tahun", "Produksi"])
    phones = read_rows("mobile price dataset.csv", ["Price"])
    keys = {(r["Provinsi"].strip().casefold(), int(r["Tahun"])) for r in rice}
    if len(keys) != len(rice):
        raise ValueError("Duplicate province and year")
    for table, target in [(rice, "Produksi"), (phones, "Price")]:
        values = [float(row[target]) for row in table]
        if any(not math.isfinite(v) or v < 0 for v in values):
            raise ValueError(f"Invalid values in {target}")
        print(f"{target}: {len(values)} rows, range {min(values)} to {max(values)}")
    years = [year for _, year in keys]
    print(f"Rice harvest years: {min(years)} to {max(years)}")


if __name__ == "__main__":
    main()
