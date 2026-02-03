import colorsys
import json
from matplotlib.lines import Line2D
import requests
import csv
import random
import os

import matplotlib.pyplot as plt
from datetime import datetime

if not os.path.exists("data"):
    os.makedirs("data")

# GitHub Authentication function
def github_auth(url, lsttoken, ct):
    jsonData = None
    try:
        ct = ct % len(lsttoken)
        headers = {'Authorization': 'Bearer {}'.format(lsttoken[ct])}
        request = requests.get(url, headers=headers)
        jsonData = json.loads(request.content)
        ct += 1
    except Exception as e:
        pass
        print(e)
    return jsonData, ct

# @dictFiles, empty dictionary of files
# @lstTokens, GitHub authentication tokens
# @repo, GitHub repo
def countfiles(dictfiles, lsttokens, repo):
    ipage = 1  # url page counter
    ct = 0  # token counter
    try:
        # loop though all the commit pages until the last returned empty page
        while True:
            spage = str(ipage)
            commitsUrl = 'https://api.github.com/repos/' + repo + '/commits?page=' + spage + '&per_page=100'
            jsonCommits, ct = github_auth(commitsUrl, lsttokens, ct)

            # break out of the while loop if there are no more commits in the pages
            if len(jsonCommits) == 0:
                break
            # iterate through the list of commits in  spage
            for shaObject in jsonCommits:
                sha = shaObject['sha']
                # For each commit, use the GitHub commit API to extract the files touched by the commit
                shaUrl = 'https://api.github.com/repos/' + repo + '/commits/' + sha
                shaDetails, ct = github_auth(shaUrl, lsttokens, ct)
                filesjson = shaDetails['files']
                for filenameObj in filesjson:
                    filename = filenameObj['filename']

                    #Checks if the file is of the desired type
                    if any(filename.endswith(ext) for ext in [".java", ".cpp", ".c", ".kt", ".kts"]):
                        
                        # Extract author and date information
                        author = shaDetails['commit']['author']['name']  
                        date_str = shaDetails['commit']['author']['date']

                        # Parse the date string into a datetime object
                        date = datetime.fromisoformat(date_str.replace("Z", ""))

                        # Convert to year-week format
                        year, week, _ = date.isocalendar()
                        week_id = f"{year}-W{week}"

                        # Use (week_id, author) as key and maintain a set of unique files touched
                        key = (week_id, author)
                        if key not in dictfiles:
                            dictfiles[key] = set()
                        dictfiles[key].add(filename)
                        
            ipage += 1
    except:
        print("Error receiving data")
        exit(0)
# GitHub repo
repo = 'scottyab/rootbeer'
# repo = 'Skyscanner/backpack' # This repo is commit heavy. It takes long to finish executing
# repo = 'k9mail/k-9' # This repo is commit heavy. It takes long to finish executing
# repo = 'mendhak/gpslogger'


# put your tokens here
# Remember to empty the list when going to commit to GitHub.
# Otherwise they will all be reverted and you will have to re-create them
# I would advise to create more than one token for repos with heavy commits
lstTokens = ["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"]

dictfiles = dict()
countfiles(dictfiles, lstTokens, repo)

# Plotting the distribution of file touches
# Collect all unique weeks and files
all_weeks = sorted({week for (week, author) in dictfiles.keys()})
all_files = sorted({f for files in dictfiles.values() for f in files})
all_authors = sorted({author for (week, author) in dictfiles.keys()})

num_authors = len(all_authors)

author_color = {
    author: colorsys.hsv_to_rgb(i / num_authors, 0.8, 0.9)
    for i, author in enumerate(all_authors)
}

# Create index mappings
week_idx = {w: i for i, w in enumerate(all_weeks)}
file_idx = {f: i for i, f in enumerate(all_files)}
author_idx = {a: i for i, a in enumerate(all_authors)}

# Initialize lists
legend_elements = []
x, y, c = [], [], []
JITTER = 0.15
# Prepare data for scatter plot
for (week, author), files in dictfiles.items():
    for f in files:
        x.append(file_idx[f] + random.uniform(-JITTER, JITTER))
        y.append(week_idx[week] + random.uniform(-JITTER, JITTER))
        c.append(author_color[author])  # color by person

# Create legend elements
for author, idx in author_idx.items():
    legend_elements.append(
        Line2D(
            [0], [0],
            marker='o',
            color='w',
            label=author,
            markerfacecolor=author_color[author],
            markersize=8
        )
    )

# Create scatter plot with legend 
plt.figure(figsize=(14, 10))
plt.scatter(x, y, c=c, s=25, alpha=0.7)
plt.xlabel("Files")
plt.ylabel("Weeks")
plt.title(f"File Touches Over Time in {repo}")
plt.legend(handles=legend_elements, title='Authors', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout(rect=[0.08, 0, 0.8, 1])
step = max(1, len(all_weeks) // 10)
plt.yticks(range(0, len(all_weeks), step), all_weeks[0::step])

plt.show()
