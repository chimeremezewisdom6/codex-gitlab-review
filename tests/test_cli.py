from __future__ import annotations

import stat

from codex_gitlab_review import cli
from codex_gitlab_review.codex import build_command

from .test_gitlab import gitlab_server


def write_fake_codex(path, body: str):
    path.write_text("#!/bin/sh\n" + body, encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IXUSR)


def test_build_command_contains_review_flags(tmp_path):
    command = build_command(
        "codex", str(tmp_path / "out.md"), base="origin/main", model="gpt-test"
    )
    assert command[:3] == ["codex", "exec", "review"]
    assert command[command.index("--base") + 1] == "origin/main"
    assert command[command.index("--model") + 1] == "gpt-test"
    assert command[command.index("--output-last-message") + 1].endswith("out.md")


def test_resolve_config_from_gitlab_environment(monkeypatch):
    monkeypatch.setenv("CI_PROJECT_ID", "123")
    monkeypatch.setenv("CI_MERGE_REQUEST_IID", "9")
    monkeypatch.setenv("CI_API_V4_URL", "https://gitlab.example/api/v4")
    monkeypatch.setenv("CI_MERGE_REQUEST_TARGET_BRANCH_NAME", "main")
    monkeypatch.setenv("GITLAB_TOKEN", "token")
    args = cli.build_parser().parse_args([])
    config = cli.resolve_config(args)
    assert config.project_id == "123"
    assert config.mr_iid == "9"
    assert config.api_url == "https://gitlab.example/api/v4"
    assert config.base == "origin/main"
    assert config.token == "token"


def test_dry_run_with_review_file(tmp_path, capsys):
    review = tmp_path / "review.md"
    review.write_text("Looks good.\n", encoding="utf-8")
    code = cli.main(["--review-file", str(review), "--dry-run"])
    output = capsys.readouterr().out
    assert code == 0
    assert cli.MARKER in output
    assert "Looks good." in output


def test_dry_run_with_fake_codex(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    fake = tmp_path / "codex"
    write_fake_codex(
        fake,
        'out=""\n'
        "while [ $# -gt 0 ]; do\n"
        '  if [ "$1" = "--output-last-message" ]; then out="$2"; shift 2; continue; fi\n'
        "  shift\n"
        "done\n"
        'printf "## Review\\n\\nNo blocking issues.\\n" > "$out"\n',
    )
    code = cli.main(
        [
            "--codex-bin",
            str(fake),
            "--base",
            "main",
            "--no-login",
            "--dry-run",
        ]
    )
    output = capsys.readouterr().out
    assert code == 0
    assert "No blocking issues." in output


def test_posts_new_note(tmp_path, capsys):
    review = tmp_path / "review.md"
    review.write_text("Please add a test.\n", encoding="utf-8")
    with gitlab_server() as (url, server):
        code = cli.main(
            [
                "--review-file",
                str(review),
                "--api-url",
                url,
                "--project-id",
                "group/project",
                "--mr-iid",
                "7",
                "--token",
                "secret",
            ]
        )
    assert code == 0
    assert "Created GitLab note 101." in capsys.readouterr().out
    assert server.calls[-1][0] == "POST"
    assert server.calls[-1][2]["body"].startswith(cli.MARKER)


def test_updates_existing_note(tmp_path, capsys):
    review = tmp_path / "review.md"
    review.write_text("Updated review.\n", encoding="utf-8")
    existing = {"id": 42, "body": f"{cli.MARKER}\nold"}
    with gitlab_server(notes=[existing]) as (url, server):
        code = cli.main(
            [
                "--review-file",
                str(review),
                "--api-url",
                url,
                "--project-id",
                "group/project",
                "--mr-iid",
                "7",
                "--token",
                "secret",
            ]
        )
    assert code == 0
    assert "Updated GitLab note 101." in capsys.readouterr().out
    assert server.calls[-1][0] == "PUT"


def test_missing_token_is_a_clear_error(tmp_path, capsys):
    review = tmp_path / "review.md"
    review.write_text("Review.\n", encoding="utf-8")
    code = cli.main(
        [
            "--review-file",
            str(review),
            "--project-id",
            "1",
            "--mr-iid",
            "2",
        ]
    )
    assert code == 1
    assert "GitLab token" in capsys.readouterr().err


def test_codex_failure_is_reported(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    fake = tmp_path / "codex"
    write_fake_codex(fake, "echo boom >&2\nexit 7\n")
    code = cli.main(
        ["--codex-bin", str(fake), "--base", "main", "--no-login", "--dry-run"]
    )
    assert code == 1
    assert "exit code 7" in capsys.readouterr().err
