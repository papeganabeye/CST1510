"""
RECORD CHECK  -  my version
===========================

Name  : Pape Gana Beye
Lane  : AI / Data Science
Date  : 2026-12-03

Run it in VS Code:  python template.py
"""


def status_of(percent):
    """Return OVER LIMIT, WARNING, or OK for a load percent."""
    if percent >= 100:
        return "OVER LIMIT"
    if percent >= 90:
        return "WARNING"
    return "OK"


def check(value, limit):
    """Return missing rows and loaded percent for one dataset."""
    difference = limit - value
    percent = (value / limit) * 100
    return difference, percent


def print_report(label, value, limit, difference, percent, status):
    """Print one bordered report for a dataset load check."""
    print()
    print("=" * 34)
    print(f"  RECORD CHECK  -  {label}")
    print("=" * 34)
    print(f"  Rows loaded      : {value:>10.2f}")
    print(f"  Rows expected    : {limit:>10.2f}")
    print(f"  Missing rows     : {difference:>+10.2f}")
    print(f"  Loaded percent   : {percent:>9.2f} %")
    print(f"  Status           : {status:>10}")
    print("=" * 34)


def main():
    """Ask for datasets until quit; print reports and count OVER LIMIT."""
    over_limit_count = 0
    while True:
        dataset_name = input("Dataset name (or quit): ")
        if dataset_name.lower() == "quit":
            break
        rows_loaded = float(input("Rows loaded: "))
        rows_expected = float(input("Rows expected: "))
        difference, percent = check(rows_loaded, rows_expected)
        status = status_of(percent)
        if status == "OVER LIMIT":
            over_limit_count += 1
        print_report(
            dataset_name, rows_loaded, rows_expected, difference, percent, status
        )
    print(f"Records OVER LIMIT: {over_limit_count}")


if __name__ == "__main__":
    main()
