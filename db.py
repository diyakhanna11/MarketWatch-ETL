import sqlite3
import pandas as pd

conn = sqlite3.connect("marketwatch.db")

df = pd.read_csv("clean.csv")

df.to_sql("products", conn, if_exists="replace", index=False)

conn.close()

print("Database updated")