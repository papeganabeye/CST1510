"""
RECORD CHECK  -  my version
===========================

Name  : Pape Gana Beye
Lane  : AI / Data Science
Date  : 2026-12-03

Run it in VS Code:  python template.py
"""

over_limit_count = 0

while True:
    dataset_name = input("Dataset name (or quit): ")
    if dataset_name.lower() == "quit":
        break

    rows_loaded = float(input("Rows loaded: "))
    rows_expected = float(input("Rows expected: "))

    missing_rows = rows_expected - rows_loaded
    loaded_percent = (rows_loaded / rows_expected) * 100

    if loaded_percent >= 100:
        status = "OVER LIMIT"
    elif loaded_percent >= 90:
        status = "WARNING"
    else:
        status = "OK"

    if status == "OVER LIMIT":
        over_limit_count += 1

    print()
    print("=" * 34)
    print(f"  RECORD CHECK  -  {dataset_name}")
    print("=" * 34)
    print(f"  Rows loaded      : {rows_loaded:>10.2f}")
    print(f"  Rows expected    : {rows_expected:>10.2f}")
    print(f"  Missing rows     : {missing_rows:>+10.2f}")
    print(f"  Loaded percent   : {loaded_percent:>9.2f} %")
    print(f"  Status           : {status:>10}")
    print("=" * 34)

print(f"Records OVER LIMIT: {over_limit_count}")
