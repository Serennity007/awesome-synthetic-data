#!/usr/bin/env python3
"""Check every catalog URL. GitHub repositories use the REST API when a token is available."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "catalog.json"
GITHUB = re.compile(r"^https://github\.com/([^/]+)/([^/#?]+?)/?$")


def request(url: str, token: str | None = None, method: str = "GET") -> int:
    headers = {"User-Agent": "Serennity007-awesome-link-check/1.0", "Accept": "application/vnd.github+json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers, method=method)
    with urllib.request.urlopen(req, timeout=25) as response:
        return response.status


def check(url: str, token: str | None) -> tuple[bool, str]:
    match = GITHUB.match(url)
    if match:
        owner, repo = match.groups()
        target = f"https://api.github.com/repos/{owner}/{repo.removesuffix('.git')}"
        if not token:
            target = url
    else:
        target = url
    last = ""
    for attempt in range(3):
        try:
            status = request(target, token if match else None, "GET")
            return 200 <= status < 300, f"HTTP {status}"
        except urllib.error.HTTPError as exc:
            last = f"HTTP {exc.code}"
            if exc.code == 404:
                return False, last
            if exc.code == 403 and exc.headers.get("x-ratelimit-remaining") == "0":
                return False, "GitHub API rate limit exhausted; set GITHUB_TOKEN"
        except Exception as exc:  # network failures are reported, not hidden
            last = f"{type(exc).__name__}: {exc}"
        time.sleep(1 + attempt * 2)
    return False, last


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=0, help="check only the first N GitHub entries (debugging)")
    args = parser.parse_args()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    token = os.environ.get("GITHUB_TOKEN") or None
    urls = []
    seen = set()
    for section in data["sections"]:
        for item in section["items"]:
            if item["url"] not in seen:
                seen.add(item["url"])
                urls.append((item["name"], item["url"]))
    if args.limit:
        urls = [pair for pair in urls if GITHUB.match(pair[1])][: args.limit]
    failures = []
    for name, url in urls:
        ok, detail = check(url, token)
        print(f"{'OK  ' if ok else 'FAIL'} {name} | {url} | {detail}", flush=True)
        if not ok:
            failures.append((name, url, detail))
        time.sleep(0.08)
    print(f"\nChecked {len(urls)} URLs; failures: {len(failures)}")
    for name, url, detail in failures:
        print(f"  {name}: {url} ({detail})", file=sys.stderr)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
