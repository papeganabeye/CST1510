"""
RECORD CHECK  -  my version
===========================

Name  : Pape Gana Beye
Lane  : AI / Data Science
Date  : 2026-12-03

Run it in VS Code:  python template.py
"""

dataset_name = input("Dataset name: ")
rows_loaded = float(input("Rows loaded: "))
rows_expected = float(input("Rows expected: "))

missing_rows = rows_expected - rows_loaded
loaded_percent = (rows_loaded / rows_expected) * 100
# Extra for AI: missing percent shows how incomplete the load is.
missing_percent = (missing_rows / rows_expected) * 100

print()
print("=" * 34)
print(f"  RECORD CHECK  -  {dataset_name}")
print("=" * 34)
print(f"  Rows loaded      : {rows_loaded:>10.2f}")
print(f"  Rows expected    : {rows_expected:>10.2f}")
print(f"  Missing rows     : {missing_rows:>+10.2f}")
print(f"  Loaded percent   : {loaded_percent:>9.2f} %")
print(f"  Missing percent  : {missing_percent:>9.2f} %")
print("=" * 34)
