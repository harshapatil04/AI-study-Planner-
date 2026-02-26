import pandas as pd
from datetime import date, datetime
import os

FILE_PATH = "data/study_log.csv"

def add_entry(subject, topic, time_spent, confidence, score=None):
    entry={
        "date": date.today(),
        "subject": subject,
        "topic": topic,
        "time_spent": time_spent,
        "confidence": confidence,
        "score": score
    }

    if os.path.exists(FILE_PATH):
        df = pd.read_csv(FILE_PATH)
    else:
        df = pd.DataFrame(columns=entry.keys())

    df = pd.concat([df, pd.DataFrame([entry])], ignore_index=True)
    df.to_csv(FILE_PATH, index=False)