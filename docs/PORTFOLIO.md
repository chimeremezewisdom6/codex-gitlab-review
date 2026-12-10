# Maintainer portfolio

Verified 2026-12-10 from the public GitHub API.

## Independently maintained project

### `codex-gitlab-review`

- Repository: https://github.com/chimeremezewisdom6/codex-gitlab-review
- License: MIT
- Release: https://github.com/chimeremezewisdom6/codex-gitlab-review/releases/tag/v0.1.3
- Role: owner and primary maintainer
- Adoption at verification: **0 stars, 0 forks, 0 open issues**
- Tests: 16 passing
- Runtime: Python standard library only
- What it does: runs Codex CLI review in GitLab CI and posts one idempotent MR note
- Maintenance evidence: releases `v0.1.0`–`v0.1.3`, changelog, security policy, architecture, CI template, Codex skill, tests, wheel and sdist

This is a new project. Ownership is real; adoption is not.

## Upstream contributions

| Repository | PR | Status at verification | What it changes |
|---|---|---|---|
| `agateblue/django-dynamic-preferences` | [#323](https://github.com/agateblue/django-dynamic-preferences/pull/323) | Open, mergeable, no maintainer review yet | Return `None` for a missing `ModelChoicePreference` object |
| `zacharyvoase/urlobject` | [#51](https://github.com/zacharyvoase/urlobject/pull/51) | Open, mergeable, no maintainer review yet | Fix IPv6 netloc rebuilds and IRI host encoding |
| `ParallelSSH/parallel-ssh` | [#440](https://github.com/ParallelSSH/parallel-ssh/pull/440) | Open; Codecov reports full coverage; no maintainer review yet | Opt-in `known_hosts` host-key verification |
| `ParallelSSH/parallel-ssh` | [#441](https://github.com/ParallelSSH/parallel-ssh/pull/441) | Open; Codecov reports full coverage; no maintainer review yet | Configurable SSH algorithm preferences |
| `mongomock/mongomock` | [#962](https://github.com/mongomock/mongomock/pull/962) | Closed as duplicate of #956; not merged | `$slice` / `$elemMatch` projection mutation fix |

## What is not claimed

- No merged upstream PR.
- No external users of `codex-gitlab-review`.
- No stars, downloads, or maintainer role granted by another project.
- `Bitget-bot` is excluded from this portfolio at the user's request.

## Honest application narrative

I maintain a small, released MIT adapter for Codex CLI on GitLab, and I have four open upstream Python PRs plus one closed duplicate. The adapter is new and has no independent adoption. Its value is a documented CI-local path for self-managed or older GitLab and API-key-only pipelines that the official cloud beta does not target. The application should be judged on that evidence, not on invented traction.
