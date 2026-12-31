import fitz
from pathlib import Path

# Find the PDF file
pdf_path = Path(__file__).parent / "documents" / "leave_policy.pdf"

# Open the PDF
document = fitz.open(pdf_path)

# Read every page
for page_number, page in enumerate(document, start=1):

    text = page.get_text()

    print(f"\n--- PAGE {page_number} ---")
    print(text)

# Close the PDF
document.close()


# import fitz
# fitz is the import name used by PyMuPDF.


# pdf_path = Path(__file__).parent / "documents" / "leave_policy.pdf"
# This constructs the PDF's location relative to pdf_reader.py.
# It works even if you run the script from another folder.

# Open the PDF
# document = fitz.open(pdf_path)
# Loads the PDF so Python can access its pages.

# Extract Text
# page.get_text()
# Extracts text from a PDF page.

# Close the PDF
# document.close()
# Releases the PDF file after reading.