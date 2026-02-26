# planner/scheduler.py

def generate_study_plan(analysis_df, total_time=120):
    plan = {}

    total_weakness = analysis_df["weakness"].sum()

    for _, row in analysis_df.iterrows():
        allocated_time = (row["weakness"] / total_weakness) * total_time
        plan[row["topic"]] = round(allocated_time)

    return plan
