#!/usr/bin/env python3
"""Builds payloads.json from sources.json.

sources.json is the hand-kept list: where each payload lives, its name,
category and description. This script looks up each one's newest release
and adds the version, the payload file's name and download link, its
SHA-256 (when the host gives one) and the release date, in the format
Magpie and PS5 Payload Manager read ({"payloads": [...]}).

GitHub and Gitea/Forgejo hosts (Codeberg and others) are supported. A
payload whose lookup fails keeps what the previous payloads.json had.

Set GITHUB_TOKEN for a higher GitHub rate limit (the GitHub Action does).
Only the standard library is used.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = os.path.join(HERE, "sources.json")
OUTPUT = os.path.join(HERE, "payloads.json")

# files in a release that are not the payload itself
SKIP = re.compile(
    r"(ps4|orbis|stop|uninstall|status|check|diag|probe|restore|debug|testonly|"
    r"[-_]dev\b|[-_]test|core\.elf$|esp32|\.sha256$|[-_]src\b|[-_]source\b)",
    re.I,
)
PAYLOAD = re.compile(r"\.(elf|bin)$", re.I)
# homebrew apps (most emulators) are released as a zip of the app's folder;
# entries with "zip": true take the zip (or an .elf/.bin if there's no zip)
APP = re.compile(r"\.zip$", re.I)


def get(url):
    headers = {"Accept": "application/json", "User-Agent": "magpie-catalog"}
    tok = os.environ.get("GITHUB_TOKEN")
    if tok and urlparse(url).hostname == "api.github.com":
        headers["Authorization"] = "Bearer " + tok
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def releases(source):
    """The repository's releases, newest first, and its owner."""
    u = urlparse(source)
    owner, repo = u.path.strip("/").split("/")[:2]
    if u.hostname == "github.com":
        api = f"https://api.github.com/repos/{owner}/{repo}/releases?per_page=15"
    else:  # Gitea / Forgejo
        api = f"https://{u.hostname}/api/v1/repos/{owner}/{repo}/releases?limit=15"
    return get(api), owner, repo


def pick_asset(assets, pattern, zip_ok=False):
    files = [a for a in assets if PAYLOAD.search(a["name"])]
    if zip_ok:
        files = [a for a in assets if APP.search(a["name"])] or files
    if pattern:
        rx = re.compile(pattern, re.I)
        files = [a for a in files if rx.search(a["name"])]
    else:
        files = [a for a in files if not SKIP.search(a["name"])] or files
        files.sort(key=lambda a: (
            not a["name"].lower().endswith(".elf"),
            not re.search(r"ps5|prospero|ppsa", a["name"], re.I),
            len(a["name"]),
        ))
    return files[0] if files else None


def build_one(src, previous):
    out = {
        "id": "",
        "name": src["name"],
        "filename": "",
        "url": "",
        "source": src["source"],
        "author": "",
        "description": src["description"],
        "version": "",
        "category": src["category"],
        "checksum": "",
        "last_update": "",
    }
    try:
        rels, owner, repo = releases(src["source"])
    except (urllib.error.URLError, ValueError, KeyError, TimeoutError) as e:
        old = previous.get(src["source"].lower())
        print(f"  ! {src['source']}: {e} (kept the previous entry)", file=sys.stderr)
        if old:
            old.update({k: src[k] for k in ("name", "description", "category")})
        return old
    out["id"] = f"{owner}-{repo}".lower()
    out["author"] = owner
    rels = [r for r in rels if not r.get("draft")]
    # a full release first; a pre-release only when there's nothing else
    for r in sorted(rels, key=lambda r: bool(r.get("prerelease"))):
        a = pick_asset(r.get("assets") or [], src.get("asset"), src.get("zip"))
        if not a:
            continue
        digest = a.get("digest") or ""
        out.update({
            "filename": a["name"],
            "url": a["browser_download_url"],
            "version": r.get("tag_name") or "",
            "checksum": digest[7:] if digest.startswith("sha256:") else "",
            "last_update": r.get("published_at") or "",
        })
        return out
    print(f"  ! {src['source']}: no release with a payload file", file=sys.stderr)
    return previous.get(src["source"].lower())


def main():
    sources = json.load(open(SOURCES, encoding="utf-8"))["payloads"]
    previous = {}
    if os.path.exists(OUTPUT):
        for p in json.load(open(OUTPUT, encoding="utf-8")).get("payloads", []):
            previous[p["source"].lower()] = p
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(lambda s: build_one(s, previous), sources))
    payloads = sorted((p for p in results if p), key=lambda p: p["name"].lower())
    with open(OUTPUT, "w", encoding="utf-8") as f:
        json.dump({"payloads": payloads}, f, indent=2, ensure_ascii=False)
        f.write("\n")
    print(f"{len(payloads)} of {len(sources)} payloads written to payloads.json")


if __name__ == "__main__":
    main()
