# Name        : M Vedant Naidu
# Roll Number : RU-25-10761
# Unit        : 4
# Question    : 4.1 - Multi-File Log Analyzer & Report Generator

import os
import string
from datetime import datetime, timedelta

# Keep all files in the same folder as this script
FOLDER = os.path.dirname(os.path.abspath(__file__))
LOG_FILE = os.path.join(FOLDER, "server.log")
REPORT_FILE = os.path.join(FOLDER, "report.txt")
AUDIT_FILE = os.path.join(FOLDER, "audit.txt")

events = [
    ("INFO", "Server started successfully"),
    ("INFO", "User login successful"),
    ("INFO", "Database connection established"),
    ("WARNING", "High memory usage detected"),
    ("INFO", "User request processed"),
    ("ERROR", "Database connection failed"),
    ("INFO", "Database connection restored"),
    ("WARNING", "Disk space running low"),
    ("INFO", "Backup process started"),
    ("INFO", "Backup process completed"),
    ("ERROR", "User login failed"),
    ("WARNING", "Multiple failed login attempts"),
    ("INFO", "User logout successful"),
    ("INFO", "Cache cleared successfully"),
    ("ERROR", "File not found on server"),
    ("INFO", "User request processed"),
    ("WARNING", "High CPU usage detected"),
    ("ERROR", "Request timeout on server"),
    ("INFO", "Security scan completed"),
    ("INFO", "User login successful"),
    ("WARNING", "Server response is slow"),
    ("INFO", "Server shutdown completed"),
]

# Write mode: create the sample log file
start = datetime(2026, 12, 1, 9, 0, 0)
with open(LOG_FILE, "w") as file:
    for i, (level, message) in enumerate(events):
        stamp = start + timedelta(minutes=7 * i)
        file.write(f"{stamp:%Y-%m-%d %H:%M:%S} {level} {message}\n")

# Read mode: analyse the log file
lines = words = characters = 0
levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}
frequency = {}

with open(LOG_FILE, "r") as file:
    for line in file:
        parts = line.split()
        lines += 1
        words += len(parts)
        characters += len(line)
        levels[parts[2]] += 1
        for word in parts[3:]:          # message words only
            word = word.strip(string.punctuation).lower()
            if word:
                frequency[word] = frequency.get(word, 0) + 1

top_five = sorted(frequency.items(), key=lambda item: item[1], reverse=True)[:5]

# Write mode: formatted report
with open(REPORT_FILE, "w") as report:
    report.write("========== SERVER LOG REPORT ==========\n")
    report.write(f"Total lines      : {lines}\n")
    report.write(f"Total words      : {words}\n")
    report.write(f"Total characters : {characters}\n")
    report.write("\nSeverity levels:\n")
    for level, count in levels.items():
        report.write(f"  {level:<8}: {count}\n")
    report.write("\nTop 5 frequent words:\n")
    for word, count in top_five:
        report.write(f"  {word:<12}: {count}\n")

# Append mode: execution timestamp log
with open(AUDIT_FILE, "a") as audit:
    audit.write(f"Analyzer executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

with open(REPORT_FILE, "r") as report:
    print(report.read())