"""
RECORD CHECK  -  my version
===========================

Name  : Pape Gana Beye
Lane  : AI / Data Science
Date  : 2026-12-03

Run it:   python template.py
"""


class Record:
    """One dataset with rows loaded, rows expected, and a load status."""

    over_limit_count = 0

    def __init__(self, label, value, limit):
        """Store dataset name, rows loaded, and rows expected."""
        self.label = label
        self.value = value
        self.limit = limit

    def status(self):
        """Return OVER LIMIT, WARNING or OK from loaded versus expected."""
        percent = (self.value / self.limit) * 100
        if percent >= 100:
            result = "OVER LIMIT"
        elif percent >= 90:
            result = "WARNING"
        else:
            result = "OK"
        return result


def load_records(path):
    """Read dataset,rows_loaded,rows_expected lines into Record objects."""
    records = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            label, value, limit = line.split(",")
            records.append(Record(label, float(value), float(limit)))
    return records


records = load_records("my_records.txt")
over_limit_count = 0

for record in records:
    status = record.status()
    print()
    print("=" * 34)
    print(f"  RECORD CHECK  -  {record.label}")
    print("=" * 34)
    print(f"  Rows loaded : {record.value:>10.2f}")
    print(f"  Expected    : {record.limit:>10.2f}")
    difference = record.limit - record.value
    percent = (record.value / record.limit) * 100
    print(f"  Difference  : {difference:>+10.2f}")
    print(f"  Of expected : {percent:>9.1f} %")
    print(f"  Status      : {status:>10}")
    print("=" * 34)
    if status == "OVER LIMIT":
        over_limit_count += 1
        Record.over_limit_count += 1

print(f"Checked {len(records)} records. {over_limit_count} were OVER LIMIT.")
