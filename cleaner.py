import pandas as pd

df = pd.read_csv("raw.csv")

df.drop_duplicates(inplace=True)

df["title"] = df["title"].str.strip()

df["price"] = df["price"].str.replace(r"[^\d.]", "", regex=True).astype(float)

df["availability"] = df["availability"].replace(r"\s+", " ", regex=True)

df["rating"] = df["rating"].fillna("Unknown")

df.to_csv("clean.csv", index=False)

print("Clean data saved")