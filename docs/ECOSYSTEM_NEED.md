# Ecosystem need

## The gap

Codex CLI can review a repository locally, but it does not ship a GitLab merge-request review job. GitHub users get a native workflow; GitLab users must assemble the CI plumbing themselves.

The need is documented in OpenAI's own issue tracker:

| Request | State | Why it matters |
|---|---|---|
| [openai/codex#63437](https://github.com/openai/codex/issues/63437) — Codex does not create GitLab webhook | Open | GitLab is a first-class Git host, but Codex's webhook path is GitHub-centric. |
| [openai/codex#10665](https://github.com/openai/codex/issues/10665) — Native Azure DevOps integration | Open | Large enterprises use Azure Repos; they are asking for the same integration class. |
| [openai/codex#15618](https://github.com/openai/codex/issues/15618) — Native Bitbucket integration | Open | Bitbucket users are asking for the same integration class. |

These issues are evidence of demand for non-GitHub integrations. They are not evidence that OpenAI endorses this project, and they are not this project's users.

## What this project changes

A GitLab team can add one CI job and get:

- a Codex review on every merge-request pipeline;
- one note per MR, updated on later pushes, instead of duplicate comments;
- no server, database, or queue to operate;
- a small MIT-licensed adapter that can be audited in one sitting.

The difficult work is already done by mature projects:

- **Codex CLI** performs the review and handles model authentication.
- **GitLab** provides the checkout, CI variables, and merge-request API.
- **Python's standard library** handles HTTP and subprocesses.

This project only supplies the missing glue.

## Compatibility

| Component | Tested / supported |
|---|---|
| Python | 3.10, 3.11, 3.12, 3.13 (CI matrix) |
| Codex CLI | 0.176.0 interface; `codex exec review --base` |
| GitLab API | v4 merge-request notes |
| GitLab editions | GitLab.com and self-managed GitLab with API v4 |
| OS | Linux CI containers; local Linux/macOS with Python 3.10+ |

## What is not claimed

- No independent users or adoption yet.
- No stars, downloads, or forks are claimed for this repository.
- The upstream issue links describe the missing integration, not this project's popularity.
- This project is not affiliated with OpenAI or GitLab.
- It does not replace human review, approve merge requests, or merge code.

## How to validate the need yourself

1. Open the three upstream issues and read the requests.
2. Compare the GitHub Codex workflow with the absence of a GitLab equivalent.
3. Run this project's tests and dry-run demo.
4. Try the CI job in a throwaway GitLab project with a project access token.
