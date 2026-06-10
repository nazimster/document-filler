#!/usr/bin/env python3
"""Generate a simple DOCX template with Jinja-style placeholders for testing.

Usage: python scripts/generate_template.py --out samples/template.docx
"""
import argparse
from pathlib import Path

try:
    from docx import Document
except Exception:
    print("Missing python-docx. Install with: pip install python-docx")
    raise


def create_template(path: Path):
    doc = Document()
    doc.add_heading('Application Form', level=1)
    doc.add_paragraph('Position: {{position}}')
    doc.add_paragraph('Full Name: {{Full Name}}')
    doc.add_paragraph('First Name: {{first_name}}')
    doc.add_paragraph('Last Name: {{last_name}}')
    doc.add_paragraph('Email: {{email}}')
    doc.add_paragraph('Address: {{address}}')
    doc.add_paragraph('Date: {{date}}')
    doc.add_paragraph('\nCover Letter:')
    doc.add_paragraph('{{cover_letter}}')
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(path)


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out', '-o', default='samples/template.docx')
    args = p.parse_args()
    out = Path(args.out)
    create_template(out)
    print(f"Wrote template: {out}")


if __name__ == '__main__':
    main()
