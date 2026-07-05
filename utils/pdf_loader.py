from pypdf import PdfReader


def load_pdf(pdf_path):
    reader = PdfReader(pdf_path)

    print("=" * 50)
    print("Total Pages:", len(reader.pages))
    print("=" * 50)

    text = ""

    for i, page in enumerate(reader.pages):
        extracted = page.extract_text()

        print(f"Page {i+1}:")
        print(repr(extracted))
        print("-" * 50)

        if extracted:
            text += extracted

    print("Final Text Length:", len(text))

    return text