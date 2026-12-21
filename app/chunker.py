
from pdf_reader import read_pdf
from pathlib import Path


def split_into_chunks(documents, chunk_size=500, overlap=50):

    chunks = []

    for document in documents:

        text = document["content"]
        start = 0

        while start < len(text):

            end = start + chunk_size
            chunk_text = text[start:end]

            chunks.append({
                "source": document["source"],
                "page": document["page"],
                "content": chunk_text
            })

            start += chunk_size - overlap

    return chunks


if __name__ == "__main__":

    pdf_folder = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "documents"
    )

    pdf_files = list(pdf_folder.glob("*.pdf"))

    if not pdf_files:
        print("No PDF found!")

    else:
        documents = read_pdf(pdf_files[0])
        chunks = split_into_chunks(documents)

        print("METADATA CHUNKING SUCCESSFUL!")
        print("Total chunks:", len(chunks))

        for i, chunk in enumerate(chunks, start=1):
            print(f"\n--- CHUNK {i} ---")
            print("Source:", chunk["source"])
            print("Page:", chunk["page"])
            print("Content:", chunk["content"][:200])
