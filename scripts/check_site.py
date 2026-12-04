#!/usr/bin/env python3
"""Validate the built site: SEO metadata, links, assets, sitemap, and feed."""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

ROOT = Path("_site")
SITE = "https://sumitkpandit.com"
INDEXABLE_EXCEPTIONS = {"/404.html"}
SKIP_SCHEMES = ("http://", "https://", "mailto:", "tel:", "data:", "javascript:")


class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.description = ""
        self.canonical = ""
        self.og: dict[str, str] = {}
        self.twitter: dict[str, str] = {}
        self.robots = ""
        self.h1_count = 0
        self.ids: dict[str, int] = {}
        self.links: list[str] = []
        self.images: list[tuple[str, str | None]] = []
        self.assets: list[str] = []
        self.jsonld: list[str] = []
        self._in_title = False
        self._in_jsonld = False
        self._skip_text = 0
        self._jsonld_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr = {k: (v or "") for k, v in attrs}

        if "id" in attr:
            self.ids[attr["id"]] = self.ids.get(attr["id"], 0) + 1

        if tag == "title":
            self._in_title = True
        elif tag == "h1":
            self.h1_count += 1
        elif tag == "meta":
            name = attr.get("name", "").lower()
            prop = attr.get("property", "").lower()
            content = attr.get("content", "")
            if name == "description":
                self.description = content
            elif name == "robots":
                self.robots = content
            elif name == "twitter:card":
                self.twitter["card"] = content
            elif name == "twitter:title":
                self.twitter["title"] = content
            elif name == "twitter:description":
                self.twitter["description"] = content
            elif name == "twitter:image":
                self.twitter["image"] = content
            elif prop.startswith("og:"):
                self.og[prop[3:]] = content
        elif tag == "link":
            rel = attr.get("rel", "").lower()
            href = attr.get("href", "")
            if rel == "canonical":
                self.canonical = href
            elif rel == "stylesheet" and href:
                self.assets.append(href)
        elif tag == "a" and "href" in attr:
            self.links.append(attr["href"])
        elif tag == "img":
            self.images.append((attr.get("src", ""), attr.get("alt")))
        elif tag == "script":
            src = attr.get("src", "")
            if src:
                self.assets.append(src)
            if attr.get("type", "").lower() == "application/ld+json":
                self._in_jsonld = True
                self._jsonld_buf = []
        elif tag in ("style", "script") and not self._in_jsonld:
            self._skip_text += 1

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False
        elif tag == "script" and self._in_jsonld:
            self._in_jsonld = False
            self.jsonld.append("".join(self._jsonld_buf).strip())
        elif tag in ("style", "script") and self._skip_text:
            self._skip_text -= 1

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data
        if self._in_jsonld:
            self._jsonld_buf.append(data)


def url_for(path: Path) -> str:
    rel = path.relative_to(ROOT).as_posix()
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel


def resolve_target(href: str, current: Path) -> tuple[Path | None, str]:
    parsed = urlparse(href)
    fragment = parsed.fragment
    path = unquote(parsed.path)

    if not path:
        return current, fragment

    if path.startswith("/"):
        candidate = ROOT / path.lstrip("/")
    else:
        candidate = current.parent / path

    candidates = [candidate]
    if path.endswith("/"):
        candidates = [candidate / "index.html"]
    elif candidate.suffix == "":
        candidates = [candidate, candidate.with_suffix(".html"), candidate / "index.html"]

    for item in candidates:
        if item.is_file():
            return item, fragment
    return None, fragment


def check_page(path: Path, errors: list[str]) -> None:
    rel = url_for(path)
    parser = PageParser()
    parser.feed(path.read_text(encoding="utf-8"))
    noindex = "noindex" in parser.robots.lower()

    def fail(message: str) -> None:
        errors.append(f"{rel}: {message}")

    if not parser.title.strip():
        fail("missing <title>")
    elif not 10 <= len(parser.title.strip()) <= 70:
        fail(f"title length {len(parser.title.strip())} (expected 10-70)")

    if not parser.description.strip():
        fail("missing meta description")
    elif not 50 <= len(parser.description.strip()) <= 180:
        fail(f"description length {len(parser.description.strip())} (expected 50-180)")

    if parser.h1_count != 1:
        fail(f"expected exactly one <h1>, found {parser.h1_count}")

    duplicates = [key for key, count in parser.ids.items() if count > 1]
    if duplicates:
        fail(f"duplicate ids: {', '.join(sorted(duplicates))}")

    if not noindex:
        expected_canonical = SITE + rel
        if parser.canonical != expected_canonical:
            fail(f"canonical {parser.canonical!r} != {expected_canonical!r}")
        for key in ("title", "description", "url", "image"):
            if not parser.og.get(key):
                fail(f"missing og:{key}")
        if parser.og.get("url") and parser.og["url"] != expected_canonical:
            fail(f"og:url {parser.og['url']!r} != {expected_canonical!r}")
        if parser.og.get("image") and not parser.og["image"].startswith(SITE + "/"):
            fail("og:image must be an absolute URL on the site domain")
        if parser.twitter.get("card") != "summary_large_image":
            fail("twitter:card should be summary_large_image")
        if not parser.twitter.get("image"):
            fail("missing twitter:image")

    for src, alt in parser.images:
        if alt is None:
            fail(f"image missing alt: {src}")
        if src and not src.startswith(SKIP_SCHEMES):
            target, _ = resolve_target(src, path)
            if target is None:
                fail(f"missing image: {src}")

    for asset in parser.assets:
        if asset.startswith(SKIP_SCHEMES):
            continue
        target, _ = resolve_target(asset, path)
        if target is None:
            fail(f"missing asset: {asset}")

    for href in parser.links:
        if href.startswith(SKIP_SCHEMES) or href == "#":
            continue
        if href.startswith("#"):
            fragment = href[1:]
            if fragment and fragment not in parser.ids:
                fail(f"missing anchor: {href}")
            continue
        target, fragment = resolve_target(href, path)
        if target is None:
            fail(f"broken link: {href}")
            continue
        if fragment and target.suffix == ".html":
            target_parser = PageParser()
            target_parser.feed(target.read_text(encoding="utf-8"))
            if fragment not in target_parser.ids:
                fail(f"missing anchor: {href}")

    for block in parser.jsonld:
        try:
            json.loads(block)
        except json.JSONDecodeError as exc:
            fail(f"invalid JSON-LD: {exc}")

    if noindex and rel not in INDEXABLE_EXCEPTIONS:
        fail("noindex page is not in the allowed exceptions")


def check_sitemap(errors: list[str], pages: list[Path]) -> None:
    sitemap = ROOT / "sitemap.xml"
    if not sitemap.is_file():
        errors.append("sitemap.xml: missing")
        return
    try:
        tree = ET.parse(sitemap)
    except ET.ParseError as exc:
        errors.append(f"sitemap.xml: invalid XML: {exc}")
        return

    locs = {node.text for node in tree.findall(".//{*}loc") if node.text}
    expected = {
        SITE + url_for(page)
        for page in pages
        if url_for(page) not in INDEXABLE_EXCEPTIONS
    }
    for url in sorted(expected - locs):
        errors.append(f"sitemap.xml: missing {url}")
    for url in sorted(locs - expected):
        if "github.io" in url:
            errors.append(f"sitemap.xml: contains old domain {url}")


def check_feed(errors: list[str]) -> None:
    feed = ROOT / "blog/feed.xml"
    if not feed.is_file():
        errors.append("blog/feed.xml: missing")
        return
    try:
        tree = ET.parse(feed)
    except ET.ParseError as exc:
        errors.append(f"blog/feed.xml: invalid XML: {exc}")
        return
    entries = tree.findall(".//{*}entry")
    if not entries:
        errors.append("blog/feed.xml: no entries")


def main() -> int:
    errors: list[str] = []

    if not ROOT.is_dir():
        print("_site is missing; run `npm run build` first.", file=sys.stderr)
        return 1

    pages = sorted(ROOT.rglob("*.html"))
    if not pages:
        print("_site contains no HTML pages.", file=sys.stderr)
        return 1

    for page in pages:
        check_page(page, errors)

    check_sitemap(errors, pages)
    check_feed(errors)

    robots = ROOT / "robots.txt"
    if not robots.is_file():
        errors.append("robots.txt: missing")
    elif "Sitemap:" not in robots.read_text(encoding="utf-8"):
        errors.append("robots.txt: missing Sitemap directive")

    not_found = ROOT / "404.html"
    if not not_found.is_file():
        errors.append("404.html: missing")

    for html in pages:
        text = html.read_text(encoding="utf-8")
        if "sumitkpandit.github.io" in text:
            errors.append(f"{url_for(html)}: contains old github.io URL")
        if not re.search(r"<html[^>]+lang=", text):
            errors.append(f"{url_for(html)}: missing html lang")

    if errors:
        print(f"{len(errors)} issue(s) found:\n", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    print(f"Checked {len(pages)} page(s): SEO, links, assets, sitemap, and feed are clean.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
