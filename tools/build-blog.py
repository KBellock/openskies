#!/usr/bin/env python3
"""Build the blog, the RSS feed and the sitemap from blog/posts/*.md.

Posts are Markdown with a front-matter block:

    ---
    title: Why golden hour is not sixty minutes
    description: One sentence for search results and link previews.
    date: 2026-12-14
    updated: 2026-12-20          # optional
    tags: golden hour, landscape # optional
    image: /assets/og-banner.png # optional
    ---

Scheduling
----------
A post goes live on its `date`. Anything dated in the future is held back, so
several posts can be written at once and released one per day. A GitHub Action
(.github/workflows/publish-posts.yml) rebuilds daily and commits whatever has
come due.

    python3 tools/build-blog.py                   # publish what is due
    python3 tools/build-blog.py --include-future  # preview scheduled posts too

Requires: markdown (pip install markdown)
"""
import html
import json
import shutil
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

try:
    import markdown
except ImportError:
    sys.exit("This needs the markdown package:  pip3 install markdown")

ROOT  = Path(__file__).resolve().parent.parent
POSTS = ROOT / "blog" / "posts"
BASE  = "https://openskiesapp.com"
SITE  = "Open Skies PhotoForecast"
OG_DEFAULT = "/assets/og-banner.png"

# Static pages that also belong in the sitemap.
STATIC_PAGES = ["/", "/support.html", "/privacy.html", "/terms.html", "/blog/"]

BEACON = ('<!-- Cloudflare Web Analytics — cookieless, no cross-site tracking. -->\n'
          '<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js"\n'
          '        data-cf-beacon=\'{"token": "5a6eaebb7597426e8801f39f93e0c8c6"}\'></script>')


def esc(t):
    return html.escape(str(t), quote=True)


def parse_post(path):
    raw = path.read_text(encoding="utf-8")
    if not raw.startswith("---"):
        sys.exit(f"{path.name}: missing the --- front-matter block")
    _, fm, body = raw.split("---", 2)

    meta = {}
    for line in fm.strip().splitlines():
        if not line.strip() or ":" not in line:
            continue
        k, v = line.split(":", 1)
        meta[k.strip().lower()] = v.strip()

    for required in ("title", "description", "date"):
        if not meta.get(required):
            sys.exit(f"{path.name}: front matter needs '{required}'")
    try:
        datetime.strptime(meta["date"], "%Y-%m-%d")
    except ValueError:
        sys.exit(f"{path.name}: date must be YYYY-MM-DD, got {meta['date']!r}")

    md = markdown.Markdown(extensions=["extra", "smarty", "sane_lists"])
    meta["html"] = md.convert(body.strip())
    meta["slug"] = path.stem
    meta["url"] = f"/blog/{path.stem}/"
    meta["words"] = len(re.sub(r"<[^>]+>", " ", meta["html"]).split())
    meta["minutes"] = max(1, round(meta["words"] / 200))
    meta["tags"] = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
    meta["image"] = meta.get("image", OG_DEFAULT)
    return meta


def pretty_date(d):
    return datetime.strptime(d, "%Y-%m-%d").strftime("%B %-d, %Y")


def head(title, description, url, image, *, og_type="website", published=None, updated=None):
    extra = ""
    if published:
        extra += f'\n<meta property="article:published_time" content="{published}">'
    if updated:
        extra += f'\n<meta property="article:modified_time" content="{updated}">'
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{BASE}{url}">
<meta name="theme-color" content="#0a0d12">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{BASE}{url}">
<meta property="og:image" content="{BASE}{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Open Skies PhotoForecast — know when the light will be right">
<meta name="twitter:card" content="summary_large_image">{extra}
<link rel="alternate" type="application/rss+xml" title="{SITE} blog" href="{BASE}/feed.xml">
<link rel="icon" href="/assets/emblem.svg" type="image/svg+xml">
<link rel="icon" href="/assets/favicon.png" sizes="48x48">
<link rel="apple-touch-icon" href="/assets/app-icon.png">
<link rel="stylesheet" href="/styles.css">
</head>
<body>

<header class="site-header">
  <div class="wrap">
    <a class="brand" href="/">
      <img class="brand-mark" src="/assets/emblem.svg" alt="" width="30" height="30">
      <span class="brand-name">Open Skies <span>PhotoForecast</span></span>
    </a>
    <nav class="site-nav" aria-label="Main">
      <a href="/">Home</a>
      <a href="/blog/" aria-current="page">Blog</a>
      <a href="/support.html">Support</a>
      <a href="/privacy.html">Privacy</a>
      <a href="/terms.html">Terms</a>
    </nav>
  </div>
</header>

<main>
"""


FOOT = f"""</main>

<footer class="site-footer">
  <div class="wrap">
    <span>© 2026 {SITE}</span>
    <nav aria-label="Footer">
      <a href="/">Home</a>
      <a href="/blog/">Blog</a>
      <a href="/privacy.html">Privacy</a>
      <a href="/terms.html">Terms</a>
    </nav>
  </div>
</footer>

{BEACON}

</body>
</html>
"""


def write_post(p):
    ld_data = {
        "@context": "https://schema.org",
        "@type": "BlogPosting",
        "headline": p["title"],
        "description": p["description"],
        "datePublished": p["date"],
        "dateModified": p.get("updated", p["date"]),
        "image": f"{BASE}{p['image']}",
        "author": {"@type": "Organization", "name": "Open Skies Development LLC"},
        "publisher": {
            "@type": "Organization",
            "name": SITE,
            "logo": {"@type": "ImageObject", "url": f"{BASE}/assets/app-icon.png"},
        },
        "mainEntityOfPage": {"@type": "WebPage", "@id": f"{BASE}{p['url']}"},
    }
    # json.dumps handles quoting; </script> is neutralised so the block cannot
    # be closed early by post content.
    ld = ('<script type="application/ld+json">\n'
          + json.dumps(ld_data, indent=2, ensure_ascii=False).replace("</", "<\\/")
          + '\n</script>')

    updated_line = ""
    if p.get("updated") and p["updated"] != p["date"]:
        updated_line = f' · Updated {pretty_date(p["updated"])}'

    tags = ""
    if p["tags"]:
        chips = "".join(f'<li>{esc(t)}</li>' for t in p["tags"])
        tags = f'<ul class="chips post-tags">{chips}</ul>'

    page = head(f"{p['title']} — {SITE}", p["description"], p["url"], p["image"],
                og_type="article", published=p["date"], updated=p.get("updated"))
    page += f"""
  <div class="page-head">
    <div class="wrap read">
      <p class="post-kicker"><a href="/blog/">Blog</a></p>
      <h1>{esc(p['title'])}</h1>
      <p class="post-meta">
        <time datetime="{p['date']}">{pretty_date(p['date'])}</time>{updated_line}
        · {p['minutes']} min read
      </p>
    </div>
  </div>

  <section>
    <div class="wrap">
      <article class="prose post-body">
{p['html']}
      </article>

      <div class="read post-foot">
        {tags}
        <p class="note">
          Open Skies PhotoForecast scores every hour from 0 to 100 for the kind of
          photography you actually do. <a href="/">See what it does</a> ·
          <a href="/blog/">More posts</a>
        </p>
      </div>
    </div>
  </section>
{ld}
"""
    out = ROOT / "blog" / p["slug"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page + FOOT, encoding="utf-8")
    return out


def write_index(posts):
    if posts:
        items = "\n".join(f"""        <li class="post-card">
          <p class="post-meta"><time datetime="{p['date']}">{pretty_date(p['date'])}</time> · {p['minutes']} min read</p>
          <h2><a href="{p['url']}">{esc(p['title'])}</a></h2>
          <p>{esc(p['description'])}</p>
        </li>""" for p in posts)
        body = f'      <ul class="post-list">\n{items}\n      </ul>'
    else:
        body = ('      <p class="note">No posts yet — the first one is on its way.</p>')

    page = head(f"Blog — {SITE}",
                "Field notes on light, weather and planning photographs: golden hour, the Milky Way, fog and the conditions that make a picture.",
                "/blog/", OG_DEFAULT)
    page += f"""
  <div class="page-head">
    <div class="wrap read">
      <h1>Blog</h1>
      <p>
        Field notes on light, weather and planning a shoot — how golden hour
        actually behaves, what the moon does to a night sky, and when it is
        worth going out.
      </p>
    </div>
  </div>

  <section>
    <div class="wrap">
{body}
    </div>
  </section>
"""
    out = ROOT / "blog" / "index.html"
    out.write_text(page + FOOT, encoding="utf-8")
    return out


def write_feed(posts):
    # Derived from the newest post, not the clock, so rebuilding without new
    # content produces an identical file and the scheduled job has nothing to
    # commit.
    if posts:
        now = datetime.strptime(posts[0]["date"], "%Y-%m-%d").strftime("%a, %d %b %Y 00:00:00 +0000")
    else:
        now = "Thu, 01 Jan 1970 00:00:00 +0000"
    items = ""
    for p in posts:
        pub = datetime.strptime(p["date"], "%Y-%m-%d").strftime("%a, %d %b %Y 00:00:00 +0000")
        items += f"""    <item>
      <title>{esc(p['title'])}</title>
      <link>{BASE}{p['url']}</link>
      <guid isPermaLink="true">{BASE}{p['url']}</guid>
      <description>{esc(p['description'])}</description>
      <pubDate>{pub}</pubDate>
    </item>
"""
    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{SITE} — Blog</title>
    <link>{BASE}/blog/</link>
    <atom:link href="{BASE}/feed.xml" rel="self" type="application/rss+xml"/>
    <description>Field notes on light, weather and planning photographs.</description>
    <language>en</language>
    <lastBuildDate>{now}</lastBuildDate>
{items}  </channel>
</rss>
"""
    out = ROOT / "feed.xml"
    out.write_text(feed, encoding="utf-8")
    return out


def write_sitemap(posts):
    import subprocess
    rows = []
    for path in STATIC_PAGES:
        f = "index.html" if path == "/" else path.lstrip("/")
        if path == "/blog/":
            lastmod = max((p.get("updated", p["date"]) for p in posts), default=datetime.now().strftime("%Y-%m-%d"))
        else:
            lastmod = subprocess.run(["git", "log", "-1", "--format=%cs", "--", f],
                                     cwd=ROOT, capture_output=True, text=True).stdout.strip() \
                      or datetime.now().strftime("%Y-%m-%d")
        rows.append((f"{BASE}{path}", lastmod))
    for p in posts:
        rows.append((f"{BASE}{p['url']}", p.get("updated", p["date"])))

    urls = "\n".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{d}</lastmod>\n  </url>" for u, d in rows)
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           f"{urls}\n</urlset>\n")
    out = ROOT / "sitemap.xml"
    out.write_text(xml, encoding="utf-8")
    return out, len(rows)


def main():
    include_future = "--include-future" in sys.argv

    files = sorted(POSTS.glob("*.md"))
    everything = [parse_post(f) for f in files]
    everything.sort(key=lambda p: p["date"], reverse=True)

    # A post goes live on its own date. Anything dated ahead of today is held
    # back, so posts can be written in a batch and released one at a time.
    # Dates are compared in UTC, which is what the scheduled build runs on.
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    posts    = [p for p in everything if p["date"] <= today or include_future]
    upcoming = [p for p in everything if p["date"] > today]

    if upcoming and not include_future:
        print(f"  held back ({len(upcoming)} scheduled):")
        for p in upcoming:
            print(f"    {p['date']}  {p['title']}")
    elif upcoming:
        print(f"  --include-future: showing {len(upcoming)} unpublished post(s)")

    # Remove generated directories for posts that are no longer due. Without
    # this, a --include-future preview would leave future posts on disk and a
    # later commit would publish them early.
    live = {p["slug"] for p in posts}
    for d in sorted((ROOT / "blog").iterdir()):
        if d.is_dir() and d.name != "posts" and d.name not in live:
            shutil.rmtree(d)
            print(f"  removed {d.relative_to(ROOT)}  (not due yet)")

    for p in posts:
        print(f"  post    {write_post(p).relative_to(ROOT)}  ({p['words']} words, {p['minutes']} min)")
    print(f"  index   {write_index(posts).relative_to(ROOT)}  ({len(posts)} post(s))")
    print(f"  feed    {write_feed(posts).relative_to(ROOT)}")
    sm, n = write_sitemap(posts)
    print(f"  sitemap {sm.relative_to(ROOT)}  ({n} URLs)")


if __name__ == "__main__":
    main()
