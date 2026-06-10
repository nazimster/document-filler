# Document Filler

This repository provides a small CLI to fill a DOCX template with rows from a CSV file and save one DOCX per row.

Prerequisites

- Python 3.8+
- Install dependencies:

```bash
pip install -r requirements.txt
```

Template

- Provide a DOCX file with Jinja-style placeholders that match your CSV column names, e.g. {{first_name}}, {{last_name}}, {{email}}.

Usage

```bash
python -m src.fill_docx --template TEMPLATE.docx --csv data.csv --outdir out --name-column "Full Name"
```

- --pattern controls output filename, default is {name}.docx. You can include other CSV columns in the pattern like {email}.docx.

Example CSV

Create a CSV with a header row matching your template placeholders, e.g.: Full Name,first_name,last_name,email.

Notes

- Filenames are sanitized to remove unsafe characters and spaces are replaced with underscores.
- The script uses docxtpl to render the DOCX template. See https://docxtpl.readthedocs.io/ for advanced templating.
