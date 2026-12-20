# Name: sazia parveen
# Roll Number: Ru-25-11319
# Unit: 4
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from xml.dom import minidom

THRESHOLD = 60

RECORDS = [
    ("S01", "Anil Rao", "CSE", 78, "Pass"),
    ("S02", "Sara Khan", "ECE", 85, "Pass"),
    ("S03", "Ravi Patel", "CSE", 45, "Fail"),
    ("S04", "Neha Joshi", "ME", 92, "Pass"),
    ("S05", "Karan Mehta", "ECE", 58, "Fail"),
    ("S06", "Divya Nair", "CSE", 67, "Pass"),
    ("S07", "Imran Ali", "ME", 73, "Pass"),
    ("S08", "Pooja Sharma", "ECE", 88, "Pass"),
    ("S09", "Vikas Singh", "ME", 39, "Fail"),
    ("S10", "Meera Iyer", "CSE", 95, "Pass"),
    ("S11", "Rohit Verma", "ECE", 61, "Pass"),
    ("S12", "Tina Das", "ME", 54, "Fail"),
]


def create_csv():
    with open("students.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
        writer.writerows(RECORDS)
    print(f"Created students.csv with {len(RECORDS)} records.")


def read_csv():
    rows = []
    with open("students.csv", newline="") as f:
        for row in csv.DictReader(f):
            row["Score"] = int(row["Score"])
            rows.append(row)
    return rows


def summary(rows):
    scores = [r["Score"] for r in rows]
    groups = defaultdict(list)
    for r in rows:
        groups[r["Branch"]].append(r["Score"])
    return {
        "overall": {"count": len(scores),
                    "mean": round(sum(scores) / len(scores), 2),
                    "min": min(scores), "max": max(scores)},
        "per_branch": {b: {"count": len(v), "mean": round(sum(v) / len(v), 2)}
                       for b, v in groups.items()},
    }


def export_json(filtered, stats):
    with open("students_clean.json", "w") as f:
        json.dump({"threshold": THRESHOLD, "summary": stats, "records": filtered},
                  f, indent=4)


def export_xml(filtered):
    root = ET.Element("students", threshold=str(THRESHOLD))
    for r in filtered:
        student = ET.SubElement(root, "student", id=r["ID"])
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(student, key.lower()).text = str(r[key])
    pretty = minidom.parseString(
        ET.tostring(root, encoding="unicode")).toprettyxml(indent="  ")
    with open("students_clean.xml", "w") as f:
        f.write(pretty)


def export_html(filtered, stats):
    rows_html = "\n".join(
        f"      <tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td>"
        f"<td>{r['Score']}</td><td>{r['Status']}</td></tr>"
        for r in filtered
    )
    o = stats["overall"]
    html = f"""<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Student Report</title>
  <style>
    body {{ font-family: Arial, sans-serif; margin: 30px; }}
    table {{ border-collapse: collapse; width: 70%; }}
    th, td {{ border: 1px solid #999; padding: 8px 12px; text-align: left; }}
    th {{ background: #2c5282; color: white; }}
    tr:nth-child(even) {{ background: #f2f6fc; }}
  </style>
</head>
<body>
  <h2>Students scoring {THRESHOLD} or above</h2>
  <p>Overall: count={o['count']}, mean={o['mean']}, min={o['min']}, max={o['max']}</p>
  <table>
    <thead><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr></thead>
    <tbody>
{rows_html}
    </tbody>
  </table>
</body>
</html>
"""
    with open("students_report.html", "w") as f:
        f.write(html)


def main():
    create_csv()
    rows = read_csv()
    stats = summary(rows)
    print("\nOverall:", stats["overall"])
    for branch, s in stats["per_branch"].items():
        print(f"  {branch}: {s}")

    filtered = [r for r in rows if r["Score"] >= THRESHOLD]
    print(f"\nRecords with Score >= {THRESHOLD}: {len(filtered)} of {len(rows)}")

    export_json(filtered, stats)
    export_xml(filtered)
    export_html(filtered, stats)
    print("Exported: students_clean.json, students_clean.xml, students_report.html")


if __name__ == "__main__":
    main()
