
from fastembed import TextEmbedding


# Load a lightweight semantic embedding model
MODEL_NAME = "BAAI/bge-small-en-v1.5"

embedding_model = TextEmbedding(
    model_name=MODEL_NAME
)


def create_embeddings(texts):

    processed_texts = []

    for item in texts:

        if isinstance(item, dict):
            text = item["content"]
        else:
            text = item

        processed_texts.append(text)

    vectors = list(
        embedding_model.embed(processed_texts)
    )

    vectors = [
        vector.tolist()
        for vector in vectors
    ]

    print("REAL SEMANTIC EMBEDDINGS CREATED!")
    print("Total vectors:", len(vectors))

    if vectors:
        print("Vector dimensions:", len(vectors[0]))

    return vectors


if __name__ == "__main__":

    sample_texts = [
        "Artificial Intelligence helps machines learn.",
        "Machine learning is a branch of artificial intelligence.",
        "Deep learning uses neural networks."
    ]

    create_embeddings(sample_texts)
