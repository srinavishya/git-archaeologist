import argparse
import os

from .collector import get_commits, get_deleted_files
from . import analyzer as a
from .report import build_report


def main():
    parser = argparse.ArgumentParser(
        description="Git Archaeologist: turn a repo's history into an excavation report")
    parser.add_argument("repo", help="path to a Git repository")
    parser.add_argument("--out", default="report.html", help="output HTML file")
    args = parser.parse_args()

    commits = get_commits(args.repo)
    deleted = get_deleted_files(args.repo)
    data = {
        "repo_name": os.path.basename(os.path.abspath(args.repo)),
        "summary": a.summary(commits),
        "hot": a.hot_spots(commits),
        "daily": a.commits_per_day(commits),
        "authors": a.authors(commits),
        "timeline": a.growth_timeline(commits),
        "deleted_total": len(deleted),
        "graveyard": a.graveyard(deleted),
    }
    build_report(data, args.out)
    print(f"Excavation report saved to {args.out}")


if __name__ == "__main__":
    main()