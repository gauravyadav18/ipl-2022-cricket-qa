from agents.analyst import AnalystAgent

agent = AnalystAgent()

retrieved = {
    "metric": "best_average",
    "player": "David Miller",
    "average": 68.71,
    "team": "Gujarat Titans"
}

print(agent.analyze(
    "Who has the best batting average in IPL 2022?",
    retrieved
))
