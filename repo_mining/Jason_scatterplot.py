from Jason_authorsFileTouches import countfiles
import csv
import numpy as np
import matplotlib.pyplot as plt

repo = "scottyab/rootbeer"
token = ["8420840282402240"]
dictfiles = {}

data = countfiles(dictfiles, token, repo)

files = sorted({k[0] for k in data.keys()})
weeks = sorted({k[1] for k in data.keys()})
authors = sorted({k[2] for k in data.keys()})

file_x = {f: i for i, f in enumerate(files)}
week_y = {w: i for i, w in enumerate(weeks)}
author_c = {a: i for i, a in enumerate(authors)}

x, y, c = [], [], []

for(weeks, authors), files in dictfiles.items():
    for f in files:
        x.append(file_x[f])
        y.append(week_y[weeks])
        c.append(author_c[authors])

plt.figure(figsize = (14, 8))
plt.scatter(x, y, c = c, s = 20)
plt.xlabel("Files")
plt.ylabel("Weeks")
plt.title("Files edited by Authors and When")

step = max(1, len(weeks) // 10)
plt.yticks(range(0, len(weeks), step), weeks[0::step])

plt.show()


