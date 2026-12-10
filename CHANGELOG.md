# Changelog

## 0.1.3 — 2026-12-10

- Retry transient GitLab GET/PUT failures with bounded backoff and `Retry-After` support.
- Do not retry note creation, which could duplicate a note.
- Add a remote-include GitLab CI template.
- Add a Codex skill and repository `AGENTS.md`.
- Add template and skill validation tests (16 tests total).

## 0.1.2 — 2026-12-10

- Correct the positioning: Codex now has an official cloud GitLab beta.
- Document the remaining CI-local gap: self-managed/older GitLab, air-gapped networks, API-key-only pipelines, and no Codex Cloud connection.
- Keep the implementation and tests unchanged.


## 0.1.1 — 2026-12-10

- Reject non-HTTP(S) GitLab API URLs.
- Document the fixed-argv subprocess boundary for Bandit.
- Add a URL-validation regression test (12 tests total).

## 0.1.0 — 2026-12-10

- Initial release.
- GitLab merge-request note creation and idempotent updates.
- Codex CLI review invocation with optional API-key login.
- Dry-run, review-file, and output-file modes.
- Tests for GitLab API behavior, CLI resolution, Codex command construction, subprocess success, and failure handling.
