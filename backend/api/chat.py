from fastapi import APIRouter
from backend.models.schemas import FAQQuery
from backend.rag.vector_store import query_vector_store

router = APIRouter()

@router.post("/faq")
def answer_faq(query: FAQQuery):
    result = query_vector_store(query.question)
    if result["documents"]:
        return {"answer": result["documents"][0]}
    return {"answer": "Sorry, I couldn't find an answer to that question."}