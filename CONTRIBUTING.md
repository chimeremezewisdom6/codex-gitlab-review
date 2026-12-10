# Contributing

## Development setup

```bash
git clone https://github.com/chimeremezewisdom6/codex-gitlab-review.git
cd codex-gitlab-review
python -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[test]'
python -m pytest -q
```

## What makes a good change

- Keep the adapter small. Prefer reusing Codex CLI and the GitLab API over adding new services.
- Add a test for every behavior change. Tests must exercise real code paths, not only mocks.
- Do not add a dependency unless it removes more code than it adds.
- Keep secrets out of logs, command lines, tests, and fixtures.
- Update `README.md`, `CHANGELOG.md`, and `ROADMAP.md` when behavior changes.

## Pull requests

1. Open an issue for anything larger than a bug fix.
2. Use a focused branch and a clear title.
3. Run `python -m pytest -q`.
4. Describe the user-visible change and the test evidence.
5. Disclose AI assistance in the PR description if an AI agent helped produce the change.

## Code style

- Python 3.10+.
- Standard library first.
- Type hints on public functions.
- No network calls in unit tests; use a local HTTP server for API tests.
- Keep line lengths reasonable; the project does not enforce a formatter.

## Security

Do not report vulnerabilities in a public issue. See [`SECURITY.md`](SECURITY.md).
