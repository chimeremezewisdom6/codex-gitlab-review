# Roadmap

## v0.1.0 — GitLab MR note

- [x] Detect GitLab CI merge-request context.
- [x] Run `codex exec review` against the target branch.
- [x] Create or update one MR note using a hidden marker.
- [x] Dry-run and review-file modes.
- [x] Unit and local integration tests.
- [~] GitHub Actions workflow provided in `ci/github-actions.yml`; activation needs the `workflow` scope.

## v0.2.0 — more CI providers

- [ ] Azure DevOps adapter, using `SYSTEM_PULLREQUEST_PULLREQUESTID` and the PR comment API.
- [ ] Bitbucket Pipelines adapter, using `BITBUCKET_PR_ID` and the PR comments API.
- [ ] Shared review/note core with provider-specific clients.
- [ ] Provider contract tests against local fake servers.

These map to the open requests in `openai/codex` for Azure DevOps (#10665) and Bitbucket (#15618). They are not claims that OpenAI has committed to those integrations.

## v0.3.0 — better review UX

- [ ] Inline discussions on changed lines, where the provider supports it.
- [ ] Optional severity summary and changed-file table.
- [ ] `--fail-on` policy for CI gating.
- [ ] Note truncation for very large reviews.

## v1.0.0 — distribution

- [ ] Prebuilt container image with Codex CLI and this package.
- [ ] GitLab CI component in the GitLab CI/CD Catalog.
- [ ] PyPI release.
- [ ] Reproducible demo repository with a real merge request.

## Non-goals

- Auto-merge.
- Auto-approval.
- Replacing human review.
- Storing source code or review history outside GitLab.
