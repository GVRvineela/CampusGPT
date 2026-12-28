
import sys
import time
import json
import psutil
import os
import pandas as pd
import numpy as np
from pathlib import Path

# Access project modules
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT / "src"))

from retriever import retrieve_relevant_chunks
from generator import generate_answer

from test_questions import (
    easy_questions,
    hard_questions,
    unanswerable_questions
)


print("Loading CampusGPT data...")

embeddings = np.load(PROJECT_ROOT / "data" / "embeddings.npy")

with open(PROJECT_ROOT / "data" / "chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

process = psutil.Process(os.getpid())

results = []

all_groups = [
    ("Easy", easy_questions),
    ("Hard", hard_questions),
    ("Unanswerable", unanswerable_questions)
]

peak_memory_mb = 0

print("\nStarting evaluation...\n")

for category, questions in all_groups:

    for index, question in enumerate(questions, start=1):

        print("=" * 60)
        print("Category:", category)
        print("Question:", question)

        start_time = time.time()

        retrieved_chunks = retrieve_relevant_chunks(
            question,
            embeddings,
            chunks,
            top_k=5
        )

        if retrieved_chunks:

            best_similarity = max(
                chunk["similarity"]
                for chunk in retrieved_chunks
            )

            if best_similarity < 0.50:

                answer = (
                    "Sorry, I could not find relevant information "
                    "in the handbook."
                )

            else:

                answer = generate_answer(
                    question,
                    retrieved_chunks
                )

        else:

            answer = (
                "Sorry, I could not find relevant information "
                "in the handbook."
            )

        end_time = time.time()

        response_time = end_time - start_time

        memory_mb = process.memory_info().rss / (1024 * 1024)

        peak_memory_mb = max(
            peak_memory_mb,
            memory_mb
        )

        print("Answer:", answer)
        print("Response time:", round(response_time, 2), "seconds")
        print("Memory usage:", round(memory_mb, 2), "MB")

        results.append({
            "Category": category,
            "Question": question,
            "Answer": answer,
            "Response_Time_Seconds": round(response_time, 2),
            "Memory_Usage_MB": round(memory_mb, 2),
            "Best_Similarity": round(
                max((chunk["similarity"] for chunk in retrieved_chunks), default=0),
                4
            )
        })


# Save results
results_df = pd.DataFrame(results)

output_path = PROJECT_ROOT / "evaluation" / "evaluation_results_v3.csv"

results_df.to_csv(output_path, index=False)

# Summary
print("\n" + "=" * 60)
print("EVALUATION SUMMARY")

print("Total questions tested:", len(results_df))

print(
    "Average response time:",
    round(results_df["Response_Time_Seconds"].mean(), 2),
    "seconds"
)

print(
    "Peak process memory:",
    round(peak_memory_mb, 2),
    "MB"
)

print("\nResults saved to:", output_path)

print("\nEvaluation completed!")

print("\nCategory-wise question counts:")

print(results_df["Category"].value_counts())

print("\nAverage response time by category:")

print(
    results_df.groupby("Category")["Response_Time_Seconds"].mean().round(2)
)
