# CampusGPT – Local AI University Handbook Assistant

## 1. Project Overview

CampusGPT is a local AI-powered question-answering application that helps users find information from university academic handbooks.

Users can ask questions in natural language and receive answers based on the handbook, along with source page references.

The application uses locally running open-source AI models to reduce dependence on external AI APIs.

## 2. Key Features

- Ask questions about university rules and policies.
- Process PDF academic handbooks.
- Generate answers using a local language model.
- Retrieve relevant passages using semantic search and BM25.
- Display source page references.
- Refuse questions when relevant information is unavailable.
- Evaluate answer quality using a test dataset.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM | Qwen 2.5 1.5B Instruct |
| Local Runtime | Ollama |
| Embedding Model | Nomic Embed Text |
| PDF Processing | PyMuPDF |
| Retrieval | NumPy, BM25, Semantic Search, RRF |
| Interface | Streamlit |
| Evaluation | Pandas, psutil |

## 4. Project Structure

```text
CampusGPT/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── curriculum.pdf
│   ├── chunks.json
│   └── embeddings.npy
│
├── src/
│   ├── pdf_loader.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── retriever.py
│   └── generator.py
│
├── evaluation/
│   ├── test_questions.py
│   ├── run_evaluation.py
│   ├── manual_evaluation.xlsx
│   └── evaluation_results_v3.csv
│
├── university analysis/
│   ├── university_ai_readiness.xlsx
│   └── top_five_analysis.md
│
└── reports/
    ├── evaluation_report.md
    └── project_execution_note.md
```

## 5. Prerequisites

- Python 3.11
- Ollama
- Required Python packages
- Qwen 2.5 1.5B Instruct model
- Nomic Embed Text model

## 6. Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/GVRvineela/CampusGPT
cd CampusGPT
```

### Step 2: Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download the required models

Make sure Ollama is installed and running.

```bash
ollama pull qwen2.5:1.5b-instruct
ollama pull nomic-embed-text
```

### Step 5: Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 7. Document Processing

To process the academic handbook and generate embeddings:

```bash
python src/embeddings.py
```

This generates:
- `chunks.json`
- `embeddings.npy`

Run this step when processing a new or updated handbook.

## 8. Evaluation

Run the evaluation script:

```bash
python evaluation/run_evaluation.py
```

The evaluation uses 25 questions divided into easy, hard, and unanswerable categories.

The system measures response time and Python process memory usage. Answer correctness and hallucinations are assessed through manual evaluation.

## 9. Privacy

CampusGPT uses Ollama to run its language and embedding models locally. Document retrieval and answer generation are performed on the local machine without requiring an external cloud AI inference API.

Local device security and access controls are still important.

## 10. Limitations

- Answer quality depends on document quality and retrieval accuracy.
- Small language models may sometimes produce incomplete or incorrect answers.
- The current implementation has been tested with the IIT Hyderabad Academic Handbook.
- Further testing and improvements are required before institutional deployment.

## 11. Future Improvements

- Support multiple university handbooks.
- Improve retrieval and evidence validation.
- Add document upload functionality.
- Improve evaluation and answer accuracy.
- Support additional local language models.
