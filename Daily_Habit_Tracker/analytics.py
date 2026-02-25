# import matplotlib.pyplot as plt
# import sqlite3
# import pandas as pd

# def show_weekly_trend():
#     conn = sqlite3.connect("data/habits.db")
#     df = pd.read_sql("SELECT date, AVG(score) as avg_score FROM daily_tasks GROUP BY date", conn)
#     conn.close()

#     if df.empty:
#         return

#     plt.figure()
#     plt.plot(df['date'], df['avg_score'], marker='o')
#     plt.title("Weekly Productivity Trend")
#     plt.xlabel("Date")
#     plt.ylabel("Average Score")
#     plt.xticks(rotation=45)
#     plt.tight_layout()
#     plt.show()


# analytics.py

import sqlite3
import pandas as pd
import matplotlib.pyplot as plt


def show_weekly_trend():
    print("show_weekly_trend() called")  # DEBUG LINE

    conn = sqlite3.connect("data/habits.db")
    df = pd.read_sql(
        "SELECT date, AVG(score) as avg_score FROM daily_tasks GROUP BY date",
        conn
    )
    conn.close()

    if df.empty:
        print("No data available")
        return

    plt.figure(figsize=(6, 4))
    plt.plot(df["date"], df["avg_score"], marker="o")
    plt.title("Weekly Productivity Trend")
    plt.xlabel("Date")
    plt.ylabel("Average Score")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
