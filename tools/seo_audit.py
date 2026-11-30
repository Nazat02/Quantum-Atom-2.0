#!/usr/bin/env python3
"""
Quantum Atom 2.0 - SEO audit. Exits non-zero if anything that matters is broken.

    python3 tools/seo_audit.py

Checks, for every page in sitemap.xml and every .html file:
  title / meta description present, unique and a sensible length; one canonical that matches the
  expected public URL; exactly one h1; valid JSON-LD; Open Graph + Twitter tags; internal links and
  assets resolve; sitemap lists exactly the indexable pages and every listed URL exists on disk.
"""
from __future__ import annotations

import json
import os
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote

ROOT = Path(__file__).resolve().parent.parent
BASE = os.environ.get("QA_BASE_URL", "https://nazat02.github.io/Quantum-Atom-2.0/").rstrip("/") + "/"
errors, warnings = [], []


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self._in_title = "", False
        self.meta, self.links, self.hrefs, self.ld = {}, [], [], []
        self.h1 = 0
        self._ld = False
        self._buf = ""
        self.canon = []
        self.noindex = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._in_title = True
        elif tag == "meta":
            k = a.get("name") or a.get("property")
            if k:
                self.meta.setdefault(k, a.get("content", ""))
            if a.get("name") == "robots" and "noindex" in a.get("content", ""):
                self.noindex = True
        elif tag == "link":
            if a.get("rel") == "canonical":
                self.canon.append(a.get("href"))
            if a.get("href"):
                self.links.append(a["href"])
        elif tag == "h1":
            self.h1 += 1
        elif tag == "a" and a.get("href"):
            self.hrefs.append(a["href"])
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._ld, self._buf = True, ""

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "script" and self._ld:
            self._ld = False
            self.ld.append(self._buf)

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._ld:
            self._buf += data


def fail(msg):
    errors.append(msg)


def warn(msg):
    warnings.append(msg)


def expected_url(rel: str) -> str:
    return BASE if rel == "index.html" else BASE + rel


def main():
    pages = sorted(p for p in ROOT.rglob("*.html") if "tools" not in p.parts)
    sm_text = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    sm_urls = re.findall(r"<loc>(.*?)</loc>", sm_text)
    seen_titles, seen_desc, indexable = {}, {}, set()

    for p in pages:
        rel = p.relative_to(ROOT).as_posix()
        src = p.read_text(encoding="utf-8")
        pg = Page()
        pg.feed(src)
        is404 = rel == "404.html"
        t, d = pg.title.strip(), pg.meta.get("description", "").strip()

        if not t: fail(f"{rel}: missing <title>")
        if not d: fail(f"{rel}: missing meta description")
        if len(t) > 70: warn(f"{rel}: title is {len(t)} chars (aim for <= 60-70)")
        if d and not is404 and not 70 <= len(d) <= 175: warn(f"{rel}: description is {len(d)} chars (aim for 70-165)")
        if pg.h1 != 1 and not is404: fail(f"{rel}: expected exactly 1 <h1>, found {pg.h1}")
        if is404:
            if not pg.noindex: fail("404.html must be noindex")
            continue
        indexable.add(rel)
        seen_titles.setdefault(t, []).append(rel)
        seen_desc.setdefault(d, []).append(rel)

        if len(pg.canon) != 1: fail(f"{rel}: expected 1 canonical, found {len(pg.canon)}")
        elif pg.canon[0] != expected_url(rel): fail(f"{rel}: canonical {pg.canon[0]} != {expected_url(rel)}")
        for k in ("og:title", "og:description", "og:url", "og:image", "twitter:card", "twitter:image"):
            if not pg.meta.get(k): fail(f"{rel}: missing {k}")
        if pg.meta.get("og:url") != expected_url(rel): fail(f"{rel}: og:url mismatch")
        if "noindex" in pg.meta.get("robots", ""): fail(f"{rel}: unexpectedly noindex")

        if not pg.ld: fail(f"{rel}: no JSON-LD")
        for blob in pg.ld:
            try:
                obj = json.loads(blob)
                assert obj.get("@context") == "https://schema.org"
                for node in obj.get("@graph", []):
                    assert "@type" in node
            except Exception as exc:  # noqa: BLE001
                fail(f"{rel}: invalid JSON-LD ({exc})")

        if rel.startswith("element/"):
            ld = json.loads(pg.ld[0])["@graph"]
            faq = next((n for n in ld if n["@type"] == "FAQPage"), None)
            if not faq or len(faq["mainEntity"]) < 3: fail(f"{rel}: FAQ schema missing/short")

        base_dir = p.parent
        for ref in pg.hrefs + pg.links:
            u = urlparse(ref)
            if u.scheme in ("http", "https", "mailto", "data", "javascript", "tel") or ref.startswith("#") or not ref:
                continue
            target = (base_dir / unquote(u.path)).resolve() if u.path else p
            if target.is_dir(): target = target / "index.html"
            if not target.exists(): fail(f"{rel}: broken internal link {ref}")

    for title, who in seen_titles.items():
        if len(who) > 1: fail(f"duplicate title {title!r}: {who[:3]}")
    for desc, who in seen_desc.items():
        if len(who) > 1: fail(f"duplicate description on {who[:3]}")

    # sitemap <-> files
    listed = set()
    for u in sm_urls:
        if not u.startswith(BASE): fail(f"sitemap URL outside base: {u}"); continue
        rel = u[len(BASE):] or "index.html"
        listed.add(rel)
        if not (ROOT / rel).exists(): fail(f"sitemap lists missing file: {rel}")
    for rel in indexable - listed: fail(f"indexable page not in sitemap: {rel}")
    for rel in listed - indexable: warn(f"sitemap lists page not audited: {rel}")
    if len(sm_urls) != len(set(sm_urls)): fail("duplicate URLs in sitemap")
    if len(sm_urls) > 50000: fail("sitemap exceeds 50,000 URLs")

    robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
    if f"Sitemap: {BASE}sitemap.xml" not in robots: fail("robots.txt does not point at sitemap.xml")
    try:
        json.loads((ROOT / "manifest.webmanifest").read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        fail(f"manifest.webmanifest invalid: {exc}")
    for f in ("og-image.png", "favicon.ico", "apple-touch-icon.png", "icon-192.png", "icon-512.png", "icon-maskable-512.png"):
        if not (ROOT / f).exists(): fail(f"missing asset {f}")

    print(f"Audited {len(pages)} pages, {len(sm_urls)} sitemap URLs.")
    for w in warnings: print("WARN ", w)
    for e in errors: print("FAIL ", e)
    print(f"{len(errors)} error(s), {len(warnings)} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
