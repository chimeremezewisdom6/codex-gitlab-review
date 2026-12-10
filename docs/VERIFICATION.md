# Verification record

Date: 2026-12-10

## Environment

```text
Python 3.13.15
Codex CLI 0.176.0
ruff (latest installed in the test venv)
pytest 8.x
```

## CI workflow

The workflow is in `ci/github-actions.yml`. It was not activated in the publishing repository because the available GitHub token lacks the `workflow` scope. Copy it to `.github/workflows/ci.yml` to activate it.

## Lint

```text
$ ruff check src tests
All checks passed!
```

## Tests

```text
$ python -m pytest
................                                                         [100%]
16 passed in 3.62s
```

Coverage by behavior:

| Behavior | Test |
|---|---|
| GitLab project path encoding, token header, note payload | `tests/test_gitlab.py::test_create_note_uses_project_path_and_token` |
| Marker lookup and note update | `tests/test_gitlab.py::test_find_and_update_existing_marker_note` |
| GitLab HTTP error reporting | `tests/test_gitlab.py::test_gitlab_http_error_is_reported` |
| Codex command construction | `tests/test_cli.py::test_build_command_contains_review_flags` |
| GitLab CI environment resolution | `tests/test_cli.py::test_resolve_config_from_gitlab_environment` |
| Dry-run note rendering | `tests/test_cli.py::test_dry_run_with_review_file` |
| Real subprocess call to Codex-compatible executable | `tests/test_cli.py::test_dry_run_with_fake_codex` |
| New note creation through the CLI | `tests/test_cli.py::test_posts_new_note` |
| Existing note update through the CLI | `tests/test_cli.py::test_updates_existing_note` |
| Missing-token error | `tests/test_cli.py::test_missing_token_is_a_clear_error` |
| Codex failure propagation | `tests/test_cli.py::test_codex_failure_is_reported` |
| Bounded retry for a transient GitLab GET | `tests/test_gitlab.py::test_retries_transient_get` |
| No automatic retry for note creation | `tests/test_gitlab.py::test_does_not_retry_note_creation` |
| GitLab CI template structure | `tests/test_templates.py::test_gitlab_template_is_a_merge_request_job` |
| Codex skill frontmatter | `tests/test_templates.py::test_skill_frontmatter_is_valid` |

## Build

```text
$ python -m build
Successfully built codex_gitlab_review-0.1.3.tar.gz and codex_gitlab_review-0.1.3-py3-none-any.whl
```

## Clean installation

```text
$ python3 -m venv /tmp/cgr-clean
$ /tmp/cgr-clean/bin/python -m pip install dist/codex_gitlab_review-0.1.3-py3-none-any.whl
$ /tmp/cgr-clean/bin/codex-gitlab-review --version
0.1.3
```

## Dry-run

```text
$ codex-gitlab-review --review-file examples/review.md --dry-run
<!-- codex-gitlab-review:v1 -->
## Codex review

## Summary

The change adds a retry around the GitLab note request and keeps the existing timeout behavior.
```

## What was not run

- A real OpenAI review: no `OPENAI_API_KEY` was available in this environment.
- A real GitLab note: no GitLab token was available in this environment.
- A real GitLab CI pipeline: requires a GitLab project and token.

Those paths are covered by the local HTTP server and subprocess tests, but they are not the same as a production run. The application materials say so explicitly.
