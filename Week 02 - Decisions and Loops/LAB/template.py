"""
RECORD CHECK  -  my version
===========================

Name  : Pape Gana Beye
Lane  : AI / Data Science
Date  : 2026-12-03

Run it:   python template.py
"""

over_limit_count = 0

while True:
    dataset = input("Dataset name (or quit): ")
    if dataset.lower() == "quit":
        break

    rows_loaded = float(input("Rows loaded: "))
    rows_expected = float(input("Rows expected: "))

    difference = rows_expected - rows_loaded
    percent = (rows_loaded / rows_expected) * 100

    if percent >= 100:
        status = "OVER LIMIT"
    elif percent >= 90:
        status = "WARNING"
    else:
        status = "OK"

    if status == "OVER LIMIT":
        over_limit_count += 1

    print()
    print("=" * 34)
    print(f"  RECORD CHECK  -  {dataset}")
    print("=" * 34)
    print(f"  Rows loaded      : {rows_loaded:>10.2f}")
    print(f"  Rows expected    : {rows_expected:>10.2f}")
    print(f"  Difference       : {difference:>+10.2f}")
    print(f"  Percent          : {percent:>10.2f}")
    print(f"  Status           : {status:>10}")
    print("=" * 34)

print(f"Records OVER LIMIT: {over_limit_count}")
