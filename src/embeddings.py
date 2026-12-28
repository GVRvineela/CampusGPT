
import ollama
import numpy as np
import json

from chunker import create_chunks
from pdf_loader import load_pdf


def generate_embeddings(chunks):

    texts = [
        "search_document: " + chunk["text"]
        for chunk in chunks
    ]

    response = ollama.embed(
        model="nomic-embed-text",
        input=texts
    )

    embeddings = np.array(response["embeddings"])

    return embeddings


if __name__ == "__main__":

    print("Loading PDF...")

    pages = load_pdf("data/curriculum.pdf")

    print("Creating chunks...")

    chunks = create_chunks(pages)

    print("Generating embeddings...")

    embeddings = generate_embeddings(chunks)

    np.save("data/embeddings.npy", embeddings)

    with open("data/chunks.json", "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False, indent=4)

    print("\nEmbeddings generated successfully!")

    print("Total chunks:", len(chunks))
    print("Embedding shape:", embeddings.shape)
