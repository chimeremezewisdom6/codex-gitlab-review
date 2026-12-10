# Security policy

## Reporting a vulnerability

Do not open a public issue for a vulnerability that could expose tokens or allow code execution.

Use GitHub's private vulnerability reporting on this repository:

https://github.com/chimeremezewisdom6/codex-gitlab-review/security/advisories/new

Include the affected version, a minimal reproduction, and the impact. Do not include real API keys or GitLab tokens.

## Threat model

| Asset | Risk | Control |
|---|---|---|
| `OPENAI_API_KEY` | Leakage through logs or command lines | Passed to `codex login --with-api-key` over stdin; never printed by this tool. |
| `GITLAB_TOKEN` | Leakage or over-privileged access | Sent only to `CI_API_V4_URL`/`--api-url`; use a dedicated token with `api` scope. |
| Repository content | Prompt injection into the review | Codex output is treated as advisory text; this tool does not execute review output. |
| Merge request | Unwanted comments or spam | One marker-based note per MR; no merge, approve, or push operation. |
| Fork pipelines | Secrets exposed to untrusted code | Use GitLab protected/masked variables; do not expose secrets to fork MR pipelines. |

## Operational guidance

- Mark `OPENAI_API_KEY` and `GITLAB_TOKEN` as **masked** and **protected**.
- Use a project access token or a dedicated bot account, not a personal admin token.
- Restrict the job to `merge_request_event` pipelines.
- Review the GitLab token's expiry and rotate it.
- Pin the Codex CLI version and this package's version in CI.
- Treat Codex review output as a suggestion, not a security approval.

## Supported versions

Security fixes are applied to the latest release on the default branch.
