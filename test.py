import pandas as pd
from planner.analyzer import analyze_weak_topics
from planner.scheduler import generate_study_plan

df = pd.read_csv("data/study_log.csv")
analysis = analyze_weak_topics(df)

study_plan = generate_study_plan(analysis, total_time=120)

print("\n📅 Tomorrow's Study Plan:")
for topic, time in study_plan.items():
    print(f"{topic}: {time} minutes")
