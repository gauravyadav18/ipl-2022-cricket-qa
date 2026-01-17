from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import time

from agents.classifier import QueryClassifierAgent
from agents.retriever import RetrieverAgent
from agents.analyst import AnalystAgent

# ------------------ App ------------------

app = FastAPI(
    title="IPL 2022 Stats QA System",
    description="Question Answering system over IPL 2022 structured data",
    version="1.0"
)

# ------------------ Agents ------------------

classifier = QueryClassifierAgent()
retriever = RetrieverAgent()
analyst = AnalystAgent()   # LoRA / LLM can be injected later

# ------------------ Request / Response ------------------

class InferRequest(BaseModel):
    question: str

class InferResponse(BaseModel):
    answer: str
    latency_ms: float

# ------------------ Health Checks ------------------

@app.get("/healthz")
def health():
    return {"status": "ok"}

@app.get("/readyz")
def ready():
    return {"status": "ready"}

# ------------------ Inference Endpoint ------------------

@app.post("/infer", response_model=InferResponse)
def infer(req: InferRequest):
    start = time.time()

    try:
        # 1️⃣ CLASSIFY
        query = classifier.classify(req.question)

        # 🔍 Debug logs (useful during development / interview demo)
        print("User Question:", req.question)
        print("Detected Intent:", query["intent"])
        print("Detected Entities:", query["entities"])

        # 2️⃣ HANDLE UNSUPPORTED QUESTIONS
        if query["intent"] == "unsupported":
            return {
                "answer": (
                    "I can currently answer factual questions about IPL 2022 such as "
                    "top scorers, batting and bowling statistics, points table, team performance, "
                    "and basic match scorecard details."
                ),
                "latency_ms": 0.0
            }

        # 3️⃣ RETRIEVE FACTS
        facts = retriever.retrieve(query)

        # 4️⃣ ANALYZE / FORMAT ANSWER
        answer = analyst.analyze(req.question, facts)

    except Exception as e:
        # Safe error handling (no crash, no hallucination)
        raise HTTPException(status_code=400, detail=str(e))

    latency = (time.time() - start) * 1000

    return {
        "answer": answer,
        "latency_ms": round(latency, 2)
    }
