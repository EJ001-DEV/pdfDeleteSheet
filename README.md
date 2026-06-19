# PDF Delete Sheet

A simple Python utility that removes one or more pages from a PDF document.

## Features

* Remove a single page
* Remove a range of pages
* Remove multiple specific pages
* Automatically reads PDF files from the `pdf/` directory
* Generates a new PDF without modifying the original file

## Requirements

* Python 3.8+
* pypdf

Install dependencies:

```bash
pip install pypdf
```

## Project Structure

```text
pdfDeleteSheet/
│
├── pdfDeleteSheet.py
├── README.md
├── requirements.txt
├── .gitignore
└── pdf/
    ├── document.pdf
    └── document_modified.pdf
```

## Usage

### Remove a single page

```bash
python pdfDeleteSheet.py document.pdf 3
```

Removes page 3.

### Remove a page range

```bash
python pdfDeleteSheet.py document.pdf 3-5
```

Removes pages 3, 4 and 5.

### Remove multiple pages

```bash
python pdfDeleteSheet.py document.pdf 1,3,7
```

Removes pages 1, 3 and 7.

## Output

The script creates a new file:

```text
document_modified.pdf
```

The original PDF remains unchanged.

## Notes

* Page numbering starts at 1.
* The PDF file must exist inside the `pdf/` folder.
* The output file is generated in the same folder.

```
```
