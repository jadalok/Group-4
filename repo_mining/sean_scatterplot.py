import csv
import matplotlib.pyplot as plt
from datetime import datetime
from collections import defaultdict

# -----------------------------
# Load CSV data
# -----------------------------

csv_file = "sean_authors_file_touches.csv"

data = []

with open(csv_file, newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        filename = row["Filename"]
        author = row["Author"]
        date_str = row["Date"]

        date_obj = datetime.strptime(date_str, "%Y-%m-%dT%H:%M:%SZ")
        week = date_obj.isocalendar()[1]  # week number

        data.append((filename, author, week))

# -----------------------------
# Map files to Y-axis numbers
# -----------------------------

files = sorted(set(d[0] for d in data))
file_to_y = {file: i for i, file in enumerate(files)}

# -----------------------------
# Group data by author
# -----------------------------

author_points = defaultdict(list)

for filename, author, week in data:
    author_points[author].append((week, file_to_y[filename]))

# -----------------------------
# Scatter plot
# -----------------------------

plt.figure(figsize=(12, 6))

for author, points in author_points.items():
    x = [p[0] for p in points]  # weeks
    y = [p[1] for p in points]  # file indices
    plt.scatter(x, y, label=author)

plt.yticks(range(len(files)), files)
plt.xlabel("Week Number")
plt.ylabel("File")
plt.title("File Touches Over Time by Author")
plt.legend()
plt.tight_layout()

plt.show()
