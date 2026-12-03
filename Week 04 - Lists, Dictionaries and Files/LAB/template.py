"""
RECORD CHECK  -  my version
===========================

Name  : Pape Gana Beye
Lane  : AI / Data Science
Date  : 2026-12-03

Run it in VS Code:  python template.py
"""


def check_record(value, limit, warning_at=90):
    """Work out missing rows, percent and status for one dataset."""
    difference = limit - value
    percent = (value / limit) * 100
    if percent >= 100:
        status = "OVER LIMIT"
    elif percent >= warning_at:
        status = "WARNING"
    else:
        status = "OK"
    return difference, percent, status


def print_report(label, value, limit, difference, percent, status):
    """Print one bordered report for a dataset load check."""
    print()
    print("=" * 34)
    print(f"  RECORD CHECK  -  {label}")
    print("=" * 34)
    print(f"  Rows loaded : {value:>10.2f}")
    print(f"  Expected    : {limit:>10.2f}")
    print(f"  Missing     : {difference:>+10.2f}")
    print(f"  Of expected : {percent:>9.1f} %")
    print(f"  Status      : {status:>10}")
    print("=" * 34)
    print()


def load_records(path):
    """Read dataset,rows_loaded,rows_expected lines into a list of dicts."""
    records = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            label, value, limit = line.split(",")
            records.append({
                "label": label,
                "value": float(value),
                "limit": float(limit),
            })
    return records


try:
    records = load_records("my_records.txt")
except FileNotFoundError:
    print("my_records.txt not found")
    records = []

over_limit_count = 0

with open("results.txt", "w") as out:
    for record in records:
        difference, percent, status = check_record(record["value"], record["limit"])
        print_report(
            record["label"],
            record["value"],
            record["limit"],
            difference,
            percent,
            status,
        )
        out.write(f"{record['label']},{status}\n")
        if status == "OVER LIMIT":
            over_limit_count += 1

print(f"Checked {len(records)} records. {over_limit_count} were OVER LIMIT.")
