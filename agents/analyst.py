class AnalystAgent:
    def __init__(self, llm=None):
        """
        llm: placeholder for future fine-tuned model
        """
        self.llm = llm

    def analyze(self, question: str, retrieved_data: dict) -> str:
        metric = retrieved_data.get("metric")

        if metric == "most_runs":
            return self._most_runs_answer(retrieved_data)

        elif metric == "best_average":
            return self._best_average_answer(retrieved_data)

        elif metric == "most_sixes":
            return self._most_sixes_answer(retrieved_data)

        elif metric == "points_table":
            return self._points_table_answer(retrieved_data)

        elif metric == "player_summary":
            return self._player_summary_answer(retrieved_data)

        else:
            return "I found the data, but cannot generate an explanation."

    # ---------------- answer templates ----------------

    def _most_runs_answer(self, data):
        return (
            f"{data['player']} scored the most runs in IPL 2022, "
            f"with a total of {data['runs']} runs for {data['team']}."
        )

    def _best_average_answer(self, data):
        return (
            f"{data['player']} had the best batting average in IPL 2022, "
            f"with an average of {data['average']:.2f} while playing for {data['team']}."
        )

    def _most_sixes_answer(self, data):
        return (
            f"{data['player']} hit the most sixes in IPL 2022, "
            f"smashing {data['sixes']} sixes for {data['team']}."
        )

    def _points_table_answer(self, data):
        lines = ["IPL 2022 Points Table:"]
        for row in data["table"]:
            lines.append(
                f"{row['rank']}. {row['team']} – {row['points']} points (NRR: {row['nrr']})"
            )
        return "\n".join(lines)

    def _player_summary_answer(self, data):
        parts = [f"Here is the IPL 2022 performance summary for {data['player']}:"]

        if data["batting"]:
            parts.append(
                f"Batting: {data['batting'].get('runs')} runs, "
                f"average {data['batting'].get('average')}, "
                f"strike rate {data['batting'].get('strike')}."
            )

        if data["bowling"]:
            parts.append("Bowling data is available.")

        return " ".join(parts)
