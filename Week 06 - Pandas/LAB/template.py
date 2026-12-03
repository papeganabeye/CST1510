"""
RECORD CHECK  -  my version
===========================

Name  : Pape Gana Beye
Lane  : AI / Data Science
Date  : 2026-12-03

Run it in VS Code:  python template.py
"""

import pandas as pd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("my_records.csv")

df["percent"] = (df["rows_loaded"] / df["rows_expected"]) * 100
df["status"] = df["percent"].apply(
    lambda p: "OVER LIMIT" if p >= 100 else ("WARNING" if p >= 90 else "OK")
)

print(df)

non_ok = df[df["status"] != "OK"]
print(non_ok)

print(df.groupby("status").size())

df.to_csv("records_report.csv", index=False)

counts = df["status"].value_counts()
counts.plot(kind="bar")
plt.title("Status counts by dataset")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("status_counts.png")
