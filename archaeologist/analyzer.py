from collections import Counter


def summary(commits):
    """Basic facts about the whole repo."""
    if not commits:
        return {"total_commits": 0, "first_date": None,
                "last_date": None, "contributors": 0}
    dates = sorted(c["date"] for c in commits)
    return {
        "total_commits": len(commits),
        "first_date": dates[0],
        "last_date": dates[-1],
        "contributors": len({c["author"] for c in commits}),
    }


def hot_spots(commits, top=10):
    """Files that were changed in the most commits."""
    counter = Counter(f["path"] for c in commits for f in c["files"])
    return counter.most_common(top)


def commits_per_day(commits):
    """How many commits happened on each date, oldest first."""
    counter = Counter(c["date"] for c in commits)
    return dict(sorted(counter.items()))


def authors(commits, top=10):
    """Contributors ranked by number of commits."""
    counter = Counter(c["author"] for c in commits)
    return counter.most_common(top)


def growth_timeline(commits):
    """Running total of lines in the project after each day.

    Total = lines added minus lines removed, accumulated over time.
    """
    net_per_day = Counter()
    for c in commits:
        for f in c["files"]:
            net_per_day[c["date"]] += f["added"] - f["removed"]

    timeline, total = [], 0
    for date in sorted(net_per_day):
        total += net_per_day[date]
        timeline.append((date, total))
    return timeline


def graveyard(deleted, top=15):
    """The most recently deleted files."""
    return deleted[:top]
