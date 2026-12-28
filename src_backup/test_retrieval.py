
import numpy as np
import json

from retriever import retrieve_relevant_chunks

print("Loading CampusGPT data...")

embeddings = np.load("data/embeddings.npy")

with open("data/chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)


questions = [
    "what are attendance requirements for students?"
]

for question in questions:

    print("\n" + "=" * 65)
    print("QUESTION:", question)

    results = retrieve_relevant_chunks(
        question,
        embeddings,
        chunks,
        top_k=len(chunks)
    )

    for rank, result in enumerate(results, start=1):

        if "Although it is expected that students attend" in result["text"]:

            print("\nAttendance passage found!")

            print("Rank:", rank)
            print("PDF page:", result["page_number"])
            print("Semantic similarity:", round(result["similarity"], 4))
            print("BM25 score:", round(result["bm25_score"], 4))
            print("Combined score:", round(result["combined_score"], 6))

            print("\nRetrieved passage:")
            print(result["text"])

print("\nRetrieval testing completed.")
