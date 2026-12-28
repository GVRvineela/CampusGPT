
import streamlit as st
import numpy as np
import json
import sys
from pathlib import Path

# Allow Python to access files inside src
sys.path.append(str(Path(__file__).parent / "src"))

from retriever import retrieve_relevant_chunks
from generator import generate_answer


# Page configuration
st.set_page_config(
    page_title="CampusGPT",
    page_icon="🎓",
    layout="centered"
)


# Application heading
st.title("🎓 CampusGPT")
st.caption("Your Local University Handbook Assistant")

st.write(
    "Ask questions about university rules and policies. "
    "Answers are generated locally using AI."
)


# Load stored data
@st.cache_resource
def load_data():

    embeddings = np.load("data/embeddings.npy")

    with open("data/chunks.json", "r", encoding="utf-8") as file:
        chunks = json.load(file)

    return embeddings, chunks


try:
    embeddings, chunks = load_data()

except Exception as error:
    st.error(f"Could not load project data: {error}")
    st.stop()


# Store conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Chat input
question = st.chat_input("Ask a question about the handbook...")


if question:

    # Display user question
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)


    # Generate assistant response
    with st.chat_message("assistant"):

        with st.spinner("Searching the handbook and generating an answer..."):

            try:

                # Retrieve relevant passages
                retrieved_chunks = retrieve_relevant_chunks(
                    question,
                    embeddings,
                    chunks,
                    top_k=5
                )


                # Check whether retrieved passages are relevant
                if not retrieved_chunks:

                    answer = (
                        "Sorry, I could not find relevant information "
                        "in the IIT Hyderabad Academic Handbook."
                    )

                else:

                    best_similarity = max(
                        chunk["similarity"]
                        for chunk in retrieved_chunks
                    )

                    SIMILARITY_THRESHOLD = 0.50


                    # Answerability check
                    if best_similarity < SIMILARITY_THRESHOLD:

                        answer = (
                            "Sorry, I could not find relevant information "
                            "to answer this question in the IIT Hyderabad "
                            "Academic Handbook."
                        )

                    else:

                        # Generate answer using local Qwen model
                        answer = generate_answer(
                            question,
                            retrieved_chunks
                        )


                # Display answer
                st.markdown(answer)


                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })


            except Exception as error:

                st.error(f"Something went wrong: {error}")
