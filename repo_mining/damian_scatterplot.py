import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv('./data/file_rootbeer.csv')
df["timestamp"] = pd.to_datetime(df["Date"])

df["month"] = df["timestamp"].dt.to_period("M")
df["file_id"], uniques = pd.factorize(df["Filename"])

#Scatter plot that shows how many commits were made over time

#Scale dots based on number of commits
group = (df.groupby(["file_id", "month"]).size().reset_index(name='counts'))
x = group["file_id"]
y = group["month"].dt.to_timestamp()
base_size = 20
sizes = base_size + group["counts"] * 15

#Set up colors
cmap = plt.get_cmap("tab20")
colors = group["file_id"] % cmap.N

plt.grid(color='lightgray', linestyle='--', linewidth=0.5)
plt.scatter( x, y, c=colors, cmap=cmap, s=sizes, alpha=0.7)
plt.xlabel('File ID')
plt.ylabel('Date')

plt.show()


#Bar chart to show who is making edits (I went for a bar chart instead of histogram b/c bar chart handled this data better.)
counts = df["Author"].value_counts()
counts = counts[counts > 10]  # Show only authors with more than 5 commits

plt.figure(figsize=(10, 5))
counts.plot(kind="bar")

plt.xlabel("Author")
plt.ylabel("Number of Commits")
plt.title("Commits per Author")
plt.tight_layout()
plt.show()



#Bar chart like the one above, but only from the 2023 onwards.

df_filtered = df[df["timestamp"].dt.year >= 2023]
counts_filtered = df_filtered["Author"].value_counts()

plt.figure(figsize=(10, 5))
counts_filtered.plot(kind="bar")

plt.xlabel("Author")
plt.ylabel("Number of Commits")
plt.title("Commits per Author (2023 onwards)")
plt.tight_layout()
plt.show()