import sys
import os

# Add project root to PYTHONPATH
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from service.app import app

client = TestClient(app)

def test_infer_endpoint():
    response = client.post(
        "/infer",
        json={"question": "Who scored the most runs in IPL 2022?"}
    )

    assert response.status_code == 200
    data = response.json()
    assert "answer" in data
    assert len(data["answer"]) > 0
