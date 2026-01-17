from agents.retriever import RetrieverAgent

agent = RetrieverAgent()

query = {
  "intent": "best_batting_average",
  "entities": {},
  "season": "IPL_2022"
}


print(agent.retrieve(query))
