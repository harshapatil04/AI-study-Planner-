# planner/visualizer.py
import pandas as pd
import matplotlib.pyplot as plt

def plot_confidence_progress(df):
    topic_conf = df.groupby("topic")["confidence"].mean()

    plt.figure()
    topic_conf.plot(kind="bar")
    plt.title("Average Confidence per Topic")
    plt.xlabel("Topic")
    plt.ylabel("Confidence (1-5)")
    plt.tight_layout()
    plt.show()

def plot_time_spent(df):
    topic_time = df.groupby("topic")["time_spent"].sum()

    plt.figure()
    topic_time.plot(kind="bar")
    plt.title("Total Time Spent per Topic")
    plt.xlabel("Topic")
    plt.ylabel("Minutes")
    plt.tight_layout()
    plt.show()
