import json
import chromadb
from backend.rag.embeddings import get_embedding
from backend.rag.vector_store import add_to_vector_store

client = chromadb.PersistentClient(path="./data/vectordb")
collection = client.get_or_create_collection(name="faq")

def load_faq_data():
    with open("data/clinic_info.json", "r") as f:
        return json.load(f)

def index_faq():
    faq_data = load_faq_data()
    add_to_vector_store(faq_data)

def query_vector_store(question: str) -> str:
    results = collection.query(query_texts=[question], n_results=1)
    if results and results['documents'][0]:
        return results['documents'][0][0]
    else:
        return "Sorry, I don't have information about that."