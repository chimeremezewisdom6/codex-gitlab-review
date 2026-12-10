# AGENTS.md

## Project

`codex-gitlab-review` runs OpenAI Codex CLI reviews inside GitLab CI and posts one updateable merge-request note. The runtime is Python 3.10+ standard library only. Codex CLI is an external executable.

## Commands

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[test]'
python -m pytest
ruff check src tests
bandit -q -r src
python -m build
```

## Layout

- `src/codex_gitlab_review/codex.py` — Codex command and subprocess boundary.
- `src/codex_gitlab_review/gitlab.py` — GitLab REST client, idempotent notes, bounded retries.
- `src/codex_gitlab_review/cli.py` — CI environment resolution and orchestration.
- `tests/` — local HTTP server and fake-Codex subprocess tests.
- `templates/gitlab-ci.yml` — remote-include GitLab CI job.
- `docs/` — evidence, application, verification, and ecosystem notes.

## Rules

- Never print or commit `OPENAI_API_KEY` or `GITLAB_TOKEN`.
- Do not add a runtime dependency unless it removes more code than it adds.
- Tests must exercise real code paths. Do not replace the local HTTP server with mocks.
- Do not retry `POST` note creation automatically; a retry can duplicate a note.
- Do not claim adoption, stars, downloads, or maintainer status that is not verified.
- Keep the project MIT-licensed and preserve the OpenAI/GitLab non-affiliation notice.

## Release

1. Update `pyproject.toml`, `src/codex_gitlab_review/__init__.py`, `CHANGELOG.md`, and versioned docs.
2. Run the full test, lint, Bandit, build, and clean-install checks.
3. Tag `vX.Y.Z`, push, create a GitHub release, and attach the wheel and sdist.
