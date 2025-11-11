# 🏥 Appointment Scheduling Agent – FAQ RAG System

This project implements the **FAQ Knowledge Base (RAG)** feature of an intelligent medical appointment scheduling agent. It uses FastAPI for the backend and ChromaDB for vector-based retrieval of clinic FAQs.

---
## Structure
#### appointment-scheduling-agent/
#### ├── backend/
#### │   ├── main.py
#### │   ├── rag/
#### │   │   ├── faq_rag.py
#### │   │   ├── embeddings.py
#### │   │   └── vector_store.py
#### │   ├── api/
#### │   │   └── chat.py
#### │   ├── prompts.py
#### │   └── models/
#### │       └── schemas.py
#### ├── data/
#### │   └── clinic_info.json
#### ├── tests/
#### │   └── test_agent.py

## 🚀 Features

- ✅ Retrieval-Augmented Generation (RAG) for answering clinic FAQs
- ✅ FastAPI backend with `/faq` endpoint
- ✅ Vector search using ChromaDB
- ✅ Embedding generation via Sentence Transformers
- ✅ Startup indexing of FAQ data from `clinic_info.json`

---

## 🧰 Tech Stack

| Component       | Technology               |
|----------------|--------------------------|
| Backend         | FastAPI (Python 3.11+)   |
| Embeddings      | Sentence Transformers    |
| Vector DB       | ChromaDB (PersistentClient) |
| LLM (optional)  | OpenAI / Local model     |

---

## 📦 Setup Instructions
### 1. Install requirement.txt
###### pip install -r requirements.txt 
### 2. Execute the fastapi run command
###### uvicorn backend.main:app --reload
### 4.  Setup the virtual environment
##### python -m venv venv
##### .\venv\Scripts\activate
### 5.  Enter this in terminal
#### input
##### curl -X POST http://localhost:8000/faq -H "Content-Type: application/json" -d "{\"question\": \"Can I see the doctor today?\"}"

#### output
##### {"answer":["We are open Monday to Friday, 9 AM to 5 PM."]}

#### test 
#### pytest tests/