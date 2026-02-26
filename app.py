# app.py
import pandas as pd
from planner.data_manager import add_entry
from planner.analyzer import analyze_weak_topics
from planner.scheduler import generate_study_plan

def show_menu():
    print("\n📘 AI STUDY PLANNER")
    print("1. Add Study Entry")
    print("2. Generate Tomorrow's Study Plan")
    print("3. View Progress Charts")
    print("4. Exit")


while True:
    show_menu()
    choice = input("Choose an option (1/2/3/4): ")

    if choice == "1":
        subject = input("Subject: ")
        topic = input("Topic: ")
        time_spent = int(input("Time spent (minutes): "))
        confidence = int(input("Confidence (1-5): "))
        score_input = input("Score (0-100 or press Enter to skip): ")

        score = int(score_input) if score_input else None

        add_entry(subject, topic, time_spent, confidence, score)
        print("✅ Study entry saved!")

    elif choice == "2":
        df = pd.read_csv("data/study_log.csv")
        analysis = analyze_weak_topics(df)
        plan = generate_study_plan(analysis, total_time=120)

        print("\n📅 Tomorrow's Adaptive Study Plan:")
        for topic, time in plan.items():
            print(f"🔹 {topic}: {time} minutes")

    elif choice == "3":
      from planner.visualizer import plot_confidence_progress, plot_time_spent
      df = pd.read_csv("data/study_log.csv")

      plot_confidence_progress(df)
      plot_time_spent(df)

    elif choice == "4":
      print("👋 Happy Studying! Keep going!")
    
    
    else:
        print("❌ Invalid choice. Please try again.")

    
