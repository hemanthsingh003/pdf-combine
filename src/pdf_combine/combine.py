from pathlib import Path

from pypdf import PdfReader, PdfWriter


def combine_pdfs(input_paths: list[str], output_path: str) -> dict[str, int]:
    writer = PdfWriter()
    total_pages = 0

    for input_path in input_paths:
        reader = PdfReader(input_path)
        total_pages += len(reader.pages)
        for page in reader.pages:
            writer.add_page(page)

    with open(output_path, "wb") as f:
        writer.write(f)

    output_size = Path(output_path).stat().st_size

    return {
        "total_pages": total_pages,
        "output_size": output_size,
        "file_count": len(input_paths),
    }
