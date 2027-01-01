import csv
import sys

COLUMNS = ["run_id", "stage", "status", "duration_seconds", "version"]


def validate(path):
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            rows = list(csv.reader(f))
    except FileNotFoundError:
        return [f"file not found: {path}"]

    if not rows:
        return ["file is empty"]
    if rows[0] != COLUMNS:
        return [f"wrong header: {rows[0]}"]
    if len(rows) == 1:
        return ["no data records"]

    errors, seen = [], set()
    for line, row in enumerate(rows[1:], start=2):
        if len(row) != len(COLUMNS) or any(not v.strip() for v in row):
            errors.append(f"line {line}: missing or extra value")
            continue
        record = dict(zip(COLUMNS, row))
        if record["run_id"] in seen:
            errors.append(f"line {line}: duplicate run_id {record['run_id']}")
        seen.add(record["run_id"])
        if not record["duration_seconds"].isdecimal():
            errors.append(f"line {line}: duration_seconds must be a whole number >= 0")
    return errors


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "data/practice-data.csv"
    errors = validate(path)
    for error in errors:
        print("ERROR:", error)
    print("FAIL" if errors else "PASS")
    sys.exit(1 if errors else 0)
