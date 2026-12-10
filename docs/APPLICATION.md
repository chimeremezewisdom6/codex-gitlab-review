# OpenAI Codex for Open Source application

Prepared with assistance from an AI agent (OpenHands) on behalf of the applicant.

## Status

**Submission-ready, not submitted.** Acceptance is not guaranteed. The project is new and has zero independent adoption, so the application relies on the program's ecosystem-importance provision. Public acceptance signals include small projects with 3–4 stars, but also large projects with tens of thousands of stars.

## Official links

- Program page: https://developers.openai.com/community/codex-for-oss
- Application form: https://openai.com/form/codex-for-oss
- Program terms: linked from the form. The applicant must read and accept them personally.

## Form values

| Field | Value |
|---|---|
| First name | Applicant's legal first name |
| Last name | Applicant's legal last name |
| Email | The email associated with the applicant's ChatGPT account |
| GitHub username | `chimeremezewisdom6` |
| GitHub repository URL | `https://github.com/chimeremezewisdom6/codex-gitlab-review` |
| Role | `Primary maintainer` |
| I'm interested in | `API credits for my project`; select `Codex Security` only if desired |
| OpenAI Organization ID | The applicant must copy this from https://platform.openai.com/settings/organization |
| Anything else | Use the text below |

## "Why does this repository qualify?" — 437 characters

> codex-gitlab-review is an MIT adapter that runs Codex CLI in GitLab CI and posts one updateable MR note. It targets self-managed or older GitLab and API-key-only pipelines that the cloud beta does not. I own it and maintain its releases, docs, and 16 tests. I also have four open upstream Python PRs (django-dynamic-preferences, urlobject, ParallelSSH) and one closed mongomock duplicate. New project: 0 stars/users; no adoption claimed.

## "How will you use API credits?" — 283 characters

> Credits would fund Codex review runs in GitLab CI, regression tests against new Codex CLI releases, and a public demo that posts an idempotent MR note. The project is MIT-licensed; I would document usage and test results in the repository. I would not use credits for unrelated work.

## "Anything else we should know?"

> I am applying for my own project. I have no adoption claims: 0 stars and no external users. The application rests on a documented CI-local gap and active maintenance. Evidence: release v0.1.3, 16 passing tests, MIT license, and the portfolio in docs/PORTFOLIO.md.

## Evidence links

- Repository: https://github.com/chimeremezewisdom6/codex-gitlab-review
- Release: https://github.com/chimeremezewisdom6/codex-gitlab-review/releases/tag/v0.1.3
- Tests and verification: https://github.com/chimeremezewisdom6/codex-gitlab-review/blob/main/docs/VERIFICATION.md
- Portfolio: https://github.com/chimeremezewisdom6/codex-gitlab-review/blob/main/docs/PORTFOLIO.md
- Acceptance research: https://github.com/chimeremezewisdom6/codex-gitlab-review/blob/main/docs/SUCCESSFUL_APPLICANTS.md
- Ecosystem need: https://github.com/chimeremezewisdom6/codex-gitlab-review/blob/main/docs/ECOSYSTEM_NEED.md
- Official GitLab beta: https://developers.openai.com/codex/third-party/gitlab
- Upstream Codex CLI: https://github.com/openai/codex

## What the project actually does

1. Reads GitLab merge-request CI variables.
2. Runs `codex exec review --base origin/<target>`.
3. Posts the review as a GitLab MR note.
4. Updates the same note on later runs using a hidden marker.
5. Retries transient GitLab GET/PUT failures without retrying note creation.

It does not merge, approve, push code, or store source code.

## Honest weaknesses

- New project with **0 stars, 0 forks, and no external users**.
- GitLab only.
- Official Codex cloud GitLab beta already covers the default cloud path.
- Established multi-provider reviewers already exist; this project is not unique.
- Four upstream PRs are open, not merged; one mongomock PR was closed as a duplicate.
- Requires an OpenAI API key or Codex login for the review step.
- Acceptance is at OpenAI's discretion.

## Minimum actions

1. Confirm the repository and release are public.
2. Fill the form with the values above.
3. Use the 437-character and 283-character answers unchanged unless the form limits differ.
4. Add the OpenAI Organization ID and your legal identity.
5. Read and accept the program terms yourself.
6. Do not claim stars, users, downloads, or maintainer status that do not exist.
