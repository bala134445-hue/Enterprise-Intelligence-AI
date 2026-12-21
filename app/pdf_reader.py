
from pathlib import Path
from pypdf import PdfReader


def read_pdf(file_path):

    path = Path(file_path)

    if not path.exists():
        print("PDF file not found!")
        return []

    reader = PdfReader(str(path))

    documents = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text() or ""

        if text.strip():
            documents.append({
                "source": path.name,
                "page": page_number,
                "content": text
            })

    return documents


if __name__ == "__main__":

    pdf_folder = Path(__file__).resolve().parent.parent / "data" / "documents"

    pdf_files = list(pdf_folder.glob("*.pdf"))

    if not pdf_files:
        print("No PDF found in data/documents!")

    else:
        documents = read_pdf(pdf_files[0])

        print("PDF METADATA EXTRACTION SUCCESSFUL!")

        print("Total pages:", len(documents))

        for document in documents:
            print("\nSource:", document["source"])
            print("Page:", document["page"])
            print("Content:", document["content"][:200])
