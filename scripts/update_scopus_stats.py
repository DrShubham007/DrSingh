#!/usr/bin/env python3
"""Update the Citations and h-index numbers in index.html from Scopus.

Run by .github/workflows/scopus-stats.yml. Needs an Elsevier API key in the
SCOPUS_API_KEY environment variable (free from https://dev.elsevier.com).

If Scopus can't be reached or returns nothing usable, the page is left as it is.
"""
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

AUTHOR_ID = "57208179791"
PAGE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "index.html")
API = "https://api.elsevier.com/content"


def get(url, key):
    req = urllib.request.Request(url, headers={"X-ELS-APIKey": key, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def to_int(v):
    try:
        return int(str(v).strip())
    except (TypeError, ValueError):
        return None


def from_author_profile(key):
    """Citations and h-index as shown on the Scopus author profile."""
    data = get(f"{API}/author/author_id/{AUTHOR_ID}?view=METRICS", key)
    resp = data.get("author-retrieval-response", data)
    if isinstance(resp, list):
        resp = resp[0]
    core = resp.get("coredata", {})
    cites = to_int(core.get("citation-count") or core.get("citations-count"))
    h = to_int(resp.get("h-index") or core.get("h-index"))
    return cites, h


def from_documents(key):
    """Fallback: add up citations of each paper and work out the h-index."""
    counts, start = [], 0
    while True:
        q = urllib.parse.urlencode({"query": f"AU-ID({AUTHOR_ID})", "field": "citedby-count",
                                    "count": 25, "start": start})
        res = get(f"{API}/search/scopus?{q}", key)["search-results"]
        entries = [e for e in res.get("entry", []) if "error" not in e]
        counts += [to_int(e.get("citedby-count")) or 0 for e in entries]
        start += len(entries)
        if not entries or start >= to_int(res.get("opensearch:totalResults")):
            break
    counts.sort(reverse=True)
    h = sum(1 for i, c in enumerate(counts, 1) if c >= i)
    return (sum(counts) if counts else None), (h if counts else None)


def main():
    key = os.environ.get("SCOPUS_API_KEY", "").strip()
    if not key:
        print("::warning::SCOPUS_API_KEY secret is not set; numbers left unchanged.")
        return 0

    cites = h = None
    for fetch in (from_author_profile, from_documents):
        try:
            cites, h = fetch(key)
        except (urllib.error.URLError, KeyError, ValueError, TypeError) as e:
            print(f"{fetch.__name__} failed: {e}")
            continue
        print(f"{fetch.__name__}: citations={cites}, h-index={h}")
        if cites and h:
            break

    if not cites or not h:
        print("::warning::Could not get numbers from Scopus; page left unchanged.")
        return 0

    with open(PAGE, encoding="utf-8") as f:
        html = f.read()
    new = re.sub(r"<b>[\d,]+</b>(<span>Citations</span>)", rf"<b>{cites}</b>\1", html)
    new = re.sub(r"<b>\d+</b>(<span>h-index</span>)", rf"<b>{h}</b>\1", new)
    if new == html:
        print("Numbers already up to date.")
        return 0
    with open(PAGE, "w", encoding="utf-8") as f:
        f.write(new)
    print(f"Updated index.html: {cites} citations, h-index {h}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
