# Lesson 59 — Publish Copy

## YouTube Long-Form Title
Code Scanning, Copilot Autofix and Agentic Autofix | Python Course #59

## YouTube Long-Form Description (NO GitHub URLs, NO angle brackets)
Ready to triage a code scanning finding and review the fix Copilot Autofix suggests? In Lesson 59 of our 2027 GitHub Copilot and AI-Assisted Python Development course (Stage 12, Lesson 4), we scan a fresh local TeamLunch copy with the CodeQL command line tool, read the SQL finding line by line in signed-in VS Code, and review the bound-parameter fix Copilot Chat proposes. Then we open the real GitHub alert, recorded live on a separate public practice repository, follow the alert path, review the Copilot Autofix diff, and see the draft pull request it opens. Agentic autofix was Off on that repository, so it is explained as what it looks like where it is available. Every example stays defensive:

- What code scanning does, and how CodeQL builds a database and runs queries
- The difference between Copilot Autofix and agentic autofix
- Why a separate public practice repository is used, and the CodeQL default setup
- Reading the vulnerable order filter line by line
- Running CodeQL locally and reading the SQL finding
- Asking Copilot Chat for a proposal, applying the bound parameter, and running the tests
- Rescanning and confirming the finding is gone
- The live GitHub alert, its path, the Copilot Autofix suggestion, and draft pull request number 1
- What agentic autofix looks like where it is available
- Closing checklist and a preview of the stage finale

Chapters:
0:00 Welcome: Code Scanning, Copilot Autofix and Agentic Autofix
0:32 What Code Scanning Does
1:07 CodeQL and the Local CLI
1:44 Two Autofix Experiences
2:23 Live on GitHub: The Public Practice Repo and Code Scanning Setup
3:26 Live Demo: Read the Vulnerable Filter Line by Line
4:23 Live Demo: Run CodeQL Locally and Read the Finding
5:05 Live Demo: Ask Copilot to Propose a Fix
5:43 Live Demo: Apply the Fix and Run the Tests
6:25 Live Demo: Rescan the Fixed File with CodeQL
6:59 Live on GitHub: The Alert, Copilot Autofix and the Draft Pull Request
9:28 Agentic Autofix: What It Looks Like Where It Is Available
10:39 Closing Checklist and Preview of the Stage Finale

Take the full hands-on 2027 course on Udemy (65 lessons, real Python projects, downloadable cheat sheets):
https://www.udemy.com/course/ai-assisted-python-build-and-test-apps-with-github-copilot/?referralCode=FA1763C46F77A329120B

## YouTube Shorts Title
Review the Live GitHub Alert and Copilot Autofix Pull Request #Shorts

## YouTube Shorts Description (NO GitHub URLs, NO angle brackets)
On the public practice repository, code scanning opens alert number 1, SQL query built from user-controlled sources, rated High.

In this short walkthrough from Lesson 59 at Emmanuel Corels Academy, follow the path from the request to the execute call, review the Copilot Autofix diff that uses a question-mark placeholder, and see draft pull request number 1, which is not merged. Review every suggestion before you merge.

Take the full 2027 GitHub Copilot and AI-Assisted Python Development course on Udemy:
https://www.udemy.com/course/ai-assisted-python-build-and-test-apps-with-github-copilot/?referralCode=FA1763C46F77A329120B

#GitHubCopilot #Python #CodeScanning #CodeQL #Shorts

## Udemy Lecture Title
Code Scanning, Copilot Autofix and Agentic Autofix

## Udemy Lecture Description (Plain Text)
In this lesson, you triage a code scanning finding and review the fix Copilot Autofix suggests. The local work is in signed-in VS Code on a fresh TeamLunch copy. The GitHub.com alert, the Autofix suggestion, and the draft pull request are recorded live on a separate public practice repository, because code scanning is free on public repositories. Agentic autofix was Off on that repository, so it is explained as what it looks like where it is available.

What you will learn and practice:
1. Explaining what code scanning does and how CodeQL analyzes a local database.
2. Distinguishing Copilot Autofix, one suggested change for one alert, from agentic autofix, which opens a pull request after validation.
3. Opening the public practice repository and reading CodeQL default setup, Copilot Autofix On, and Agentic autofix Off.
4. Reading the vulnerable order filter line by line, including the request value that CodeQL can follow.
5. Running CodeQL locally and matching the SQL finding to the concatenation.
6. Asking Copilot Chat for a bound-parameter proposal, reviewing it, applying it, and running the focused tests and the full suite.
7. Rescanning and confirming the finding is gone.
8. Opening the live GitHub alert, following its path, reviewing the Copilot Autofix diff, and seeing draft pull request number 1, which is not merged.
9. Learning what agentic autofix looks like where it is available, then using the closing checklist.

Practice continues in the stage finale: public code matches, content exclusion, and a security audit of TeamLunch.
