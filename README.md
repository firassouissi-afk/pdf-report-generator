# PDF Report Generator

Creates a simple PDF report from JSON data using a Jinja2 template and ReportLab.

## Features

- JSON input with title and sections
- Escaped template rendering
- PDF output from the CLI

## Tech stack

Python 3.10+, Jinja2, and ReportLab.

## Installation

```console
python -m pip install -r requirements.txt
```

## Usage

```console
python main.py sample.json report.pdf
```

The included `sample.json` is a runnable starting point. The output PDF is written to the path provided as the second argument.

## How it works

The JSON is validated, rendered into a minimal HTML template, then paragraph text is converted into a PDF with ReportLab.

## Project structure

```text
12-pdf-report-generator/
├── main.py
├── sample.json
└── tests/
    └── test_report.py
```

## Running the tests

```console
python -m pytest
```

## Possible improvements

- Add page headers, tables, and custom styles
- Support a directory of reusable templates

## License (MIT)

See [LICENSE](LICENSE).
