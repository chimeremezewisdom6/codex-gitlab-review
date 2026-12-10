# OpenAI Codex for Open Source application notes

> Prepared with assistance from an AI agent (OpenHands) on behalf of the applicant.

## Official links

- Program page: https://developers.openai.com/codex/codex-for-oss
- Application form: https://openai.com/form/codex-for-oss

## Eligibility position

- The applicant owns this repository and is its primary maintainer.
- The repository is public, MIT-licensed, has a release, tests, CI, and documentation.
- The project is new and has **no independent adoption yet**. No stars, downloads, forks, users, or project age are claimed.
- The application therefore rests on the ecosystem-importance provision: GitLab is a major Git host, Codex has no native GitLab merge-request review job, and the gap is documented in OpenAI's issue tracker.
- This is a weaker adoption case than an established project. Acceptance is not guaranteed.

## Form values

| Field | Value |
|---|---|
| GitHub username | `chimeremezewisdom6` |
| Repository URL | `https://github.com/chimeremezewisdom6/codex-gitlab-review` |
| Role | `Primary maintainer` |
| Email | The email on the applicant's ChatGPT account |
| First / last name | The applicant's legal name |

## "Why does this repository qualify?" — 444 characters

> codex-gitlab-review is an independent MIT-licensed adapter that lets GitLab CI run OpenAI Codex CLI reviews and post one updateable merge-request note. Codex ships GitHub workflows but no native GitLab review job; open requests #63437, #10665, and #15618 document the integration gap. The project reuses Codex CLI and the GitLab API, is tested on Python 3.10-3.13, and I am its primary maintainer. It is new and has no independent adoption yet.

## Supporting evidence

- Repository: https://github.com/chimeremezewisdom6/codex-gitlab-review
- Release: https://github.com/chimeremezewisdom6/codex-gitlab-review/releases/tag/v0.1.0
- Ecosystem need: https://github.com/chimeremezewisdom6/codex-gitlab-review/blob/main/docs/ECOSYSTEM_NEED.md
- GitLab gap: https://github.com/openai/codex/issues/63437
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
- GitLab only in v0.1.0.
- No inline discussions yet.
- Requires a paid OpenAI API key or Codex login for the review step.
- The application's ecosystem argument depends on OpenAI accepting a new integration project, not an established library.

## Minimum actions

1. Confirm the public repository and release are visible.
2. Fill the form with the values above.
3. Use the 444-character answer unchanged.
4. Accept the program terms yourself.
5. Do not claim adoption, stars, users, or downloads that do not exist.
