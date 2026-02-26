# planner/analyzer.py
import pandas as pd

def analyze_weak_topics(df):
    # Group data by topic
    summary = df.groupby("topic").agg(
        avg_confidence=("confidence", "mean"),
        avg_score=("score", "mean"),
        total_time=("time_spent", "sum")
    ).reset_index()

    # Fill missing scores safely
    summary["avg_score"] = summary["avg_score"].fillna(100)

    # Weakness formula (core AI logic)
    summary["weakness"] = (
        (5 - summary["avg_confidence"]) * 2 +
        (100 - summary["avg_score"]) / 10
    )

    return summary.sort_values(by="weakness", ascending=False)
