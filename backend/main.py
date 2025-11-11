from fastapi import FastAPI
from backend.api import chat
from backend.rag.faq_rag import index_faq

app = FastAPI()
app.include_router(chat.router)

@app.on_event("startup")
def startup_event():
    index_faq()
