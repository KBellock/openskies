# Open Skies PhotoForecast — website

Static marketing, support, and privacy site for the **Open Skies PhotoForecast**
iOS app. No build step: plain HTML + one stylesheet, served by GitHub Pages at
<https://openskiesapp.com>.

## Pages

| File | Purpose | App Store Connect field |
| --- | --- | --- |
| `index.html` | Marketing landing page | Marketing URL (optional) |
| `support.html` | Contact + FAQ | **Support URL** (required) |
| `privacy.html` | Privacy policy | **Privacy Policy URL** (required) |

`privacy.html` is the **source of truth** for the privacy policy text. The app
repo links to it (`PRIVACY_URL` in `lib/premium/config.ts`) and its `PRIVACY.md`
is only a pointer here, so edit the policy in this file and bump the
"Last updated" date when you do. Nothing needs syncing on the app side.

## Blog

Posts are Markdown in `blog/posts/<slug>.md` with a front-matter block:

```
---
title: Golden hour is not sixty minutes
description: One sentence, used for search results and link previews.
date: 2026-12-14
updated: 2026-12-20          # optional
tags: golden hour, planning  # optional
image: /assets/og-banner.png # optional
---

Body in Markdown.
```

Then rebuild:

```bash
python3 tools/build-blog.py
```

That regenerates, from the posts alone:

| Output | What it is |
| --- | --- |
| `blog/<slug>/index.html` | the post, at `/blog/<slug>/` |
| `blog/index.html` | the post listing |
| `feed.xml` | RSS feed |
| `sitemap.xml` | **all** URLs, static pages included |

Generated files are committed, so GitHub Pages still serves plain static HTML with
no build step. Never hand-edit the generated files — the next build overwrites them.

Each post gets a canonical URL, Open Graph and Twitter tags, and `BlogPosting`
structured data, so it can be indexed and shared without further work.

Requires `markdown` (`pip3 install markdown`); it is only needed to build, never
to serve.

### Scheduling posts

A post goes live on its `date`. Anything dated in the future is held back, so
you can write several at once and release them one per day:

```bash
python3 tools/build-blog.py                   # build what is due
python3 tools/build-blog.py --include-future  # preview scheduled posts locally
```

`.github/workflows/publish-posts.yml` runs the build daily at 14:00 UTC and
commits whatever has come due. Dates are compared in UTC. If nothing is due the
build is byte-identical and nothing is committed, so the history stays clean.

Trigger it by hand any time from the repo's **Actions** tab → *Publish scheduled
posts* → *Run workflow*.

GitHub's scheduler is best-effort: a run can start late when the service is
busy, so treat the time as approximate rather than exact.

## Local preview

```bash
python3 -m http.server 8000
```

Then open http://localhost:8000.

## Deploying

Pushed to `main`; GitHub Pages serves the repo root. `.nojekyll` is present so
Pages copies files as-is rather than running Jekyll. `CNAME` binds the custom
domain `openskiesapp.com` (DNS is on Cloudflare: four apex `A` records to
GitHub's Pages IPs, plus `www` as a `CNAME` — all unproxied / DNS-only).

## Assets

- `assets/emblem.svg` — aperture-iris mark, drawn as SVG (favicon + brand + hero).
- `assets/app-icon.png`, `assets/favicon.png` — copied from the app's `assets/`.

Brand: background `#0a0d12`, surface `#111620`, amber `#f0a500`, text `#e6edf3`.
