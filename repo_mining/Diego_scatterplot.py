import matplotlib.pyplot as plt
import pandas as pd

# load csv information/data into pandas dataframe
df = pd.read_csv('files_authors_dates.csv', parse_dates=['Date'])

# assign a numeric index to each file that was touched (x axis)
df['file_index'] = df['Filename'].rank(method='dense').astype(int) - 1

# calc project lifetime (y axis)
start_date = df['Date'].min()
df['weeks'] = (df['Date'] - start_date).dt.days / 7

# assign colors to each author
authors = df['Author'].unique()
colors = plt.cm.get_cmap('tab20', len(authors))
author_to_color = {author: colors(i) for i, author in enumerate(authors)}
df['color'] = df['Author'].map(author_to_color)

# plot scatter plot to be used in executive summary
plt.scatter(df['file_index'], df['weeks'], c=df['color'], alpha=0.7)

plt.xlabel("File")
plt.ylabel("Weeks")
plt.title("File Changes Made Over Project Lifetime")

for author in authors:
    plt.scatter([], [], c=[author_to_color[author]], label=author)
plt.legend(title="Author", bbox_to_anchor=(1.05, 1), loc='upper left')

plt.tight_layout()
plt.show()

# plot histogram of touches per author to show author with most contributions
df['Author'].value_counts().plot(kind='bar', color='orange')
plt.xlabel("Author")
plt.ylabel("Number of Commits")
plt.title("Commits Per Author")
plt.tight_layout()
plt.show()