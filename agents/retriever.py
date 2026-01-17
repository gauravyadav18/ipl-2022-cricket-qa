from agents.routing import QUESTION_ROUTING
from agents.loaders import load_json


def extract_stats_recursive(obj):
    """
    Recursively search for a key named 'stats' that contains a list
    anywhere inside a nested JSON object.
    """
    if isinstance(obj, dict):
        for key, value in obj.items():
            if key == "stats" and isinstance(value, list):
                return value
            result = extract_stats_recursive(value)
            if result:
                return result

    elif isinstance(obj, list):
        for item in obj:
            result = extract_stats_recursive(item)
            if result:
                return result

    return []


class RetrieverAgent:

    def retrieve(self, query: dict) -> dict:
        intent = query.get("intent")

        if intent not in QUESTION_ROUTING:
            raise ValueError(f"Unsupported intent: {intent}")

        handler_name = QUESTION_ROUTING[intent]["handler"]
        handler = getattr(self, handler_name)

        return handler(query)

    # ------------------------------------------------------------------
    # HANDLERS
    # ------------------------------------------------------------------

    def get_most_runs(self, query):
        datasets = load_json("batting_stats")
        all_stats = []

        for data in datasets:
            stats = extract_stats_recursive(data)
            if stats:
                all_stats.extend(stats)

        if not all_stats:
            raise ValueError("No batting stats found in batting_stats dataset")

        top = max(all_stats, key=lambda x: int(x.get("runs", 0)))

        return {
            "metric": "most_runs",
            "player": top["player"]["title"],
            "runs": int(top["runs"]),
            "team": top["team"]["title"]
        }

    # ------------------------------------------------------------------

    def get_best_average(self, query):
        datasets = load_json("batting_stats")
        all_stats = []

        for data in datasets:
            stats = extract_stats_recursive(data)
            if stats:
                all_stats.extend(stats)

        valid = [
            s for s in all_stats
            if s.get("average") not in (None, "", "0")
        ]

        if not valid:
            raise ValueError("No valid batting averages found")

        best = max(valid, key=lambda x: float(x["average"]))

        return {
            "metric": "best_average",
            "player": best["player"]["title"],
            "average": float(best["average"]),
            "team": best["team"]["title"]
        }

    # ------------------------------------------------------------------

    def get_most_sixes(self, query):
        datasets = load_json("batting_stats")
        all_stats = []

        for data in datasets:
            stats = extract_stats_recursive(data)
            if stats:
                all_stats.extend(stats)

        valid = [s for s in all_stats if s.get("run6")]

        if not valid:
            raise ValueError("No sixes data found")

        top = max(valid, key=lambda x: int(x["run6"]))

        return {
            "metric": "most_sixes",
            "player": top["player"]["title"],
            "sixes": int(top["run6"]),
            "team": top["team"]["title"]
        }

    # ------------------------------------------------------------------

    def get_points_table(self, query):
        datasets = load_json("standings")
        table = []

        for data in datasets:
            if isinstance(data, dict):
                for value in data.values():
                    if isinstance(value, list):
                        table = value
                        break

        if not table:
            raise ValueError("Points table not found")

        return {
            "metric": "points_table",
            "table": [
                {
                    "rank": t.get("rank"),
                    "team": t.get("team", {}).get("title"),
                    "points": t.get("points"),
                    "nrr": t.get("net_run_rate")
                }
                for t in table
            ]
        }

    # ------------------------------------------------------------------

    def get_player_summary(self, query):
        player_name = query.get("entities", {}).get("player")

        if not player_name:
            raise ValueError("Player name missing in query entities")

        batting_datasets = load_json("batting_stats")
        bowling_datasets = load_json("bowling_stats")

        batting_stats = []
        bowling_stats = []

        for data in batting_datasets:
            batting_stats.extend(extract_stats_recursive(data))

        for data in bowling_datasets:
            bowling_stats.extend(extract_stats_recursive(data))

        bat = next(
            (s for s in batting_stats if s["player"]["title"] == player_name),
            None
        )

        bowl = next(
            (s for s in bowling_stats if s["player"]["title"] == player_name),
            None
        )

        return {
            "metric": "player_summary",
            "player": player_name,
            "batting": bat,
            "bowling": bowl
        }
