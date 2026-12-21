
import re
import hashlib
import math


def create_embeddings(texts):

    vectors = []

    for item in texts:

        # Support both metadata chunks and plain text
        if isinstance(item, dict):
            text = item["content"]
        else:
            text = item

        vector = [0.0] * 128

        words = re.findall(r"\w+", text.lower())

        for word in words:
            hashed = int(
                hashlib.sha256(word.encode()).hexdigest(), 16
            )

            index = hashed % 128
            vector[index] += 1

        magnitude = math.sqrt(sum(x * x for x in vector))

        if magnitude:
            vector = [x / magnitude for x in vector]

        vectors.append(vector)

    print("METADATA-COMPATIBLE VECTORS CREATED!")
    print("Total vectors:", len(vectors))

    if vectors:
        print("Vector dimensions:", len(vectors[0]))

    return vectors
if __name__ == "__main__":

    sample_texts = [
        "Artificial Intelligence",
        "Machine Learning",
        "Deep Learning"
    ]

    create_embeddings(sample_texts)