from pathlib import Path
from pypdf import PdfReader, PdfWriter
import sys

PDF_DIR = Path(__file__).parent / "pdf"


def parse_pages(spec):
    pages = set()

    if "-" in spec:
        start, end = map(int, spec.split("-"))
        pages.update(range(start, end + 1))
    elif "," in spec:
        pages.update(map(int, spec.split(",")))
    else:
        pages.add(int(spec))

    return {p - 1 for p in pages}  # convertir a índice base 0


def remove_pages(pdf_name, page_spec):
    input_file = PDF_DIR / pdf_name

    if not input_file.exists():
        raise FileNotFoundError(
            f"PDF not found: {input_file}"
        )

    reader = PdfReader(str(input_file))
    writer = PdfWriter()

    pages_to_remove = parse_pages(page_spec)

    for i, page in enumerate(reader.pages):
        if i not in pages_to_remove:
            writer.add_page(page)

    output_file = (
        PDF_DIR /
        f"{input_file.stem}_modified.pdf"
    )

    with open(output_file, "wb") as f:
        writer.write(f)

    print(f"Generated: {output_file}")


if __name__ == "__main__":

    if len(sys.argv) != 3:
        print(
            "Usage: python pdfDeleteSheet.py "
            "<pdf_file> <page|range>"
        )
        sys.exit(1)

    pdf_name = sys.argv[1]
    page_spec = sys.argv[2]

    remove_pages(pdf_name, page_spec)
