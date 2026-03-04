import argparse
import sys
from pathlib import Path

from pdf_combine import combine_pdfs


def format_size(size_bytes: float) -> str:
    for unit in ["B", "KB", "MB", "GB"]:
        if size_bytes < 1024:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.1f} TB"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Combine multiple PDF files into one",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("inputs", nargs="+", help="Input PDF files (2 or more)")
    parser.add_argument("-o", "--output", help="Output PDF file")

    args = parser.parse_args()

    input_paths = [Path(p) for p in args.inputs]

    for input_path in input_paths:
        if not input_path.exists():
            print(f"Error: Input file '{input_path}' not found", file=sys.stderr)
            return 1
        if not input_path.suffix.lower() == ".pdf":
            print(f"Error: '{input_path}' is not a PDF file", file=sys.stderr)
            return 1

    if len(input_paths) < 2:
        print("Error: At least 2 PDF files are required", file=sys.stderr)
        return 1

    if args.output:
        output_path = Path(args.output)
    else:
        output_path = Path.cwd() / "combined.pdf"

    try:
        result = combine_pdfs(
            [str(p) for p in input_paths],
            str(output_path),
        )

        print(f"Files combined: {result['file_count']}")
        print(f"Total pages: {result['total_pages']}")
        print(f"Output size: {format_size(result['output_size'])}")
        print(str(output_path))

        return 0

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
