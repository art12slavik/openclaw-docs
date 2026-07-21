#!/usr/bin/env python3
"""Fetch current official OpenClaw docs into a small local cache."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

INDEX_URL = "https://docs.openclaw.ai/llms.txt"
FULL_URL = "https://docs.openclaw.ai/llms-full.txt"
ALLOWED_HOST = "docs.openclaw.ai"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Fetch the OpenClaw docs index, full corpus, or one docs page."
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--full", action="store_true", help="fetch llms-full.txt")
    group.add_argument("--page", help="fetch one docs.openclaw.ai page URL or path")
    parser.add_argument("--cache-dir", type=Path, help="cache directory")
    parser.add_argument(
        "--max-age", type=int, default=86400, help="reuse cache for this many seconds"
    )
    parser.add_argument("--refresh", action="store_true", help="ignore cached content")
    return parser.parse_args()


def resolve_url(args: argparse.Namespace) -> str:
    if args.full:
        return FULL_URL
    if not args.page:
        return INDEX_URL
    value = args.page.strip()
    if value.startswith("/"):
        value = f"https://{ALLOWED_HOST}{value}"
    elif not urllib.parse.urlparse(value).scheme:
        value = f"https://{ALLOWED_HOST}/{value.lstrip('/')}"
    parsed = urllib.parse.urlparse(value)
    if parsed.scheme != "https" or parsed.hostname != ALLOWED_HOST:
        raise ValueError(f"only https://{ALLOWED_HOST} pages are allowed")
    path = parsed.path
    if not path.endswith((".md", ".txt")):
        path = f"{path.rstrip('/')}.md"
    return urllib.parse.urlunparse(parsed._replace(path=path, fragment=""))


def cache_root(explicit: Path | None) -> Path:
    if explicit:
        return explicit.expanduser()
    base = os.environ.get("TMPDIR") or tempfile.gettempdir()
    return Path(base) / "openclaw-docs-cache"


def destination(root: Path, url: str) -> Path:
    parsed = urllib.parse.urlparse(url)
    name = Path(parsed.path).name or "index.md"
    digest = hashlib.sha256(url.encode("utf-8")).hexdigest()[:12]
    return root / f"{digest}-{name}"


def fetch(url: str, target: Path, max_age: int, refresh: bool) -> str:
    if target.exists() and not refresh:
        age = time.time() - target.stat().st_mtime
        if age <= max(0, max_age):
            return "cache"
    request = urllib.request.Request(
        url,
        headers={"Accept": "text/markdown,text/plain;q=0.9", "User-Agent": "openclaw-docs-skill/1"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        body = response.read()
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_suffix(target.suffix + ".tmp")
    temporary.write_bytes(body)
    temporary.replace(target)
    return "network"


def main() -> int:
    args = parse_args()
    try:
        url = resolve_url(args)
        root = cache_root(args.cache_dir)
        target = destination(root, url)
        source = fetch(url, target, args.max_age, args.refresh)
    except (ValueError, OSError, urllib.error.URLError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(
        json.dumps(
            {
                "url": url,
                "path": str(target.resolve()),
                "source": source,
                "fetched_at": int(target.stat().st_mtime),
            },
            ensure_ascii=False,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
