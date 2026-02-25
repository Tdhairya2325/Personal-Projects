# import pandas as pd
# import sqlite3

# def export_csv():
#     conn = sqlite3.connect("data/habits.db")
#     df = pd.read_sql("SELECT * FROM daily_tasks", conn)
#     df.to_csv("daily_habits.csv", index=False)
#     conn.close()
#     return "daily_habits.csv"


# export.py

import sqlite3
import pandas as pd


def export_csv():
    conn = sqlite3.connect("data/habits.db")
    df = pd.read_sql("SELECT * FROM daily_tasks", conn)
    conn.close()

    if df.empty:
        print("No data to export.")
        return None

    df.to_csv("daily_habits.csv", index=False)
    print("Exported to daily_habits.csv")

    return "daily_habits.csv"
