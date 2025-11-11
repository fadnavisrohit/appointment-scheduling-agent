from pydantic import BaseModel

class FAQQuery(BaseModel):
    question: str