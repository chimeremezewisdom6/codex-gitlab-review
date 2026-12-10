from __future__ import annotations

import contextlib
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from codex_gitlab_review.gitlab import GitLabClient, GitLabError


@contextlib.contextmanager
def gitlab_server(notes=None, fail_token=None, transient=None):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _body(self):
            length = int(self.headers.get("Content-Length", "0"))
            return json.loads(self.rfile.read(length) or b"{}")

        def _send(self, status, payload):
            raw = json.dumps(payload).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)

        def _transient(self, method):
            remaining = self.server.transient.get(method, 0)
            if remaining:
                self.server.transient[method] = remaining - 1
                self.server.calls.append((method, self.path, None))
                self._send(502, {"message": "temporary upstream failure"})
                return True
            return False

        def do_GET(self):
            if fail_token and self.headers.get("PRIVATE-TOKEN") == fail_token:
                self._send(403, {"message": "forbidden"})
                return
            if self._transient("GET"):
                return
            self.server.calls.append(("GET", self.path, None))
            self._send(200, self.server.notes)

        def do_POST(self):
            if self._transient("POST"):
                return
            payload = self._body()
            self.server.calls.append(("POST", self.path, payload))
            note = {"id": 101, **payload}
            self.server.notes.append(note)
            self._send(201, note)

        def do_PUT(self):
            if self._transient("PUT"):
                return
            payload = self._body()
            self.server.calls.append(("PUT", self.path, payload))
            note = {"id": 101, **payload}
            self.server.notes = [note]
            self._send(200, note)

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.calls = []
    server.notes = list(notes or [])
    server.transient = dict(transient or {})
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}/api/v4", server
    finally:
        server.shutdown()
        server.server_close()


def test_create_note_uses_project_path_and_token():
    with gitlab_server() as (url, server):
        client = GitLabClient(url, "secret")
        note = client.create_note("group/project", "7", "review body")

    assert note["id"] == 101
    method, path, payload = server.calls[0]
    assert method == "POST"
    assert path == "/api/v4/projects/group%2Fproject/merge_requests/7/notes"
    assert payload == {"body": "review body"}


def test_find_and_update_existing_marker_note():
    existing = {"id": 42, "body": "<!-- codex-gitlab-review:v1 -->\nold"}
    with gitlab_server(notes=[existing]) as (url, server):
        client = GitLabClient(url, "secret")
        found = client.find_note(
            "group/project", "7", "<!-- codex-gitlab-review:v1 -->"
        )
        assert found["id"] == 42
        client.update_note("group/project", "7", 42, "new body")

    assert server.calls[0][0] == "GET"
    assert server.calls[-1][0] == "PUT"
    assert server.calls[-1][1].endswith("/notes/42")
    assert server.calls[-1][2] == {"body": "new body"}


def test_gitlab_http_error_is_reported():
    with gitlab_server(fail_token="bad") as (url, _):
        client = GitLabClient(url, "bad")
        with pytest.raises(GitLabError, match="HTTP 403"):
            client.find_note("group/project", "7", "marker")


def test_rejects_non_http_api_url():
    with pytest.raises(GitLabError, match="http"):
        GitLabClient("file:///tmp/gitlab", "secret")


def test_retries_transient_get(monkeypatch):
    monkeypatch.setattr("codex_gitlab_review.gitlab.time.sleep", lambda _: None)
    with gitlab_server(transient={"GET": 1}) as (url, server):
        client = GitLabClient(url, "secret")
        assert client.find_note("group/project", "7", "marker") is None
    assert [call[0] for call in server.calls] == ["GET", "GET"]


def test_does_not_retry_note_creation():
    with gitlab_server(transient={"POST": 1}) as (url, server):
        client = GitLabClient(url, "secret")
        with pytest.raises(GitLabError, match="HTTP 502"):
            client.create_note("group/project", "7", "review body")
    assert [call[0] for call in server.calls] == ["POST"]
