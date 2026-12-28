
import ollama
import numpy as np
import json
import re
import math
from collections import Counter

def tokenize(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    stop_words = {
        "what", "are", "is", "the", "for", "of",
        "a", "an", "to", "in", "on", "do", "does",
        "how", "can", "i", "and", "or", "that",
        "this", "it", "be", "by", "with"
    }

    return [
        word[:-1] if word.endswith("s") and len(word) > 3 else word
        for word in words
        if word not in stop_words
    ]


def calculate_bm25(question, chunks, k1=1.5, b=0.75):

    documents = [tokenize(chunk["text"]) for chunk in chunks]
    query_words = tokenize(question)

    total_documents = len(documents)
    average_length = sum(len(doc) for doc in documents) / total_documents

    document_frequencies = Counter()

    for document in documents:
        document_frequencies.update(set(document))

    scores = []

    for document in documents:
        word_counts = Counter(document)
        document_length = len(document)
        score = 0

        for word in query_words:

            frequency = word_counts[word]

            if frequency == 0:
                continue

            df = document_frequencies[word]

            idf = math.log(
                1 + (total_documents - df + 0.5) / (df + 0.5)
            )

            numerator = frequency * (k1 + 1)

            denominator = frequency + k1 * (
                1 - b + b * document_length / average_length
            )

            score += idf * (numerator / denominator)

        scores.append(score)

    return np.array(scores)


def retrieve_relevant_chunks(question, embeddings, chunks, top_k=5):

    # Semantic similarity
    response = ollama.embed(
        model="nomic-embed-text",
        input="search_query: " + question
    )

    question_embedding = np.array(response["embeddings"][0])

    question_norm = np.linalg.norm(question_embedding)
    document_norms = np.linalg.norm(embeddings, axis=1)

    similarities = np.dot(embeddings, question_embedding) / (
        document_norms * question_norm + 1e-10
    )

    # BM25 keyword relevance
    bm25_scores = calculate_bm25(question, chunks)

    # Rank both methods
    semantic_ranking = np.argsort(similarities)[::-1]
    bm25_ranking = np.argsort(bm25_scores)[::-1]

    semantic_ranks = np.empty(len(chunks), dtype=int)
    bm25_ranks = np.empty(len(chunks), dtype=int)

    semantic_ranks[semantic_ranking] = np.arange(1, len(chunks) + 1)
    bm25_ranks[bm25_ranking] = np.arange(1, len(chunks) + 1)

    # Reciprocal Rank Fusion
    combined_scores = (
        1 / (60 + semantic_ranks)
        + 1 / (60 + bm25_ranks)
    )

    top_indices = np.argsort(combined_scores)[-top_k:][::-1]

    results = []

    for index in top_indices:
        results.append({
            "page_number": chunks[index]["page_number"],
            "text": chunks[index]["text"],
            "similarity": float(similarities[index]),
            "bm25_score": float(bm25_scores[index]),
            "combined_score": float(combined_scores[index])
        })

    return results



if __name__ == "__main__":

    print("Loading stored embeddings...")

    embeddings = np.load("data/embeddings.npy")

    with open("data/chunks.json", "r", encoding="utf-8") as file:
        chunks = json.load(file)

    question = "What are the attendance requirements for students?"

    print("\nQuestion:", question)

    results = retrieve_relevant_chunks(
        question, embeddings, chunks, top_k=len(chunks)
    )

    print("\nAttendance chunk ranking:\n")

    for rank, result in enumerate(results, start=1):

        if "Although it is expected that students attend" in result["text"]:

            print("Rank:", rank)
            print("PDF page:", result["page_number"])
            print("Semantic similarity:", round(result["similarity"], 4))
            print("BM25 score:", round(result["bm25_score"], 4))
            print("Combined score:", round(result["combined_score"], 6))
            print("\nRetrieved passage:\n")
            print(result["text"][:1000])
            break

    else:
        print("Attendance passage not found!")
