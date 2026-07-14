# 🌐 Website RAG Assistant ( Web_assistant.py)

A Retrieval-Augmented Generation (RAG) application built using **LangChain**, **FAISS**, **HuggingFace Embeddings**, **Gemini**, and **Streamlit**.

The application allows users to provide a website URL, converts the website content into embeddings, stores them in a FAISS vector database, and answers user questions based on the website's content.

---

## Features

- Load content from a website
- Split documents using Recursive Character Text Splitter
- Generate embeddings using Sentence Transformers
- Store embeddings in a FAISS Vector Store
- Retrieve relevant context using semantic search
- Answer questions using Google's Gemini model
- Chat interface built with Streamlit
- Maintains conversation history
- Saves and reloads FAISS locally to avoid regenerating embeddings

---

## Tech Stack

- Python
- Streamlit
- LangChain
- HuggingFace Sentence Transformers
- FAISS
- Google Gemini API
- python-dotenv

---

## Workflow

```text
Website URL
      │
      ▼
Document Loader
      │
      ▼
Text Splitter
      │
      ▼
Embeddings
      │
      ▼
FAISS Vector Store
      │
      ▼
Retriever
      │
      ▼
Gemini LLM
      │
      ▼
Response

```
## Learning Objectives

This project was built to practice:

- Document Loading
- Text Splitting
- Embedding Models
- Vector Databases
- Semantic Search
- LangChain Runnables
- Prompt Engineering
- Chat History
- Streamlit
- Local FAISS Persistence

----------------------------------------------------------------------------------------------------------------------------------------------------------------------
---

## How to Run

### Clone the repository

```bash
git clone <repository-url>
cd <repository-name>
```

### Create a virtual environment

```bash
python -m venv genai_env
```

### Activate the environment

Windows

```bash
genai_env\Scripts\activate
```

Linux / macOS

```bash
source genai_env/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Create a `.env` file

```text
GOOGLE_API_KEY=your_api_key
```

### Run the application

```bash
streamlit run Web_assistant.py
```

---

