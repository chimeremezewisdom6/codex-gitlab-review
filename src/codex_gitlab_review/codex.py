"""Thin wrapper around the OpenAI Codex CLI review command."""

from __future__ import annotations

import os
import subprocess  # nosec B404
import tempfile
from pathlib import Path


class CodexError(RuntimeError):
    """Raised when Codex cannot authenticate, run, or produce a review."""


def build_command(
    codex_bin: str,
    output_path: str,
    base: str | None = None,
    model: str | None = None,
) -> list[str]:
    command = [codex_bin, "exec", "review"]
    if base:
        command += ["--base", base]
    if model:
        command += ["--model", model]
    command += ["--output-last-message", output_path]
    return command


def login_with_api_key(codex_bin: str, api_key: str, timeout: int = 60) -> None:
    result = subprocess.run(  # nosec B603
        [codex_bin, "login", "--with-api-key"],
        input=api_key + "\n",
        text=True,
        capture_output=True,
        timeout=timeout,
        check=False,
    )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()[:1000]
        raise CodexError(f"Codex login failed: {detail}")


def run_review(
    codex_bin: str,
    base: str | None,
    model: str | None = None,
    cwd: str = ".",
    timeout: int = 900,
) -> str:
    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".md", prefix="codex-review-", delete=False
    ) as output:
        output_path = output.name
    command = build_command(codex_bin, output_path, base=base, model=model)
    try:
        result = subprocess.run(  # nosec B603
            command,
            cwd=cwd,
            text=True,
            capture_output=True,
            timeout=timeout,
            check=False,
            env=os.environ.copy(),
        )
        if result.returncode != 0:
            detail = (result.stderr or result.stdout).strip()[:2000]
            raise CodexError(
                f"Codex review failed with exit code {result.returncode}: {detail}"
            )
        review = Path(output_path).read_text(encoding="utf-8").strip()
        if not review:
            review = result.stdout.strip()
        if not review:
            raise CodexError("Codex completed but produced no review text.")
        return review
    except subprocess.TimeoutExpired as exc:
        raise CodexError(f"Codex review timed out after {timeout} seconds.") from exc
    finally:
        Path(output_path).unlink(missing_ok=True)
