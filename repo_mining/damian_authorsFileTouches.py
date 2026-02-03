import json
import requests
import csv

import os

if not os.path.exists("data"):
 os.makedirs("data")

# GitHub Authentication function
def github_auth(url, lsttoken, ct):
    jsonData = None
    try:
        ct = ct % len(lstTokens)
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

                commit_author = shaDetails['commit']['author']
                author = commit_author['name']
                date = commit_author['date']
                filesjson = shaDetails['files']

                for filenameObj in filesjson:
                    if filenameObj['filename'].endswith(('.cpp', '.h', '.java', '.kt', '.mk')):
                        filename = filenameObj['filename']
                        if filename not in dictfiles:
                            dictfiles[filename] = []
                        
                        dictfiles[filename].append({"author": author, "date": date})

                        #Commenting out the print to speed things up.
                        #print(filename, author, date)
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
print('Total number of files: ' + str(len(dictfiles)))

file = repo.split('/')[1]
# change this to the path of your file
fileOutput = 'data/file_' + file + '.csv'
rows = ["Filename", "Touches"]
with open(fileOutput, 'w', newline='', encoding='utf-8') as fileCSV:
    writer = csv.writer(fileCSV)

    # CSV header
    writer.writerow(["Filename", "Author", "Date"])

    bigcount = 0
    bigfilename = None

    for filename, commits in dictfiles.items():
        touch_count = len(commits)

        # Track most-touched file
        if touch_count > bigcount:
            bigcount = touch_count
            bigfilename = filename

        # Write one row per commit
        for commit in commits:
            writer.writerow([
                filename,
                commit["author"],
                commit["date"]
            ])

print(f'The file {bigfilename} has been touched {bigcount} times.')