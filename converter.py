import pandas as pd

df = pd.read_csv("students.csv")

df["Marks"] = df["Marks"].fillna(0)
df["Date"] = df["Date"].fillna("Not Available")

df.to_excel("students.xlsx", index=False)

print("Done! File converted to Excel.")