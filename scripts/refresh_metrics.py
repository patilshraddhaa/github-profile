"""Refresh this calendar year's GitHub metrics using the runner's GitHub token."""
import datetime as dt
import json
import os
from pathlib import Path
import re
import urllib.request

ROOT = Path(__file__).resolve().parents[1]


def main():
    today = dt.datetime.now(dt.timezone.utc).date()
    query = '''query($login:String!, $from:DateTime!, $to:DateTime!) {
      user(login:$login) { contributionsCollection(from:$from, to:$to) {
        totalCommitContributions totalPullRequestContributions
        contributionCalendar { totalContributions }
      } }
    }'''
    payload = {"query": query, "variables": {
        "login": "patilshraddhaa", "from": f"{today.year}-01-01T00:00:00Z",
        "to": f"{today}T23:59:59Z"}}
    request = urllib.request.Request(
        "https://api.github.com/graphql", data=json.dumps(payload).encode(),
        headers={"Authorization": "Bearer " + os.environ["GITHUB_TOKEN"],
                 "User-Agent": "github-profile", "Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=30) as response:
        result = json.load(response)
    if result.get("errors"):
        raise RuntimeError(result["errors"])
    c = result["data"]["user"]["contributionsCollection"]
    values = [c["contributionCalendar"]["totalContributions"],
              c["totalCommitContributions"], c["totalPullRequestContributions"]]
    row = " | ".join(f"**{v:,}**" for v in values)
    content = ("| Contributions | Commits | Pull requests |\n"
               "| :---: | :---: | :---: |\n| " + row + " |\n\n"
               f"<sub>{today.year} · Updated {today:%b %d, %Y} UTC · Counts reported by GitHub; "
               "private work may be excluded.</sub>")
    path = ROOT / "README.md"
    updated, count = re.subn(
        r"<!-- metrics:start -->.*?<!-- metrics:end -->",
        "<!-- metrics:start -->\n" + content + "\n<!-- metrics:end -->",
        path.read_text(), flags=re.S)
    if count != 1:
        raise ValueError("README must contain exactly one metrics block")
    path.write_text(updated)
    print("Updated GitHub metrics:", *values)


if __name__ == "__main__":
    main()
