# codex-gitlab-review

Run an [OpenAI Codex CLI](https://github.com/openai/codex) review on a GitLab merge request and post the result as a single, updateable MR note.

**Status:** `v0.1.3`, first release 2026-12-10. This is a new independent project. It has no independent adoption yet, and it is not affiliated with or endorsed by OpenAI or GitLab.

## The problem

Codex now ships a **GitLab code review beta**. That beta runs in Codex cloud and requires a connected GitLab account, a project environment, and, for signed webhooks, GitLab 19.0 or newer. It is the right default for teams already using Codex Cloud.

That still leaves a real CI-local gap:

- self-managed GitLab older than 19.0, or instances that cannot receive cloud webhooks;
- air-gapped or restricted networks where Codex Cloud cannot reach the repository;
- teams that authenticate Codex CLI with an API key and do not use Codex Cloud;
- pipelines that need a review artifact without connecting a ChatGPT workspace.

This project is the CI-local alternative. Codex CLI runs inside the GitLab job; the only external calls are the OpenAI API and the GitLab API. It is complementary to the official beta, not a replacement for it.

The official beta is documented at:
https://developers.openai.com/codex/third-party/gitlab

The remaining non-GitHub integration requests are also open:
- [openai/codex#10665 — Native Azure DevOps integration](https://github.com/openai/codex/issues/10665)
- [openai/codex#15618 — Native Bitbucket integration](https://github.com/openai/codex/issues/15618)

## What it adds

Codex CLI already performs the review. This project supplies the missing GitLab glue:

1. Reads the GitLab merge-request environment (`CI_PROJECT_ID`, `CI_MERGE_REQUEST_IID`, target branch).
2. Runs `codex exec review --base origin/<target>` in the checked-out repository.
3. Posts the review to the MR as a note.
4. Re-runs update the same note instead of creating duplicate comments.

The adapter is deliberately small: Python standard library only, no service to deploy, no database, no queue.

## Requirements

- Python 3.10 or newer.
- [OpenAI Codex CLI](https://github.com/openai/codex) on `PATH` (`codex --version`).
- An OpenAI API key, or an existing Codex login, for the review step.
- A GitLab token with `api` scope that can create MR notes. A project access token or personal access token works. `CI_JOB_TOKEN` is not sufficient on all GitLab versions.

## Quick start in GitLab CI

Add `OPENAI_API_KEY` and `GITLAB_TOKEN` as masked, protected CI/CD variables. Then include the pinned job:

```yaml
include:
  - remote: https://raw.githubusercontent.com/chimeremezewisdom6/codex-gitlab-review/v0.1.3/templates/gitlab-ci.yml
```

The remote template is also in [`templates/gitlab-ci.yml`](templates/gitlab-ci.yml). A fully expanded copy is in [`examples/gitlab-ci.yml`](examples/gitlab-ci.yml).

The job is intentionally limited to merge-request pipelines. Do not expose the API key or GitLab token to untrusted fork pipelines. GitLab protected variables are the right control for this.

If your GitLab instance blocks remote includes, copy the job YAML into `.gitlab-ci.yml` and change `CODEX_GITLAB_REVIEW_VERSION` if needed.

## Local usage

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[test]'

export OPENAI_API_KEY="..."
export GITLAB_TOKEN="..."

codex-gitlab-review \
  --project-id 123 \
  --mr-iid 45 \
  --base origin/main
```

Dry-run without calling GitLab:

```bash
codex-gitlab-review --review-file examples/review.md --dry-run
```

Use an existing review file instead of invoking Codex:

```bash
codex-gitlab-review \
  --review-file examples/review.md \
  --project-id 123 \
  --mr-iid 45
```

All options:

```text
--project-id     GitLab project ID or URL-encoded path (default: CI_PROJECT_ID)
--mr-iid         Merge request IID (default: CI_MERGE_REQUEST_IID)
--api-url        GitLab API base URL (default: CI_API_V4_URL or gitlab.com/api/v4)
--token          GitLab token (default: GITLAB_TOKEN)
--base           Git ref for Codex review (default: origin/<target branch>)
--codex-bin      Codex executable (default: codex)
--model          Optional Codex model override
--repo           Repository working tree (default: .)
--timeout        Codex timeout in seconds (default: 900)
--dry-run        Print the note body; do not call GitLab
--no-login       Do not run codex login even when OPENAI_API_KEY is set
--review-file    Use an existing review file; '-' reads stdin
--output         Write the final note body to a file
```

## How it works

```text
GitLab MR pipeline
  -> checkout + fetch target branch
  -> codex exec review --base origin/<target>
  -> review text
  -> find existing note containing the marker
       -> found: PUT /notes/:id
       -> absent: POST /notes
  -> one Codex review note on the MR
```

The note contains a hidden marker (`<!-- codex-gitlab-review:v1 -->`). That marker is what makes re-runs idempotent. A review is never posted twice by this tool unless the existing note was deleted.

## Codex skill

A repository-level Codex skill is in [`.agents/skills/codex-gitlab-review/SKILL.md`](.agents/skills/codex-gitlab-review/SKILL.md). It documents the safe dry-run, the required variables, and the idempotency check. Repository guidance for coding agents is in [`AGENTS.md`](AGENTS.md).

## Alternatives

This is not the only AI reviewer for GitLab. Established projects such as [Nikita-Filonov/ai-review](https://github.com/Nikita-Filonov/ai-review) cover more providers and models. This project is deliberately narrow: a small, auditable, Codex-specific CI-local adapter.

## Continuous integration

A GitHub Actions workflow is provided at [`ci/github-actions.yml`](ci/github-actions.yml). To activate it, copy it to `.github/workflows/ci.yml` and commit. This repository's publishing token did not have the GitHub `workflow` scope, so the workflow is shipped as a normal file rather than an active workflow. The test matrix is Python 3.10-3.13 with `ruff` and `pytest`. The suite has 16 tests.

## Tests

```bash
python -m pip install -e '.[test]'
python -m pytest -q
```

The suite covers:

- GitLab API request paths, auth header, JSON payloads, and error handling against a real local HTTP server.
- Idempotent create-versus-update behavior.
- Bounded retries for transient GET/PUT failures, and no automatic retry for note creation.
- The GitLab CI template and Codex skill metadata.
- CLI environment resolution.
- Codex command construction.
- A real subprocess call to a fake Codex executable, including failure handling.

The tests do not call OpenAI or GitLab. They do exercise the real HTTP and subprocess code paths.

## Security

- Keep `OPENAI_API_KEY` and `GITLAB_TOKEN` masked and protected.
- Use a dedicated GitLab token with the smallest scope that can create notes.
- Codex reviews untrusted repository content. Treat review output as advisory, not as a trusted instruction.
- This tool does not merge, approve, or push code.
- See [`SECURITY.md`](SECURITY.md) for the threat model and reporting process.

## Limitations

- GitLab only in `v0.1.3`; Azure DevOps and Bitbucket are on the roadmap.
- Posts one MR note, not inline discussions.
- Requires a Codex login or API key; review usage may consume OpenAI API credits.
- The GitLab token must be able to create notes; `CI_JOB_TOKEN` is not guaranteed to work.
- No independent adoption data yet. The upstream demand links above are about the missing integration, not about this project's usage.

## Attribution

- [OpenAI Codex CLI](https://github.com/openai/codex), Apache-2.0. Codex is installed as an external dependency; no Codex source is vendored.
- [GitLab REST API](https://docs.gitlab.com/ee/api/merge_requests.html#add-a-note-to-a-merge-request), used through its public HTTP API.

This project is MIT-licensed. See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).

## Project evidence

- [Application notes](docs/APPLICATION.md)
- [Maintainer portfolio](docs/PORTFOLIO.md)
- [Public acceptance research](docs/SUCCESSFUL_APPLICANTS.md)
- [Verification record](docs/VERIFICATION.md)
- [Ecosystem need](docs/ECOSYSTEM_NEED.md)

## Contributing and roadmap

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`ROADMAP.md`](ROADMAP.md). The next useful additions are Azure DevOps and Bitbucket adapters, inline discussions, and a prebuilt container image.
