import os
import json
import requests
from database.db import init_db, save_review


def post_pr_comment(message):
    # ALWAYS initialize DB
    init_db()

    token = os.getenv("GITHUB_TOKEN")
    repo = os.getenv("GITHUB_REPOSITORY")
    event_path = os.getenv("GITHUB_EVENT_PATH")

    # LOCAL RUN (no GitHub Actions)
    if not token or not event_path:
        print("Not running inside GitHub Actions")
        save_review("local/repo", 0, message)
        return

    # CI RUN
    with open(event_path, "r") as file:
        event_data = json.load(file)

    pr_number = event_data["pull_request"]["number"]

    save_review(repo, pr_number, message)

    url = f"https://api.github.com/repos/{repo}/issues/{pr_number}/comments"

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json"
    }

    payload = {
        "body": f"## 🤖 Intelligent CI Code Review\n\n{message}"
    }

    response = requests.post(url, headers=headers, json=payload)

    if response.status_code == 201:
        print("✅ Comment posted & review saved")
    else:
        print("❌ Failed to post comment:", response.text)
