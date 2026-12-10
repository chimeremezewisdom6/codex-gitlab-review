from __future__ import annotations

from pathlib import Path

import yaml


def test_gitlab_template_is_a_merge_request_job():
    data = yaml.safe_load(Path("templates/gitlab-ci.yml").read_text(encoding="utf-8"))
    job = data["codex-review"]
    assert job["rules"][0]["if"] == '$CI_PIPELINE_SOURCE == "merge_request_event"'
    assert "codex-gitlab-review" in job["script"][0]
    assert "GITLAB_TOKEN" not in str(job)
    assert "OPENAI_API_KEY" not in str(job)


def test_skill_frontmatter_is_valid():
    text = Path(".agents/skills/codex-gitlab-review/SKILL.md").read_text(
        encoding="utf-8"
    )
    assert text.startswith("---\n")
    frontmatter = text.split("---", 2)[1]
    assert "name: codex-gitlab-review" in frontmatter
    assert "description:" in frontmatter
