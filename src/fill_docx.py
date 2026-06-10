"""fill_docx.py

Usage: python -m src.fill_docx --template TEMPLATE.docx --csv data.csv --outdir out --name-column "Full Name"

Reads a DOCX template with Jinja-style placeholders (use docxtpl, e.g. {{first_name}}) and a CSV
with columns matching the placeholders. Generates one filled DOCX per CSV row and saves it using
a filename pattern that includes the applicant name.
"""

import argparse
import csv
import os
import re
import sys
from pathlib import Path

try:
    from docxtpl import DocxTemplate
except Exception as e:
    print("Missing dependency docxtpl. Install with: pip install docxtpl")
    raise


FILENAME_SAFE_RE = re.compile(r"[^A-Za-z0-9._-]")


def sanitize_filename(name: str) -> str:
    name = name.strip()
    name = name.replace(" ", "_")
    name = FILENAME_SAFE_RE.sub("", name)
    return name or "output"


def read_csv_rows(csv_path: Path):
    with csv_path.open(newline='', encoding='utf-8') as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            yield {k: (v if v is not None else "") for k, v in row.items()}


def fill_template_for_row(template_path: Path, row: dict, out_path: Path):
    tpl = DocxTemplate(str(template_path))
    tpl.render(row)
    tpl.save(str(out_path))


def main(argv=None):
    p = argparse.ArgumentParser(description="Fill DOCX template with CSV rows and save per-applicant files")
    p.add_argument("--template", "-t", required=True, help="Path to DOCX template (Jinja placeholders)")
    p.add_argument("--csv", "-c", required=True, help="Path to CSV data file")
    p.add_argument("--outdir", "-o", default="out", help="Output directory")
    p.add_argument("--name-column", "-n", default=None, help="CSV column to use for filename (defaults to first column)")
    p.add_argument("--pattern", default="{name}.docx", help="Output filename pattern, use {name} and other CSV columns")
    args = p.parse_args(argv)

    template_path = Path(args.template)
    csv_path = Path(args.csv)
    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)

    if not template_path.exists():
        print(f"Template not found: {template_path}")
        sys.exit(2)
    if not csv_path.exists():
        print(f"CSV not found: {csv_path}")
        sys.exit(2)

    rows = list(read_csv_rows(csv_path))
    if not rows:
        print("No rows found in CSV. Exiting.")
        return

    # decide which column to use as name
    name_col = args.name_column or next(iter(rows[0].keys()))

    for i, row in enumerate(rows, start=1):
        raw_name = row.get(name_col, f"row{i}")
        safe_name = sanitize_filename(raw_name)
        # build filename from pattern; allow missing keys via format_map
        class FM(dict):
            def __missing__(self, key):
                return ""
        filename = args.pattern.format_map(FM(**{**row, "name": safe_name}))
        out_path = outdir / filename
        print(f"[{i}/{len(rows)}] Writing: {out_path}")
        try:
            fill_template_for_row(template_path, row, out_path)
        except Exception as e:
            print(f"Failed to render row {i} ({raw_name}): {e}")


if __name__ == "__main__":
    main()
