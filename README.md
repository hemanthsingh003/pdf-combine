# PDF Combine

A CLI tool to combine multiple PDF files into a single PDF.

## Features

- Combine multiple PDF files into one
- Preserve page order as specified
- Show file count, total pages, and output size

## Installation

### Quick Install (macOS/Linux/Windows)

```bash
pipx install git+https://github.com/hemanthsingh003/pdf-combine.git
```

### Requirements

- Python 3.10 or higher
- [pipx](https://pipx.pypa.io/) (install via: `python -m pip install pipx`)

### Uninstall

```bash
pipx uninstall pdf-combine
```

## Usage

```bash
pdf-combine <input1.pdf> <input2.pdf> [input3.pdf ...] [-o output.pdf]
```

### Arguments

| Argument | Description |
|----------|-------------|
| `inputs` | Input PDF files (2 or more) |
| `-o, --output` | Output PDF file (default: combined.pdf in current directory) |

### Examples

Combine two PDFs:
```bash
pdf-combine file1.pdf file2.pdf
```

Combine multiple PDFs with custom output:
```bash
pdf-combine chapter1.pdf chapter2.pdf chapter3.pdf -o book.pdf
```

## Project Structure

```
pdf-combine/
├── pyproject.toml          # Project metadata and dependencies
├── README.md               # This file
└── src/
    └── pdf_combine/
        ├── __init__.py     # Package entry point
        ├── cli.py          # CLI logic
        └── combine.py      # Core functionality
```

## License

MIT License
