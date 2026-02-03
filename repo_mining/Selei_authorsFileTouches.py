import subprocess
import csv

COLLECTFILES_CSV = "data/file_rootbeer.csv"

SOURCE_EXISTS = [".py", ".c", ".cpp", ".h", ".java"]

def is_source_file(filename):
    for ext in SOURCE_EXISTS:
        if filename.lower().endswith(ext):
            return True
    return False

def read_files_from_csv(csv_name):
    files = []

    with open(csv_name, "r", newline = "", encoding="utf-8") as f:
        reader = csv.reader(f)

        for row in reader:
            if len(row) == 0:
                continue
        
            first_cell = row[0].strip()

            if first_cell.lower() in ["file", "filename", "path", "filepath"]:
                continue
        
            files.append(first_cell)

        return files
    
def get_git_log(filename):
    cmd = [
        "git", "log",
        "--date=short",
        "--pretty=format:%an|%ad",
        "--",
        filename
    ]

    result = subprocess.run(cmd, text = True, capture_output = True)
    return result.stdout.splitlines()

def main():
    files = read_files_from_csv(COLLECTFILES_CSV)

    for file in files:
        if not is_source_file(file):
            continue

        print("File: ", file)

        logs = get_git_log(file)

        if len(logs) == 0:
            print("No commits found")
        else:
            for line in logs:
                if "|" in line:
                    author, date = line.split ("|", 1)
                    print("Author: ", author, "Date: ", date)

        print()

main()


