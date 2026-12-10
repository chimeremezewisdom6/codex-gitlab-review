## Summary

The change adds a retry around the GitLab note request and keeps the existing timeout behavior.

## Findings

- **Low:** The retry count is hard-coded. Consider exposing it as a CLI option if the default proves too aggressive.

## Tests

The new test covers a transient HTTP 502 followed by a successful note creation.
