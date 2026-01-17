from agents.classifier import QueryClassifierAgent

classifier = QueryClassifierAgent()

questions = [
    "Who scored the most runs in IPL 2022?",
    "Who won the orange cap in IPL 2022?",
    "Who has the best batting average in IPL 2022?",
    "Who hit the most sixes in IPL 2022?",
    "What is the IPL 2022 points table?",
    "What was the net run rate of RCB?",
    "Who was the top scorer in Match 15?",
    "How many runs did Virat Kohli score in Match 10?",
    "Who won Match 20 and by how many runs?",
    "Who scored the fastest fifty in IPL 2022?"   # unsupported
]

for q in questions:
    print("Q:", q)
    print(classifier.classify(q))
    print("-" * 50)
