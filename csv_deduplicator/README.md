# CSV Deduper

Finds and removes duplicate rows in a CSV based on a chosen key column, writes a clean file, and reports how many were removed. Useful for cleaning up a messy contact or order export before importing it somewhere.

## Requirements

Python 3.8+. No external dependencies (standard library only).

## Usage

```bash
python deduper.py input.csv --key email --out clean.csv
```

- `input.csv` — the file to clean
- `--key` — column to check duplicates on (e.g. `email`, `order_id`)
- `--out` — output file for the deduplicated rows (default: `clean.csv`)

The first occurrence of each key is kept; later duplicates are dropped.

## Example output

```
Read 1,204 rows
Removed 42 duplicates on 'email'
Wrote 1,162 rows to clean.csv
```

## Tests

```bash
python -m unittest
```

## Author

Steve Arnold
