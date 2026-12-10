# Architecture

`codex-gitlab-review` is a thin adapter. It intentionally does not reimplement code review, Git hosting, or CI.

## Flow

```text
GitLab CI job
  |
  |  env: CI_PROJECT_ID, CI_MERGE_REQUEST_IID,
  |       CI_MERGE_REQUEST_TARGET_BRANCH_NAME, CI_API_V4_URL
  v
codex-gitlab-review
  |
  |-- Codex CLI: codex exec review --base origin/<target>
  |     (review is produced by Codex; this project only invokes it)
  |
  |-- GitLab API:
        GET  /projects/:id/merge_requests/:iid/notes
        POST /projects/:id/merge_requests/:iid/notes
        PUT  /projects/:id/merge_requests/:iid/notes/:note_id
```

## Modules

| Module | Responsibility |
|---|---|
| `cli.py` | Argument parsing, GitLab CI environment resolution, orchestration, note rendering. |
| `codex.py` | Builds and runs the Codex command, handles optional API-key login, validates output. |
| `gitlab.py` | Minimal GitLab REST client for finding, creating, and updating MR notes. |

## Idempotency

Every note begins with:

```html
<!-- codex-gitlab-review:v1 -->
```

On each run the client fetches up to 100 recent notes. If one contains the marker, it updates that note. Otherwise it creates a new note. This prevents a pipeline that runs on every push from filling the MR with duplicate reviews.

## Trust boundaries

- The repository content is untrusted input to Codex.
- The review text is untrusted output. It is posted as text, not executed.
- The GitLab token is a secret and is only sent to the configured GitLab API host.
- The OpenAI API key is passed to `codex login --with-api-key` over stdin, not as a command-line argument.

## Why not a service?

A service would add hosting cost, a database, authentication, and an availability target. The adapter runs inside the CI job that already has the repository, the token, and the Codex CLI. That is the smallest useful integration.
