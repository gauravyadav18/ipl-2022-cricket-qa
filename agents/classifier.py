# agents/classifier.py
from agents.intents import Intents
INTENT_KEYWORDS = {
    Intents.SEASON_MOST_RUNS: [
        "most runs",
        "scored the most runs",
        "top scorer",
        "orange cap"
    ],

    Intents.BEST_BATTING_AVERAGE: [
        "best batting average",
        "highest batting average"
    ],

    Intents.SEASON_MOST_SIXES: [
        "most sixes",
        "hit the most sixes",
        "maximum sixes"
    ]
}



KNOWN_PLAYERS = [
    "Jos Buttler",
    "KL Rahul",
    "David Miller",
    "Hardik Pandya",
    "Virat Kohli"
]
import re

KNOWN_TEAMS = [
    "CSK", "MI", "RCB", "GT", "RR", "LSG", "DC", "PBKS", "SRH", "KKR"
]

def extract_match(question: str):
    match = re.search(r"match\s?(\d+)", question.lower())
    return f"Match {match.group(1)}" if match else None

def extract_team(question: str):
    for team in KNOWN_TEAMS:
        if team.lower() in question.lower():
            return team
    return None


class QueryClassifierAgent:
    def classify(self, question: str) -> dict:
        q = question.lower()

        for intent, keywords in INTENT_KEYWORDS.items():
            for kw in keywords:
                if kw.lower() in q:
                    return {
                        "intent": intent,
                        "entities": {}
                    }

        return {
            "intent": "unsupported",
            "entities": {}
        }
