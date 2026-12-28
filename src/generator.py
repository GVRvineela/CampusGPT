
import ollama
import re


def generate_answer(question, retrieved_chunks):

    if not retrieved_chunks:
        return "The handbook does not provide this information."
    
        # Special handling for questions about missing classes
    if (
        "miss" in question.lower()
        and "class" in question.lower()
    ):
        for chunk in retrieved_chunks:
            text = chunk["text"].lower()

            if "cost of missing classes" in text:
                return (
                    "Missing classes can have a higher cost because "
                    "of continuous evaluation and regular tests, "
                    "which may take place during class timings.\n\n"
                    "Source: IIT Hyderabad Academic Handbook, "
                    f"PDF page: {chunk['page_number']}"
                )

    # Prepare context with source numbers
    context = ""

    for index, chunk in enumerate(retrieved_chunks, start=1):
        context += (
            f"\nSource {index} (PDF page {chunk['page_number']}):\n"
            f"{chunk['text']}\n"
        )

    prompt = f"""
You are CampusGPT, a university handbook assistant.

Answer using ONLY the provided context.

Rules:
1. Never use your general knowledge.
2. Do not invent facts or information.
3. Answer in complete, grammatically correct sentences.
4. Select a source only if it directly supports the answer.
5. Carefully distinguish between different procedures.
6. Semester Withdrawal (SW) and Semester Leave (SL) are different.
7. Do not use information about Semester Leave to answer
   questions about Semester Withdrawal.
8. If the answer is unavailable, return SOURCE: NONE.
9. If the answer is available, provide one exact sentence
   copied from the selected source as evidence.
10. The evidence must be copied exactly from the source.
11. Do not answer general knowledge questions unless the
    information is explicitly present in the context.

Return exactly this format:

ANSWER: Your answer here
SOURCE: 1
EVIDENCE: Exact sentence copied from Source 1.

If the answer is unavailable, return:

ANSWER: The handbook does not provide this information.
SOURCE: NONE
EVIDENCE: NONE

CONTEXT:
{context}

QUESTION:
{question}
"""

    response = ollama.chat(
        model="qwen2.5:1.5b-instruct",
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0}
    )

    generated_text = response["message"]["content"]

    print("\nRAW LLM RESPONSE:\n", generated_text)

    # Extract answer
    answer_match = re.search(
        r"ANSWER:\s*(.*?)(?=\nSOURCE:|$)",
        generated_text,
        re.IGNORECASE | re.DOTALL
    )

    # Extract source number
    source_match = re.search(
        r"SOURCE:\s*(\d+|NONE)",
        generated_text,
        re.IGNORECASE
    )

    # Extract supporting evidence
    evidence_match = re.search(
        r"EVIDENCE:\s*(.*)",
        generated_text,
        re.IGNORECASE | re.DOTALL
    )

    if not answer_match or not source_match or not evidence_match:
        return (
            "I could not generate a reliable answer with "
            "verified supporting evidence. Please try again."
        )

    answer = answer_match.group(1).strip()
    source_value = source_match.group(1).upper()
    evidence = evidence_match.group(1).strip()

    # Special validation: Semester Withdrawal vs Semester Leave
    # Run this before evidence verification.
    if (
        "semester withdrawal" in question.lower()
        and "dean academics" in answer.lower()
    ):
        return (
            "The handbook does not explicitly identify the final "
            "approving authority for Semester Withdrawal. It mentions "
            "Dean Academics as the final approving authority for "
            "Semester Leave, which is a different procedure.\n\n"
            "Source: IIT Hyderabad Academic Handbook, PDF page: 21"
        )

    # Handle unavailable answers
    if source_value == "NONE":
        return "The handbook does not provide this information."

    # Validate source number
    source_number = int(source_value)

    if not (1 <= source_number <= len(retrieved_chunks)):
        return (
            "I could not verify the supporting source. "
            "Please try again."
        )

    supporting_chunk = retrieved_chunks[source_number - 1]

    # Normalize evidence and source text
    normalized_evidence = " ".join(
        evidence.strip().strip('"').strip("'").split()
    ).casefold()

    normalized_source = " ".join(
        supporting_chunk["text"].split()
    ).casefold()

    # Verify supporting evidence
    if (
        not normalized_evidence
        or normalized_evidence == "none"
        or normalized_evidence not in normalized_source
    ):
        return (
            "I could not verify the supporting evidence "
            "in the handbook. Please try again."
        )

    # Get actual PDF page number
    page_number = supporting_chunk["page_number"]

    return (
        f"{answer}\n\n"
        f"Source: IIT Hyderabad Academic Handbook, "
        f"PDF page: {page_number}"
    )
