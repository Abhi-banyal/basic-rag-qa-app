# Basic RAG Q&A Application

A simple Retrieval-Augmented Generation (RAG) Q&A application built with Python.
This project reads a PDF document, retrieves the most relevant content for a user question, and generates an answer using the Groq LLM API.

## Overview

This project was built to understand the core working of RAG without directly using frameworks like LangChain or LangGraph.

The application follows a basic RAG pipeline:

```text
PDF Document
↓
Extract Text
↓
Split Text into Chunks
↓
Create Embeddings
↓
Store Embeddings in FAISS
↓
Retrieve Relevant Chunks
↓
Generate Answer using Groq LLM
```

## Features

* Extract text from a PDF file
* Split text into smaller chunks
* Convert chunks into embeddings using Sentence Transformers
* Store and search embeddings using FAISS
* Retrieve relevant chunks based on a user question
* Generate final answer using Groq LLM
* Use `.env` file for API key management

## Tech Stack

| Technology            | Purpose                         |
| --------------------- | ------------------------------- |
| Python                | Core programming language       |
| pypdf                 | PDF text extraction             |
| Sentence Transformers | Embedding generation            |
| FAISS                 | Vector similarity search        |
| NumPy                 | Numerical array handling        |
| Groq API              | LLM answer generation           |
| python-dotenv         | Environment variable management |

## Project Structure

```text
QA_RAG/
├── data/
│   └── RAG_LangChain.pdf
├── read_pdf.py
├── chunk_pdf.py
├── create_embeddings.py
├── vector_store.py
├── rag_answer.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
```

## File Description

* `read_pdf.py`
  Extracts text from the PDF file.

* `chunk_pdf.py`
  Splits extracted text into smaller chunks.

* `create_embeddings.py`
  Converts text chunks into embeddings.

* `vector_store.py`
  Creates a FAISS index and retrieves similar chunks.

* `rag_answer.py`
  Runs the complete RAG pipeline and generates the final answer.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Abhi-banyal/basic-rag-qa-app.git
cd basic-rag-qa-app
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

For Command Prompt:

```cmd
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root folder and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Make sure `.env` is added to `.gitignore`.

## How to Run

Place your PDF inside the `data` folder.

Example:

```text
data/RAG_LangChain.pdf
```

Then run:

```bash
python rag_answer.py
```

You can change the question inside `rag_answer.py`:

```python
question = "What is RAG?"
```

## Current Limitations

* Supports one PDF at a time
* FAISS index is recreated every time the app runs
* Chunking is currently character-based
* Scanned PDFs are not supported yet
* No frontend interface is added yet

## Future Improvements

* Save and load FAISS index
* Add support for multiple PDFs
* Add source page numbers
* Improve chunking strategy
* Add Streamlit or FastAPI interface
* Add OCR support for scanned PDFs
* Rebuild the same project using LangChain

## Learning Outcome

This project helped me understand the basic internal flow of a RAG system, including PDF reading, chunking, embeddings, vector search, retrieval, and LLM-based answer generation.

## Author

**Abhishek Banyal**

## License

This project is for learning and educational purposes.
