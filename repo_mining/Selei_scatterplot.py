import csv
import datetime
import matplotlib.pyplot as plt

INPUT_CSV = "file_touches.csv"

weeks = []
files = []
authors = []

author_colors = {}
next_color = 0

def week_from_date(date_str):
    date = datetime.datetime.strptime(date_str, "%Y-%m-%d")
    return date.isocalendar()[1]

with open(INPUT_CSV, "r", encoding = "utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)

    file_index = {}
    file_counter = 0

    for row in reader:
        file = row[0]
        author = row[1]
        date_list = row[2].split(";")

        if file not in file_index:
            file_index[file] = file_counter
            file_counter += 1

        for date in date_list:
            weeks.append(week_from_date(date))
            files.append(file_index[file])
            authors.append(author)

colors = []
for author in authors:
    if author not in author_colors:
        author_colors[author] = next_color
        next_color += 1
    colors.append(author_colors[author])


plt.scatter(weeks, files, c = colors)
plt.xlabel("Week")
plt.ylabel("File")
plt.title("File Touches by Author Over Time")

plt.show()

