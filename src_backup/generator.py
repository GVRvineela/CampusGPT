
import ollama


def generate_answer(question, retrieved_chunks):

    # Prepare context from retrieved passages
    context = ""

    for index, chunk in enumerate(retrieved_chunks, start=1):
        context += (
            f"\nSource {index} (PDF page {chunk['page_number']}):\n"
            f"{chunk['text']}\n"
        )

    # Instructions for the AI model
    prompt = f"""
You are CampusGPT, a university handbook assistant.

Answer the user's question using ONLY the information
provided in the context below.

Rules:
1. Do not use outside knowledge.
2. Do not invent information.
3. If the answer is not available in the context,
   clearly say that the handbook does not provide the answer.
4. Give a simple and clear answer.
5. Mention the PDF page number used as the source.

CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER:
"""

    # Generate answer using the local Qwen model
    response = ollama.chat(
        model="qwen2.5:1.5b-instruct",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": 0
        }
    )

    answer = response["message"]["content"]

    source_pages = sorted(set(
        chunk["page_number"] for chunk in retrieved_chunks
    ))

    sources = ", ".join(str(page) for page in source_pages)

    return f"{answer}\n\nSource: IIT Hyderabad Academic Handbook, PDF page(s): {sources}"



if __name__ == "__main__":

    from retriever import retrieve_relevant_chunks
    import numpy as np
    import json

    print("Loading CampusGPT data...")

    embeddings = np.load("data/embeddings.npy")

    with open("data/chunks.json", "r", encoding="utf-8") as file:
        chunks = json.load(file)

    question = "What are the attendance requirements for students?"

    print("\nQuestion:", question)

    # Retrieve the top 3 relevant passages
    retrieved_chunks = retrieve_relevant_chunks(
        question, embeddings, chunks, top_k=3
    )

    print("\nGenerating answer using Qwen...\n")

    answer = generate_answer(question, retrieved_chunks)

    print("CampusGPT Answer:")
    print(answer)
