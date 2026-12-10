"""Minimal GitLab REST client for merge-request notes."""

from __future__ import annotations

import json
import time
from typing import Any, ClassVar
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode, urlparse
from urllib.request import Request, urlopen


class GitLabError(RuntimeError):
    """Raised when GitLab rejects or cannot serve a request."""


class GitLabClient:
    def __init__(self, api_url: str, token: str, timeout: int = 30) -> None:
        if not token:
            raise GitLabError("A GitLab token is required to post or update a note.")
        parsed = urlparse(api_url)
        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise GitLabError("GitLab API URL must be an http(s) URL with a host.")
        self.api_url = api_url.rstrip("/")
        self.token = token
        self.timeout = timeout

    _RETRYABLE_STATUS: ClassVar[set[int]] = {429, 500, 502, 503, 504}

    @staticmethod
    def _retry_delay(retry_after: str | None, attempt: int) -> float:
        if retry_after:
            try:
                return max(0.0, min(float(retry_after), 30.0))
            except ValueError:
                pass
        return 0.5 * (2**attempt)

    def _request(
        self, method: str, path: str, payload: dict[str, Any] | None = None
    ) -> Any:
        url = f"{self.api_url}{path}"
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        # POST can create a note; retrying it after an ambiguous failure could duplicate.
        attempts = 3 if method in {"GET", "PUT"} else 1
        for attempt in range(attempts):
            request = Request(
                url,
                data=data,
                method=method,
                headers={
                    "PRIVATE-TOKEN": self.token,
                    "Accept": "application/json",
                    "Content-Type": "application/json",
                    "User-Agent": "codex-gitlab-review/0.1",
                },
            )
            try:
                with urlopen(request, timeout=self.timeout) as response:  # nosec B310
                    raw = response.read()
                    return json.loads(raw.decode("utf-8")) if raw else {}
            except HTTPError as exc:
                detail = exc.read().decode("utf-8", "replace")[:2000]
                if exc.code in self._RETRYABLE_STATUS and attempt + 1 < attempts:
                    time.sleep(
                        self._retry_delay(exc.headers.get("Retry-After"), attempt)
                    )
                    continue
                raise GitLabError(
                    f"GitLab API {method} {path} failed with HTTP {exc.code}: {detail}"
                ) from exc
            except URLError as exc:
                raise GitLabError(
                    f"Could not reach GitLab at {self.api_url}: {exc.reason}"
                ) from exc
        raise GitLabError(f"GitLab API {method} {path} failed after retries.")

    def find_note(
        self, project: str, mr_iid: str, marker: str
    ) -> dict[str, Any] | None:
        query = urlencode({"per_page": 100, "sort": "desc", "order_by": "updated_at"})
        path = f"/projects/{quote(str(project), safe='')}/merge_requests/{mr_iid}/notes?{query}"
        notes = self._request("GET", path)
        if not isinstance(notes, list):
            raise GitLabError("GitLab returned an unexpected notes response.")
        for note in notes:
            if marker in str(note.get("body", "")):
                return note
        return None

    def create_note(self, project: str, mr_iid: str, body: str) -> dict[str, Any]:
        path = f"/projects/{quote(str(project), safe='')}/merge_requests/{mr_iid}/notes"
        return self._request("POST", path, {"body": body})

    def update_note(
        self, project: str, mr_iid: str, note_id: int, body: str
    ) -> dict[str, Any]:
        path = (
            f"/projects/{quote(str(project), safe='')}/merge_requests/{mr_iid}"
            f"/notes/{note_id}"
        )
        return self._request("PUT", path, {"body": body})
