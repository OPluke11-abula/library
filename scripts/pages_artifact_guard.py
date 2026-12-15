"""Bounded public metadata preflight for the Library Pages artifact.

This checks the REST view, not the Actions internal artifact service.
Do not retry deployment creation or infer internal visibility from this check.
The repository is public; no token or new workflow permission is required.
"""
import json
import os
import re
import time
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen


class GuardError(RuntimeError):
    pass


def validate_metadata(payload, name, artifact_id, run_id, head_sha):
    if not isinstance(payload, dict) or not isinstance(payload.get("artifacts"), list):
        raise GuardError("Invalid artifact list response")
    entries = payload["artifacts"]
    count = payload.get("total_count")
    if type(count) is not int or count != len(entries):
        raise GuardError("Incomplete artifact list")
    if not entries:
        return False
    if len(entries) != 1:
        raise GuardError("Duplicate or unexpected artifacts")
    item = entries[0]
    if not isinstance(item, dict) or item.get("name") != name or item.get("id") != artifact_id:
        raise GuardError("Artifact identity mismatch")
    run = item.get("workflow_run")
    if not isinstance(run, dict) or run.get("id") != run_id or run.get("head_sha") != head_sha:
        raise GuardError("Artifact source run or revision mismatch")
    if item.get("expired") is not False or type(item.get("size_in_bytes")) is not int or item["size_in_bytes"] <= 0:
        raise GuardError("Artifact expired or invalid size")
    return True


def wait_for_artifact(fetch, name, artifact_id, run_id, head_sha, *, sleep=time.sleep, delays=(0, 1, 2, 4, 8, 16)):
    for delay in delays:
        if delay:
            sleep(delay)
        try:
            payload = fetch()
        except HTTPError as exc:
            if exc.code not in (500, 502, 503, 504):
                raise GuardError(f"Artifact metadata HTTP {exc.code}; stop without retrying") from None
            continue
        except (URLError, TimeoutError):
            continue
        if validate_metadata(payload, name, artifact_id, run_id, head_sha):
            return
    raise GuardError("Artifact metadata not visible within bounded attempts")


def main():
    repo = os.environ["GITHUB_REPOSITORY"]
    run_id = int(os.environ["GITHUB_RUN_ID"])
    attempt = int(os.environ["GITHUB_RUN_ATTEMPT"])
    head_sha = os.environ["GITHUB_SHA"]
    artifact_id = int(os.environ["EXPECTED_ARTIFACT_ID"])
    name = os.environ["ARTIFACT_NAME"]
    if (not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repo)
            or min(run_id, attempt, artifact_id) <= 0
            or not re.fullmatch(r"[0-9a-f]{40}", head_sha)
            or name != f"github-pages-{run_id}-{attempt}"):
        raise GuardError("Invalid artifact preflight context")
    url = f"https://api.github.com/repos/{repo}/actions/runs/{run_id}/artifacts?" + urlencode({"name": name, "per_page": 100})

    def fetch():
        request = Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "Grand-Library-Pages-Preflight"})
        with urlopen(request, timeout=5) as response:
            return json.load(response)

    wait_for_artifact(fetch, name, artifact_id, run_id, head_sha)
    print(f"PUBLIC_REST_ARTIFACT_VERIFIED run={run_id} attempt={attempt} id={artifact_id}")
    # Small bounded settling interval; not a proof of internal visibility.
    time.sleep(5)


if __name__ == "__main__":
    try:
        main()
    except (GuardError, ValueError, KeyError) as exc:
        raise SystemExit(f"Pages artifact preflight failed: {exc}") from None
