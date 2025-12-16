import os
import requests

def post_pr_comment(message):
    token = os.getenv("GITHUB_TOKEN")
    repo = os.getenv("GITHUB_REPOSITORY")
    event_path = os.getenv("GITHUB_EVENT_PATH")

    if not token or not event_path:
        print("Not running inside GitHub Actions")
        return

    with open(event_path, "r") as file:
        event = file.read()

    import json
    event_data = json.loads(event)

    pr_number = event_data["pull_request"]["number"]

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
        print("✅ Comment posted successfully")
    else:
        print("❌ Failed to post comment:", response.text)
