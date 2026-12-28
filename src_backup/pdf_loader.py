
import pymupdf
from pathlib import Path


def load_pdf(pdf_path):

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    document = pymupdf.open(pdf_path)

    pages = []

    for page_number, page in enumerate(document, start=1):

        text = page.get_text("text").strip()

        if text:
            pages.append({
                "page_number": page_number,
                "text": text
            })

    document.close()

    return pages


if __name__ == "__main__":

    pdf_path = "data/curriculum.pdf"

    pages = load_pdf(pdf_path)

    print("PDF loaded successfully!")
    print("Total pages extracted:", len(pages))

    if pages:
        print("\nFirst page content:")
        print(pages[0]["text"][:500])
