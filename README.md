# 🤖 Intelligent CI Code Review & Quality Assistant

An automated CI-based code review assistant that analyzes pull requests for **OOP and SOLID principle violations**, generates **AI-style explanations**, stores review history using **SQL**, and posts structured feedback directly on **GitHub Pull Requests**.

---

## 🚀 Key Features

* 🔍 Automated code quality analysis on every Pull Request
* 🧱 Detection of OOP design issues and SOLID principle violations
* 🤖 AI-style, human-readable explanations for detected issues
* 💬 Automated review comments posted directly on GitHub PRs
* 💾 Persistent storage of review history using SQL (SQLite)
* 🔁 Seamless CI/CD integration using GitHub Actions

---

## 🛠️ Tech Stack

* **Language:** Python
* **CI/CD:** GitHub Actions
* **APIs:** GitHub REST API
* **Database:** SQLite (SQL)
* **Core Libraries:** FastAPI, Requests
* **Tools:** Git, Linux

---

## 🧠 How It Works

1. A Pull Request is created in the repository
2. GitHub Actions triggers the CI workflow
3. Python-based analyzers parse source code using AST
4. OOP and SOLID rules are evaluated
5. AI-style explanations are generated for violations
6. Review feedback is posted automatically as a PR comment
7. Review data is stored in a SQL database for future reference

---

## 📂 Project Structure

```text
intelligent-ci-code-review/
│
├── analyzer/
│   ├── oop_checker.py
│   ├── solid_checker.py
│   ├── ai_explainer.py
│   ├── report_generator.py
│   └── __init__.py
│
├── database/
│   ├── db.py
│   └── __init__.py
│
├── sample_code/
│   └── bad_code.py
│
├── .github/
│   └── workflows/
│       └── code_review.yml
│
├── github_commenter.py
├── main.py
├── requirements.txt
└── README.md
```

---

## ▶️ Run Locally

```bash
pip install -r requirements.txt
python main.py
```

> Note: When run locally, the tool stores review data in SQLite but skips posting PR comments.

---

## 🔁 CI Workflow

The project includes a GitHub Actions workflow that automatically runs on every pull request.
It installs dependencies, executes the code review engine, and posts structured feedback using GitHub’s secure CI token.

---

## 🧪 Sample Output

```
🤖 Intelligent CI Code Review

🔹 SOLID Issues:
Class 'UserManager' may violate SRP (too many responsibilities).

🤖 AI-Powered Explanations:
This class handles multiple responsibilities. Consider splitting it into smaller,
single-purpose classes to improve maintainability and testability.
```

---

## 📈 Learning Outcomes

* Hands-on experience with CI/CD automation
* GitHub Actions and GitHub REST API integration
* Python AST-based static code analysis
* SQL-based persistence and schema initialization
* Designing AI-style explanation layers for developer tooling
* Debugging real-world CI dependency and environment issues

---

## 🏆 Resume Summary

**Intelligent CI Code Review & Quality Assistant**

* Built an automated CI assistant that analyzes pull requests for OOP and SOLID violations.
* Integrated GitHub Actions with Python-based static analysis.
* Implemented AI-style explanations for actionable code quality feedback.
* Stored review history using SQL for traceability and analysis.

---

## 🔮 Future Enhancements (Planned)

* Centralized SaaS deployment using GitHub webhooks
* Web dashboard for review analytics
* Authentication using GitHub OAuth
* Support for multiple repositories and organizations

---

## 📌 Disclaimer

This project is a **production-ready MVP** focused on CI automation and code quality analysis.
Advanced SaaS features are intentionally scoped as future enhancements.

---
Author
Ritik Kumar
