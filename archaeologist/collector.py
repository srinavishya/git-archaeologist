import subprocess


def get_commits(repo_path):
    """Read a repo's history and return a list of commits.

    Each commit is a dict with: hash, author, date, message, files.
    Each file entry has: path, added, removed.
    """
    cmd = [
        "git", "-C", repo_path, "log",
        "--pretty=format:@@%H|%an|%ad|%s",
        "--date=short",
        "--numstat",
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)

    commits = []
    current = None

    for line in result.stdout.splitlines():
        if line.startswith("@@"):
            commit_hash, author, date, message = line[2:].split("|", 3)
            current = {
                "hash": commit_hash,
                "author": author,
                "date": date,
                "message": message,
                "files": [],
            }
            commits.append(current)
        elif line.strip() and current is not None:
            added, removed, path = line.split("\t", 2)
            current["files"].append({
                "path": path,
                # Binary files show "-" instead of numbers
                "added": 0 if added == "-" else int(added),
                "removed": 0 if removed == "-" else int(removed),
            })

    return commits


def get_deleted_files(repo_path):
    """Return every file that was deleted, newest first.

    Each entry has: path, date, author, message.
    """
    cmd = [
        "git", "-C", repo_path, "-c", "core.quotepath=false", "log",
        "--diff-filter=D", "--name-only",
        "--pretty=format:@@%H|%an|%ad|%s",
        "--date=short",
    ]
    result = subprocess.run(cmd, capture_output=True, text=True, check=True)

    deleted, current = [], None
    for line in result.stdout.splitlines():
        if line.startswith("@@"):
            _, author, date, message = line[2:].split("|", 3)
            current = {"author": author, "date": date, "message": message}
        elif line.strip() and current is not None:
            deleted.append({"path": line.strip(), **current})
    return deleted
