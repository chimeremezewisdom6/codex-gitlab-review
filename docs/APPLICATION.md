# OpenAI Codex for Open Source application notes

> Prepared with assistance from an AI agent (OpenHands) on behalf of the applicant.

## Official links

- Program page: https://developers.openai.com/codex/codex-for-oss
- Application form: https://openai.com/form/codex-for-oss

## Eligibility position

- The applicant owns this repository and is its primary maintainer.
- The repository is public, MIT-licensed, has a release, 12 tests, documentation, and a CI workflow file (activation is pending a GitHub token with the `workflow` scope).
- The project is new and has **no independent adoption yet**. No stars, downloads, forks, users, or project age are claimed.
- The application therefore rests on the ecosystem-importance provision: Codex has an official cloud GitLab beta, but the CI-local/self-managed/air-gapped path is not the default. The project addresses that operational path.
- The competitive scan found established multi-provider reviewers with hundreds of stars. This project is not unique.
- **Assessment: not competitive today.** It has no adoption, no independent users, and no unique gap. Submitting now would be truthful but unlikely to succeed.
- The form answer below is kept accurate so it can be reused after real adoption, or replaced by a stronger project.

## Form values

| Field | Value |
|---|---|
| GitHub username | `chimeremezewisdom6` |
| Repository URL | `https://github.com/chimeremezewisdom6/codex-gitlab-review` |
| Role | `Primary maintainer` |
| Email | The email on the applicant's ChatGPT account |
| First / last name | The applicant's legal name |

## "Why does this repository qualify?" — 496 characters

> codex-gitlab-review is an independent MIT adapter that runs Codex CLI in GitLab CI and posts one updateable MR note, aimed at self-managed/older GitLab and API-key-only pipelines that cannot use the official cloud beta. It is not unique: Nikita-Filonov/ai-review and open-pr already cover multi-provider review. This is a small, auditable Codex-specific alternative. It reuses Codex CLI and GitLab API, is tested on Python 3.10-3.13, and I am its primary maintainer. New project, no adoption yet.

## Supporting evidence

- Repository: https://github.com/chimeremezewisdom6/codex-gitlab-review
- Release: https://github.com/chimeremezewisdom6/codex-gitlab-review/releases/tag/v0.1.2
- Ecosystem need: https://github.com/chimeremezewisdom6/codex-gitlab-review/blob/main/docs/ECOSYSTEM_NEED.md
- Official GitLab beta and its constraints: https://developers.openai.com/codex/third-party/gitlab
- Azure DevOps request: https://github.com/openai/codex/issues/10665
- Bitbucket request: https://github.com/openai/codex/issues/15618
- Upstream Codex CLI: https://github.com/openai/codex
- GitLab MR notes API: https://docs.gitlab.com/ee/api/merge_requests.html#add-a-note-to-a-merge-request

## What the project actually does

1. Reads GitLab merge-request CI variables.
2. Runs `codex exec review --base origin/<target>`.
3. Posts the review as a GitLab MR note.
4. Updates the same note on later runs using a hidden marker.

It does not reimplement code review, merge code, approve merge requests, or store source code.

## Honest weaknesses

- New project, zero independent adoption.
- GitLab only in v0.1.2.
- The official Codex cloud GitLab beta already covers the default cloud path; this project targets the CI-local path.
- No inline discussions yet.
- Requires a paid OpenAI API key or Codex login for the review step.
- The application's ecosystem argument depends on OpenAI accepting a new integration project, not an established library.

## Minimum actions

1. Confirm the public repository and release are visible.
2. Fill the form with the values above.
3. Do not submit until the project has real adoption or a maintainer role in an established project. If submitting anyway, use the 496-character answer unchanged.
4. Accept the program terms yourself.
5. Do not claim adoption, stars, users, or downloads that do not exist.
6. Prefer a project with demonstrated users; this one does not have them yet.
