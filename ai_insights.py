import pandas as pd

df = pd.read_csv("clean.csv")

avg_price = round(df["price"].mean(), 2)
max_price = round(df["price"].max(), 2)
min_price = round(df["price"].min(), 2)

highest = df.loc[df["price"].idxmax(), "title"]
lowest = df.loc[df["price"].idxmin(), "title"]

top_rating = df["rating"].value_counts().idxmax()

print("=== AI MARKET INSIGHTS ===")
print(f"Average Market Price: £{avg_price}")
print(f"Highest Priced Product: {highest} (£{max_price})")
print(f"Lowest Priced Product: {lowest} (£{min_price})")
print(f"Most Common Rating: {top_rating}")
print("Recommendation: Focus pricing around average market range.")