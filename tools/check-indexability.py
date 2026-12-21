#!/usr/bin/env python3
"""Check that live blog posts are cleanly indexable.

Fetches the sitemap, then validates every blog post URL it lists. Exits
non-zero if anything is wrong, so it can gate a scheduled run.

Usage:
    python3 tools/check-indexability.py [--site https://openskiesapp.com] [URL ...]

With no URLs, checks every /blog/<slug>/ entry in the sitemap.
"""

import json
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser

SITE = "https://openskiesapp.com"
UA = "open-skies-indexability-check"


def get(url, method="GET"):
    req = urllib.request.Request(url, method=method, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            body = r.read().decode("utf-8", "replace") if method == "GET" else ""
            return r.status, dict(r.headers), body
    except urllib.error.HTTPError as e:
        return e.code, dict(e.headers), ""
    except Exception as e:
        return 0, {}, str(e)


class Head(HTMLParser):
    """Pulls the tags that decide indexing out of <head>."""

    def __init__(self):
        super().__init__()
        self.canonical = None
        self.robots = None
        self.title = None
        self.desc = None
        self.og = {}
        self.jsonld = []
        self._in_title = False
        self._in_ld = False
        self._ld = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "link" and a.get("rel", "").lower() == "canonical":
            self.canonical = a.get("href")
        elif tag == "meta":
            name = (a.get("name") or "").lower()
            prop = (a.get("property") or "").lower()
            if name == "robots":
                self.robots = (a.get("content") or "").lower()
            elif name == "description":
                self.desc = a.get("content")
            elif prop.startswith("og:"):
                self.og[prop] = a.get("content")
        elif tag == "title":
            self._in_title = True
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._in_ld, self._ld = True, ""

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "script" and self._in_ld:
            self._in_ld = False
            self.jsonld.append(self._ld)

    def handle_data(self, d):
        if self._in_title and self.title is None:
            self.title = d.strip()
        if self._in_ld:
            self._ld += d


def check(url, sitemap_urls, robots_txt):
    """Return (list_of_problems, list_of_notes) for one post URL."""
    bad, note = [], []

    status, headers, body = get(url)
    if status != 200:
        return [f"HTTP {status or 'connection failed'}"], note

    xr = (headers.get("X-Robots-Tag") or "").lower()
    if "noindex" in xr:
        bad.append(f"X-Robots-Tag header says noindex ({xr})")

    h = Head()
    h.feed(body)

    if h.robots and "noindex" in h.robots:
        bad.append(f"meta robots noindex ({h.robots})")

    if not h.canonical:
        bad.append("no canonical tag")
    elif h.canonical.rstrip("/") != url.rstrip("/"):
        bad.append(f"canonical points elsewhere: {h.canonical}")

    if url.rstrip("/") + "/" not in {u.rstrip("/") + "/" for u in sitemap_urls}:
        bad.append("not listed in sitemap.xml")

    path = url.split(SITE, 1)[-1] or "/"
    for line in robots_txt.splitlines():
        if line.lower().startswith("disallow:"):
            rule = line.split(":", 1)[1].strip()
            if rule and path.startswith(rule):
                bad.append(f"robots.txt disallows it (Disallow: {rule})")

    if not h.title:
        bad.append("no <title>")
    elif len(h.title) > 70:
        note.append(f"title is {len(h.title)} chars (Google truncates past ~60)")
    if not h.desc:
        bad.append("no meta description")
    elif not 50 <= len(h.desc) <= 165:
        note.append(f"meta description is {len(h.desc)} chars (aim 50-165)")

    img = h.og.get("og:image")
    if not img:
        bad.append("no og:image")
    elif not img.startswith("http"):
        bad.append(f"og:image is not absolute: {img}")
    else:
        s, _, _ = get(img, method="HEAD")
        if s != 200:
            bad.append(f"og:image returns HTTP {s}")
    if not h.og.get("og:url"):
        bad.append("no og:url")

    posting = None
    for raw in h.jsonld:
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as e:
            bad.append(f"JSON-LD does not parse ({e.msg})")
            continue
        for node in data if isinstance(data, list) else [data]:
            if isinstance(node, dict) and node.get("@type") == "BlogPosting":
                posting = node
    if posting is None:
        bad.append("no BlogPosting JSON-LD")
    else:
        for field in ("headline", "datePublished", "image"):
            if not posting.get(field):
                bad.append(f"BlogPosting JSON-LD missing {field}")

    return bad, note


def main():
    argv = sys.argv[1:]
    site = SITE
    if "--site" in argv:
        i = argv.index("--site")
        site = argv[i + 1].rstrip("/")
        del argv[i : i + 2]

    s, _, sm = get(f"{site}/sitemap.xml")
    if s != 200:
        print(f"FAIL  sitemap.xml returned HTTP {s}")
        return 2
    sitemap_urls = re.findall(r"<loc>([^<]+)</loc>", sm)

    s, _, robots_txt = get(f"{site}/robots.txt")
    if s != 200:
        print(f"warn  robots.txt returned HTTP {s}; skipping that check")
        robots_txt = ""

    urls = argv or sorted(
        u for u in sitemap_urls if re.search(r"/blog/[^/]+/?$", u)
    )
    if not urls:
        print("No blog post URLs found in the sitemap yet.")
        return 0

    failed = 0
    for url in urls:
        bad, note = check(url, sitemap_urls, robots_txt)
        slug = url.rstrip("/").rsplit("/", 1)[-1]
        if bad:
            failed += 1
            print(f"FAIL  {slug}")
            for b in bad:
                print(f"        - {b}")
        else:
            print(f"ok    {slug}")
        for n in note:
            print(f"        note: {n}")

    print(f"\n{len(urls) - failed}/{len(urls)} posts cleanly indexable")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
