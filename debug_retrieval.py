
import json
import numpy as np
from src.retriever import calculate_bm25
import re
import ollama

from src.retriever import retrieve_relevant_chunks

# Load saved chunks and embeddings
with open("data/chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

embeddings = np.load("data/embeddings.npy")

# Questions where the baseline produced incorrect answers
questions = [
    "Who announces the attendance policy?",
    "Can postgraduate students follow undergraduate vacation rules?",
    "Who is the final approving authority for semester withdrawal?",
    "What is the hostel mess fee for the next academic year?"
]

for question in questions:
    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    results = retrieve_relevant_chunks(
        question, embeddings, chunks, top_k=5
    )

    for rank, result in enumerate(results, start=1):
        print(f"\nRank: {rank}")
        print("PDF Page:", result["page_number"])
        print("Similarity:", round(result["similarity"], 4))
        print("BM25 Score:", round(result["bm25_score"], 4))
        print("Passage:", result["text"][:400])
        print("-" * 50)

    
# Diagnose the attendance question
question = "Who announces the attendance policy?"

target_indices = [
    i for i, chunk in enumerate(chunks)
    if "Senate does not mandate" in chunk["text"]
]

bm25_scores = calculate_bm25(question, chunks)

response = ollama.embed(
    model="nomic-embed-text",
    input="search_query: " + question
)

question_embedding = np.array(response["embeddings"][0])

similarities = np.dot(embeddings, question_embedding) / (
    np.linalg.norm(embeddings, axis=1)
    * np.linalg.norm(question_embedding)
    + 1e-10
)

print("\nACTUAL ATTENDANCE CHUNK DIAGNOSTICS")

if not target_indices:
    print("Attendance passage not found!")
else:
    for index in target_indices:
        bm25_rank = np.sum(bm25_scores > bm25_scores[index]) + 1
        semantic_rank = np.sum(similarities > similarities[index]) + 1

        print("Chunk index:", index)
        print("PDF page:", chunks[index]["page_number"])
        print("BM25 score:", bm25_scores[index])
        print("Semantic similarity:", similarities[index])
        print("BM25 rank:", bm25_rank)
        print("Semantic rank:", semantic_rank)
        print("Passage:", chunks[index]["text"])