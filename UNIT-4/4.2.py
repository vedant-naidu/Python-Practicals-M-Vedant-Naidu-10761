# Name        : M Vedant Naidu
# Roll Number : RU-25-10761
# Unit        : 4
# Question    : 4.2 - Structured Data ETL Pipeline (CSV -> JSON & XML)

import csv
import json
import os
import xml.etree.ElementTree as ET
from html import escape

FOLDER = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(FOLDER, "students.csv")
JSON_FILE = os.path.join(FOLDER, "students_cleaned.json")
XML_FILE = os.path.join(FOLDER, "students_cleaned.xml")
HTML_FILE = os.path.join(FOLDER, "students_report.html")
THRESHOLD = 60
FIELDS = ["ID", "Name", "Branch", "Score", "Status"]

data = [
    [101, "Aarav", "CSE", 88, "Active"],
    [102, "Diya", "IT", 76, "Active"],
    [103, "Rohan", "ECE", 54, "Active"],
    [104, "Sneha", "CSE", 92, "Active"],
    [105, "Karan", "IT", 45, "Inactive"],
    [106, "Meera", "ECE", 81, "Active"],
    [107, "Arjun", "CSE", 67, "Active"],
    [108, "Pooja", "IT", 73, "Active"],
    [109, "Vikas", "ECE", 59, "Inactive"],
    [110, "Ishita", "CSE", 95, "Active"],
    [111, "Nikhil", "IT", 62, "Active"],
    [112, "Riya", "ECE", 70, "Active"],
]

# Create the CSV file
with open(CSV_FILE, "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(FIELDS)
    writer.writerows(data)

# Extract
with open(CSV_FILE, "r", newline="") as file:
    records = list(csv.DictReader(file))

for record in records:
    record["ID"] = int(record["ID"])
    record["Score"] = int(record["Score"])

# Transform: summary statistics
scores = [r["Score"] for r in records]
groups = {}
for record in records:
    groups[record["Branch"]] = groups.get(record["Branch"], 0) + 1

summary = {
    "mean": round(sum(scores) / len(scores), 2),
    "min": min(scores),
    "max": max(scores),
    "count_per_branch": groups,
}

# Filter records meeting the threshold
cleaned = [r for r in records if r["Score"] >= THRESHOLD]

# Load: JSON
with open(JSON_FILE, "w") as file:
    json.dump({"summary": summary, "records": cleaned}, file, indent=4)

# Load: XML
root = ET.Element("students")
for record in cleaned:
    student = ET.SubElement(root, "student", id=str(record["ID"]))
    for field in FIELDS[1:]:
        ET.SubElement(student, field.lower()).text = str(record[field])
tree = ET.ElementTree(root)
ET.indent(tree)
tree.write(XML_FILE, encoding="utf-8", xml_declaration=True)

# Load: styled HTML table
header = "".join(f"<th>{field}</th>" for field in FIELDS)
rows = ""
for record in cleaned:
    cells = "".join(f"<td>{escape(str(record[field]))}</td>" for field in FIELDS)
    rows += f"<tr>{cells}</tr>\n"

html = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Student Report</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 30px; }}
  table {{ border-collapse: collapse; width: 60%; }}
  th, td {{ border: 1px solid #999; padding: 8px; text-align: center; }}
  th {{ background: #1f4e79; color: white; }}
  tr:nth-child(even) {{ background: #eef3f8; }}
</style>
</head>
<body>
<h2>Students scoring {THRESHOLD} or above</h2>
<p>Mean: {summary['mean']} | Min: {summary['min']} | Max: {summary['max']}</p>
<p>Count per branch: {", ".join(f"{k}: {v}" for k, v in groups.items())}</p>
<table>
<tr>{header}</tr>
{rows}</table>
</body>
</html>
"""
with open(HTML_FILE, "w", encoding="utf-8") as file:
    file.write(html)

print("Summary:", summary)
print(f"{len(cleaned)} of {len(records)} records exported to JSON, XML and HTML.")