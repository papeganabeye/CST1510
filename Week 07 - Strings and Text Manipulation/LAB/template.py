"""
RECORD CHECK  -  my version
===========================

Name  : Pape Gana Beye
Lane  : AI / Data Science
Date  : 2026-12-03

Run it in VS Code:  python template.py
"""


def parse_line(raw_line):
    """Parse a messy comma-separated AI dataset line into a dict."""
    raw_line = raw_line.strip().lower()
    name_part, rest = raw_line.split(",", 1)
    record = {"dataset": name_part.strip()}
    for piece in rest.split(","):
        key, value = piece.split("=", 1)
        record[key.strip()] = float(value.strip())
    return record


def status_of(rows, expected):
    """Return OVER LIMIT, WARNING, or OK from rows and expected."""
    percent = (rows / expected) * 100
    if percent >= 100:
        return "OVER LIMIT"
    if percent >= 90:
        return "WARNING"
    return "OK"


raw_records = []
with open("messy_records.txt") as f:
    for line in f:
        line = line.strip()
        if line:
            raw_records.append(line)

flagged = 0
for raw_record in raw_records:
    record = parse_line(raw_record)
    status = status_of(record["rows"], record["expected"])
    print(record, status)
    if status != "OK":
        flagged += 1

print(f"Summary: {len(raw_records)} records, {flagged} flagged")
