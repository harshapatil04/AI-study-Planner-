# streamlit_app.py
import streamlit as st
import pandas as pd

from planner.data_manager import add_entry
from planner.analyzer import analyze_weak_topics
from planner.scheduler import generate_study_plan
from planner.visualizer import plot_confidence_progress, plot_time_spent

st.set_page_config(page_title="AI Study Planner", layout="centered")

st.title("📘 Adaptive AI Study Planner")

menu = st.sidebar.selectbox(
    "Choose Action",
    ["Add Study Entry", "Generate Study Plan", "View Progress","ML Prediction"]
)

# ---------------- ADD ENTRY ----------------
if menu == "Add Study Entry":
    st.subheader("➕ Add Study Session")

    subject = st.text_input("Subject")
    topic = st.text_input("Topic")
    time_spent = st.number_input("Time Spent (minutes)", min_value=1)
    confidence = st.slider("Confidence Level", 1, 5)
    score = st.number_input("Score (optional)", min_value=0, max_value=100)

    if st.button("Save Entry"):
        add_entry(subject, topic, time_spent, confidence, score)
        st.success("Study entry saved successfully!")

# ---------------- STUDY PLAN ----------------
elif menu == "Generate Study Plan":
    st.subheader("📅 Tomorrow's Adaptive Study Plan")

    total_time = st.slider("Total Study Time (minutes)", 30, 300, 120)

    df = pd.read_csv("data/study_log.csv")
    analysis = analyze_weak_topics(df)
    plan = generate_study_plan(analysis, total_time)

    for topic, time in plan.items():
        st.write(f"🔹 **{topic}** → {time} minutes")

# ---------------- VISUALIZATION ----------------
elif menu == "View Progress":
    st.subheader("📊 Study Progress")

    df = pd.read_csv("data/study_log.csv")

    st.write("### Confidence per Topic")
    st.bar_chart(df.groupby("topic")["confidence"].mean())

    st.write("### Time Spent per Topic")
    st.bar_chart(df.groupby("topic")["time_spent"].sum())
elif menu == "ML Prediction":
    st.subheader("🤖 Confidence Prediction (ML)")

    from planner.ml_model import train_confidence_model, predict_confidence

    df = pd.read_csv("data/study_log.csv")

    if len(df) < 5:
        st.warning("Add at least 5 study entries to train the model.")
    else:
        model, accuracy = train_confidence_model(df)
        st.write(f"📈 Model Accuracy: {round(accuracy*100, 2)}%")

        time_spent = st.slider("Planned Study Time (minutes)", 10, 180, 60)
        score = st.slider("Expected Score", 0, 100, 70)

        if st.button("Predict Confidence"):
            predicted_conf = predict_confidence(model, time_spent, score)
            st.success(f"Predicted Confidence Level: {predicted_conf} / 5")
