import json
from agents.retriever import RetrieverAgent
from agents.analyst import AnalystAgent

retriever = RetrieverAgent()
analyst = AnalystAgent()

TRAIN_QUESTIONS = [
    ("most_runs_season", "Who scored the most runs in IPL 2022?"),
    ("best_batting_average", "Who has the best batting average in IPL 2022?"),
    ("most_sixes", "Who hit the most sixes in IPL 2022?")
]

samples = []

for intent, question in TRAIN_QUESTIONS:
    query = {
        "intent": intent,
        "entities": {},
        "season": "IPL_2022"
    }

    facts = retriever.retrieve(query)
    answer = analyst.analyze(question, facts)

    samples.append({
        "instruction": "Answer the question using the provided cricket statistics.",
        "input": f"Question: {question}\nFacts: {facts}",
        "output": answer
    })

with open("data/train.json", "w") as f:
    json.dump(samples, f, indent=2)

print("Training data generated:", len(samples))
