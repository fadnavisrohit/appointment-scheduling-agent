import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)

def test_known_faq():
    response = client.post("/faq", json={"question": "What insurance providers do you accept?"})
    assert response.status_code == 200
    answer = response.json()["answer"]
    assert isinstance(answer, list)
    assert any("Blue Cross" in a for a in answer)

"""
def test_unknown_faq():
    response = client.post("/faq", json={"question": "Do you offer dental services?"})
    assert response.status_code == 200
    answer = response.json()["answer"]
    assert isinstance(answer, str)
    assert "don't have information" in answer.lower() or "sorry" in answer.lower()
"""