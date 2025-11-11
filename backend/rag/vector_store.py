import chromadb
from chromadb.config import Settings
import chromadb

client = chromadb.PersistentClient(path="./data/vectordb")
collection = client.get_or_create_collection(name="faq")

def add_to_vector_store(docs):
    for doc in docs:
        collection.add(
            documents=[doc["answer"]],
            metadatas=[{"question": doc["question"]}],
            ids=[doc["question"]]
        )

def query_vector_store(query: str):
    return collection.query(query_texts=[query], n_results=1)