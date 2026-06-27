"""CSV Deduper — remove duplicate rows based on a chosen key column.

Usage:
    python deduper.py input.csv --key email --out clean.csv
"""
import argparse
import csv


def dedupe(rows, key):
    """Return (clean_rows, removed_count), keeping the first row per key value."""
    seen = set()
    clean = []
    removed = 0
    for row in rows:
        value = row.get(key)
        if value in seen:
            removed += 1
        else:
            seen.add(value)
            clean.append(row)
    return clean, removed


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return list(reader), reader.fieldnames


def write_csv(path, rows, fieldnames):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description="Remove duplicate CSV rows by key column.")
    parser.add_argument("input", help="path to the input CSV")
    parser.add_argument("--key", required=True, help="column to check duplicates on")
    parser.add_argument("--out", default="clean.csv", help="output file (default: clean.csv)")
    args = parser.parse_args()

    rows, fieldnames = read_csv(args.input)
    if args.key not in (fieldnames or []):
        parser.error(f"key column '{args.key}' not found in {args.input}")

    clean, removed = dedupe(rows, args.key)
    write_csv(args.out, clean, fieldnames)

    print(f"Read {len(rows):,} rows")
    print(f"Removed {removed:,} duplicates on '{args.key}'")
    print(f"Wrote {len(clean):,} rows to {args.out}")


if __name__ == "__main__":
    main()
