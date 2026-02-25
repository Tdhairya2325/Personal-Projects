# import sqlite3
# import pandas as pd

# def generate_insights():
#     conn = sqlite3.connect("data/habits.db")
#     df = pd.read_sql("SELECT * FROM daily_tasks", conn)
#     conn.close()

#     insights = []

#     if df.empty:
#         return ["No data yet. Start logging your habits!"]

#     if df[df['task'] == 'Water Intake']['score'].mean() < 6:
#         insights.append("💧 Increase water intake for better focus.")

#     if df[df['task'] == 'Sleep Routine']['score'].mean() < 5:
#         insights.append("😴 Poor sleep is affecting your productivity.")

#     if df[df['task'] == 'Gym']['score'].mean() > 7:
#         insights.append("💪 Physical activity is boosting your performance.")

#     if not insights:
#         insights.append("✅ Great consistency! Keep it up.")

#     return insights


# insights.py

import sqlite3
import pandas as pd


def generate_insights():
    conn = sqlite3.connect("data/habits.db")
    df = pd.read_sql("SELECT * FROM daily_tasks", conn)
    conn.close()

    if df.empty:
        return ["No data yet. Start logging your habits!"]

    insights = []

    def avg(task):
        subset = df[df["task"] == task]
        return subset["score"].mean() if not subset.empty else None

    if avg("Water Intake") is not None and avg("Water Intake") < 6:
        insights.append("💧 Your water intake is low. Try drinking more water.")

    if avg("Sleep Routine") is not None and avg("Sleep Routine") < 5:
        insights.append("😴 Poor sleep is affecting your productivity.")

    if avg("Gym") is not None and avg("Gym") >= 7:
        insights.append("💪 Regular workouts are positively impacting your performance.")

    if not insights:
        insights.append("✅ You’re doing great! Keep maintaining consistency.")

    return insights
