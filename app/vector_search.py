
from embeddings import create_embeddings
from chunker import split_into_chunks
from pdf_reader import read_pdf
from pathlib import Path
import math


def cosine_similarity(a, b):

    dot = sum(x * y for x, y in zip(a, b))

    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(x * x for x in b))

    if norm_a == 0 or norm_b == 0:
        return 0

    return dot / (norm_a * norm_b)


def search_documents(question, chunks, vectors, top_k=3):

    query_vector = create_embeddings([question])[0]

    scores = []

    for i, vector in enumerate(vectors):

        score = cosine_similarity(query_vector, vector)

        scores.append((score, i))

    scores.sort(reverse=True)

    results = []

    for score, index in scores[:top_k]:

        chunk = chunks[index]

        result = {
            "similarity": round(score, 3),
            "source": chunk["source"],
            "page": chunk["page"],
            "content": chunk["content"]
        }

        results.append(result)

    print("\n========== PDF SEARCH RESULTS ==========")

    for result in results:

        print("\nSimilarity:", result["similarity"])
        print("Source:", result["source"])
        print("Page:", result["page"])
        print("Content:", result["content"][:300])

    return results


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

        vectors = create_embeddings(chunks)

        question = input("\nAsk a question about your PDF: ")

        results = search_documents(
            question,
            chunks,
            vectors
        )

        print("\nTotal retrieved chunks:", len(results))
