# Ecosystem need

## The gap

Codex now has an official **GitLab code review beta**. The beta runs in Codex cloud and requires a connected GitLab account, a project environment, and, for signed webhooks, GitLab 19.0 or newer. It is the right choice for teams already using Codex Cloud.

The remaining gap is the **CI-local path**:

- self-managed GitLab older than 19.0, or instances that cannot receive cloud webhooks;
- air-gapped or restricted networks where Codex Cloud cannot reach the repository;
- teams that authenticate Codex CLI with an API key and do not use Codex Cloud;
- pipelines that need a review artifact without connecting a ChatGPT workspace.

The official beta is documented here:
https://developers.openai.com/codex/third-party/gitlab

The non-GitHub integration requests remain open:

| Request | State | Why it matters |
|---|---|---|
| [openai/codex#10665](https://github.com/openai/codex/issues/10665) — Native Azure DevOps integration | Open | Large enterprises use Azure Repos; they are asking for the same integration class. |
| [openai/codex#15618](https://github.com/openai/codex/issues/15618) — Native Bitbucket integration | Open | Bitbucket users are asking for the same integration class. |

These issues are evidence of demand for non-GitHub integrations. They are not evidence that OpenAI endorses this project, and they are not this project's users. The GitLab beta is official; this project is not.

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


## Existing alternatives

The AI-review space is crowded. A GitHub search on 2026-12-10 found, among others:

| Project | Stars at scan | Coverage |
|---|---:|---|
| [Nikita-Filonov/ai-review](https://github.com/Nikita-Filonov/ai-review) | 624 | GitHub, GitLab, Bitbucket Cloud/Server, Azure DevOps, Gitea; multiple LLMs |
| [TOMOSIA-VIETNAM/open-pr](https://github.com/TOMOSIA-VIETNAM/open-pr) | 46 | GitHub, GitLab, Bitbucket; Codex and other agents |
| [mountainowl/bubo](https://github.com/mountainowl/bubo) | 8 | GitLab MRs, GitHub PRs; inline threads |
| [openqodex/openqodex](https://github.com/openqodex/openqodex) | 1,615 | GitHub PRs and GitHub Action |
| [BridgLabs/opencodereview](https://github.com/BridgLabs/opencodereview) | 138 | GitHub PRs |

This project does **not** claim a unique gap. It is a narrow, auditable, Codex-specific CI-local adapter. A team should prefer an established multi-provider tool unless it specifically wants this small standard-library implementation.
