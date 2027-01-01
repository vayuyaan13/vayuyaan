#!/usr/bin/env python3
"""Automated checks for the Vayuyaan GitHub Pages site.

Validates sitemap coverage, canonical metadata, basic document structure,
JSON-LD syntax, and local links/assets before a change is merged.
"""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
import json
from collections import Counter
from hashlib import sha256
from PIL import Image
import sys
import xml.etree.ElementTree as ET

SITE = "https://vayuyaan13.github.io/vayuyaan/"
# Keep local metadata assets under the same validation as visible page images. Final validation follows preview metadata repairs.
ROOT = Path(__file__).resolve().parents[1]
OFFICIAL_SOCIAL_PROFILES = (
    "https://www.instagram.com/vayuyaan_official/",
    "https://www.facebook.com/Vayuyaan.official/",
    "https://www.linkedin.com/company/vayuyaan/",
    "https://x.com/TechVayuyaan",
    "https://www.youtube.com/@vayuyaan",
    "https://www.pinterest.com/vayuyaan/",
    "https://www.threads.net/@vayuyaan_official",
)
SOCIAL_DOMAINS = {"instagram.com", "facebook.com", "linkedin.com", "x.com",
                  "twitter.com", "youtube.com", "pinterest.com", "threads.net", "threads.com"}


def is_social_profile(url: str) -> bool:
    host = urlsplit(url).hostname or ""
    return any(host == domain or host.endswith("." + domain) for domain in SOCIAL_DOMAINS)


def organization_nodes(value):
    if isinstance(value, dict):
        types = value.get("@type", [])
        if (types == "Organization" or isinstance(types, list) and "Organization" in types) and value.get("name") == "Vayuyaan":
            yield value
        for child in value.values():
            yield from organization_nodes(child)
    elif isinstance(value, list):
        for child in value:
            yield from organization_nodes(child)



class PageParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.title_parts: list[str] = []
        self.title_count = 0
        self.raster_images: list[tuple[str, str, str]] = []
        self.og_urls: list[str] = []
        self.twitter_cards: list[str] = []
        self.description: list[str] = []
        self.og_images: list[str] = []
        self.twitter_images: list[str] = []
        self.og_image_types: list[str] = []
        self.og_image_widths: list[str] = []
        self.og_image_heights: list[str] = []
        self.og_image_alts: list[str] = []
        self.no_social_preview = False
        self.canonicals: list[str] = []
        self.robots: list[str] = []
        self.h1_count = 0
        self.has_skip_link = False
        self.has_main_landmark = False
        self.has_primary_navigation = False
        self.menu_controls_navigation = False
        self.ids: set[str] = set()
        self.links: list[str] = []
        self.footer_profiles: list[str] = []
        self._in_footer = False
        self.images_missing_alt = 0
        self.images_missing_dimensions = 0
        self.jsonld_parts: list[str] = []
        self._in_title = False
        self._in_head = False
        self._in_jsonld = False
        self._jsonld_current: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        if tag == "footer":
            self._in_footer = True
        if tag == "a" and self._in_footer and a.get("href") and is_social_profile(a["href"]):
            self.footer_profiles.append(a["href"])
        if tag == "head":
            self._in_head = True
        if tag == "title" and self._in_head:
            self._in_title = True
            self.title_count += 1
        if tag == "h1":
            self.h1_count += 1
        if tag == "a" and "skip-link" in a.get("class", "").split() and a.get("href") == "#main-content":
            self.has_skip_link = True
        if tag == "main" and a.get("id") == "main-content":
            self.has_main_landmark = True
        if a.get("id") == "primary-navigation":
            self.has_primary_navigation = True
        if tag == "button" and a.get("aria-controls") == "primary-navigation":
            self.menu_controls_navigation = True
        if tag in ("img", "source") and a.get("srcset"):
            for candidate in a["srcset"].split(","):
                if candidate.strip():
                    self.links.append(candidate.strip().split()[0])
        if tag == "img":
            if a.get("src") and a.get("width") and a.get("height"):
                self.raster_images.append((a["src"], a["width"], a["height"]))
            if "alt" not in a:
                self.images_missing_alt += 1
            if not a.get("width") or not a.get("height"):
                self.images_missing_dimensions += 1
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "a" and a.get("name"):
            self.ids.add(a["name"])
        if tag == "meta":
            if a.get("property", "").lower() == "og:url":
                self.og_urls.append((a.get("content") or "").strip())
            if a.get("name", "").lower() == "twitter:card":
                self.twitter_cards.append((a.get("content") or "").strip())
            if a.get("name", "").lower() == "vayuyaan:no-social-preview" and a.get("content", "").lower() == "true":
                self.no_social_preview = True
            if a.get("name", "").lower() == "description" and a.get("content"):
                self.description.append(a["content"].strip())
            if a.get("name", "").lower() == "robots" and a.get("content"):
                self.robots.append(a["content"].lower())
            if a.get("property", "").lower() == "og:image" and a.get("content"):
                self.og_images.append(a["content"].strip())
                self.links.append(a["content"].strip())
            if a.get("property", "").lower() == "og:image:type" and a.get("content"):
                self.og_image_types.append(a["content"].strip())
            if a.get("property", "").lower() == "og:image:width" and a.get("content"):
                self.og_image_widths.append(a["content"].strip())
            if a.get("property", "").lower() == "og:image:height" and a.get("content"):
                self.og_image_heights.append(a["content"].strip())
            if a.get("property", "").lower() == "og:image:alt" and a.get("content"):
                self.og_image_alts.append(a["content"].strip())
            if a.get("name", "").lower() == "twitter:image" and a.get("content"):
                self.twitter_images.append(a["content"].strip())
                self.links.append(a["content"].strip())
        if tag == "link" and "canonical" in a.get("rel", "").lower().split():
            if a.get("href"):
                self.canonicals.append(a["href"].strip())
        for key in ("href", "src", "poster"):
            value = a.get(key)
            if value:
                self.links.append(value.strip())
        if tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self._in_jsonld = True
            self._jsonld_current = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "footer":
            self._in_footer = False
        if tag == "head":
            self._in_head = False
        if tag == "title":
            self._in_title = False
        if tag == "script" and self._in_jsonld:
            self.jsonld_parts.append("".join(self._jsonld_current).strip())
            self._in_jsonld = False
            self._jsonld_current = []

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title_parts.append(data)
        if self._in_jsonld:
            self._jsonld_current.append(data)


def social_profile_errors(parser: PageParser) -> list[str]:
    expected = Counter(OFFICIAL_SOCIAL_PROFILES)
    errors = []
    if Counter(parser.footer_profiles) != expected:
        errors.append("footer must contain each verified official social profile exactly once")
    orgs = []
    for block in parser.jsonld_parts:
        try:
            orgs.extend(organization_nodes(json.loads(block)))
        except json.JSONDecodeError:
            errors.append("invalid JSON-LD in social profile check")
    if not orgs:
        errors.append("missing Vayuyaan Organization schema")
    for org in orgs:
        values = org.get("sameAs")
        if not isinstance(values, list) or not all(isinstance(v, str) for v in values) or Counter(values) != expected:
            errors.append("Vayuyaan Organization sameAs must contain all seven official profiles exactly once")
    return errors


def page_url(path: Path) -> str:
    rel = path.relative_to(ROOT).as_posix()
    if rel == "index.html":
        return SITE
    if rel.endswith("/index.html"):
        return SITE + rel[:-len("index.html")]
    return SITE + rel


def local_target(page: Path, raw_url: str) -> tuple[Path | None, str]:
    absolute = urljoin(page_url(page), raw_url)
    parts = urlsplit(absolute)
    if parts.scheme not in ("http", "https") or parts.netloc != "vayuyaan13.github.io":
        return None, parts.fragment
    prefix = "/vayuyaan/"
    if not parts.path.startswith(prefix):
        return None, parts.fragment
    relative = unquote(parts.path[len(prefix):])
    target = (ROOT / relative) if relative else (ROOT / "index.html")
    if target.is_dir():
        target = target / "index.html"
    elif not target.exists() and not target.suffix:
        target = target / "index.html"
    return target, parts.fragment


def raster_details(path: Path) -> tuple[str, tuple[int, int], str]:
    """Fully decode the file; hash RGB pixels, not metadata or filename."""
    with Image.open(path) as image:
        image.load()
        return image.format, image.size, sha256(image.convert("RGB").tobytes()).hexdigest()


def social_preview_details(path: Path) -> str:
    fmt, size, fingerprint = raster_details(path)
    if fmt != "JPEG" or size != (1200, 630):
        raise ValueError(f"actual preview is {fmt} {size}, expected JPEG 1200x630")
    if path.stat().st_size >= 1_000_000:
        raise ValueError("social preview must be smaller than 1 MB")
    return fingerprint


def sitemap_urls(path: Path) -> list[str]:
    if path.suffix == ".txt":
        return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    root = ET.parse(path).getroot()
    if root.tag.rsplit("}", 1)[-1] != "urlset":
        raise ValueError("expected sitemap urlset")
    return [(n.text or "").strip() for n in root.iter() if n.tag.rsplit("}", 1)[-1] == "loc"]


def main() -> int:
    errors: list[str] = []
    html_files = sorted(p for p in ROOT.rglob("*.html") if ".git" not in p.parts)
    sitemap_path = ROOT / "sitemap.xml"

    if not sitemap_path.is_file():
        print("ERROR: sitemap.xml is missing")
        return 1

    try:
        sitemap = ET.parse(sitemap_path).getroot()
    except ET.ParseError as exc:
        print(f"ERROR: sitemap.xml is invalid: {exc}")
        return 1

    locs = [
        (node.text or "").strip()
        for node in sitemap.iter()
        if node.tag.endswith("loc")
    ]
    for name in ("sitemap-vayuyaan.xml", "sitemap.txt", "sitemap-vayuyaan.txt"):
        try:
            mirror = sitemap_urls(ROOT / name)
            if len(mirror) != len(set(mirror)) or set(mirror) != set(locs):
                errors.append(f"{name}: URL set differs from sitemap.xml or contains duplicates")
        except (OSError, ValueError, ET.ParseError) as exc:
            errors.append(f"{name}: invalid sitemap ({exc})")
    try:
        index = ET.parse(ROOT / "sitemap-index.xml").getroot()
        children = [(node.text or "").strip() for node in index.iter() if node.tag.rsplit("}", 1)[-1] == "loc"]
        expected = {SITE + name for name in ("sitemap.xml", "sitemap-vayuyaan.xml", "sitemap.txt", "sitemap-vayuyaan.txt")}
        if set(children) != expected or len(children) != len(expected):
            errors.append("sitemap-index.xml must reference each of the four child sitemaps once")
    except (OSError, ET.ParseError) as exc:
        errors.append(f"sitemap-index.xml: invalid ({exc})")
    try:
        protected_urls = set(sitemap_urls(ROOT / "scripts/published-urls.txt"))
        for missing in sorted(set(locs) - protected_urls):
            errors.append(f"new sitemap URL missing from published URL inventory: {missing}")
        for missing in sorted(protected_urls - set(locs)):
            errors.append(f"previously published URL removed from sitemap: {missing}")
    except (OSError, ValueError) as exc:
        errors.append(f"published URL inventory missing or invalid ({exc})")
    if len(locs) != len(set(locs)):
        errors.append("sitemap.xml contains duplicate URL entries")

    sitemap_paths: set[Path] = set()
    for loc in locs:
        parts = urlsplit(loc)
        if loc.startswith(SITE):
            rel = unquote(parts.path[len(urlsplit(SITE).path):])
            target = ROOT / rel / "index.html" if rel and not rel.endswith(".html") else ROOT / (rel or "index.html")
            if not target.is_file():
                errors.append(f"sitemap URL has no matching file: {loc}")
            else:
                sitemap_paths.add(target)
                if loc != page_url(target):
                    errors.append(f"sitemap URL is not canonical: {loc}")
        else:
            errors.append(f"sitemap URL is outside the GitHub Pages property: {loc}")

    parsed_pages: dict[Path, PageParser] = {}
    for path in html_files:
        parser = PageParser()
        try:
            source = path.read_text(encoding="utf-8")
            parser.feed(source)
            parser.close()
        except (UnicodeDecodeError, ValueError) as exc:
            errors.append(f"{path.relative_to(ROOT)}: HTML could not be read: {exc}")
            continue
        parsed_pages[path] = parser

        robots = " ".join(parser.robots)
        indexable = "noindex" not in robots
        rel = path.relative_to(ROOT).as_posix()
        if indexable or rel == "write-for-us/index.html":
            errors.extend(f"{rel}: {error}" for error in social_profile_errors(parser))
        if indexable:
            if parser.title_count != 1 or not "".join(parser.title_parts).strip():
                errors.append(f"{rel}: missing page title")
            if len(parser.description) != 1:
                errors.append(f"{rel}: expected exactly one meta description, found {len(parser.description)}")
            if len(parser.canonicals) != 1:
                errors.append(f"{rel}: expected exactly one canonical, found {len(parser.canonicals)}")
            elif parser.canonicals[0] != page_url(path):
                errors.append(f"{rel}: canonical is not self-referencing ({parser.canonicals[0]})")
            if parser.h1_count != 1:
                errors.append(f"{rel}: expected exactly one H1, found {parser.h1_count}")
            if parser.images_missing_alt:
                errors.append(f"{rel}: {parser.images_missing_alt} image(s) are missing an alt attribute")
            if parser.images_missing_dimensions:
                errors.append(f"{rel}: {parser.images_missing_dimensions} image(s) are missing explicit width/height attributes")
            if parser.no_social_preview:
                errors.append(f"{rel}: social preview opt-out is not allowed; publish a valid preview")
            if parser.og_urls != [page_url(path)]:
                errors.append(f"{rel}: expected one self-referencing og:url")
            if parser.twitter_cards != ["summary_large_image"]:
                errors.append(f"{rel}: expected twitter:card summary_large_image")
            if not parser.no_social_preview:
                if len(parser.og_images) != 1:
                    errors.append(f"{rel}: expected exactly one Open Graph image, found {len(parser.og_images)}")
                if len(parser.twitter_images) != 1:
                    errors.append(f"{rel}: expected exactly one X/Twitter image, found {len(parser.twitter_images)}")
                if len(parser.og_images) == 1:
                    image_url = parser.og_images[0]
                    if not image_url.lower().endswith((".jpg", ".jpeg")):
                        errors.append(f"{rel}: social preview must use a JPEG raster image")
                    if parser.twitter_images != parser.og_images:
                        errors.append(f"{rel}: Open Graph and X/Twitter images must match")
                if parser.og_image_types != ["image/jpeg"]:
                    errors.append(f"{rel}: expected og:image:type image/jpeg")
                if parser.og_image_widths != ["1200"] or parser.og_image_heights != ["630"]:
                    errors.append(f"{rel}: expected social image dimensions 1200x630")
                if len(parser.og_image_alts) != 1 or not parser.og_image_alts[0]:
                    errors.append(f"{rel}: expected one descriptive og:image:alt")
            if path not in sitemap_paths:
                errors.append(f"{rel}: indexable page is missing from sitemap")

        if indexable:
            if not parser.has_skip_link:
                errors.append(f"{rel}: missing skip link to #main-content")
            if not parser.has_main_landmark:
                errors.append(f"{rel}: missing main landmark id=main-content")
            if not parser.has_primary_navigation:
                errors.append(f"{rel}: missing primary-navigation id")
            if not parser.menu_controls_navigation:
                errors.append(f"{rel}: menu button must control #primary-navigation")
            if "Escape" not in source:
                errors.append(f"{rel}: mobile navigation must close with Escape")
            if ".focus()" not in source:
                errors.append(f"{rel}: closing mobile navigation with Escape must return focus to the menu button")

        if indexable:
            for block in parser.jsonld_parts:
                if not block:
                    errors.append(f"{rel}: empty JSON-LD script block")
                    continue
                try:
                    json.loads(block)
                except json.JSONDecodeError as exc:
                    errors.append(f"{rel}: invalid JSON-LD ({exc})")

    for path in sitemap_paths:
        parser = parsed_pages.get(path)
        if parser and "noindex" in " ".join(parser.robots):
            errors.append(f"{path.relative_to(ROOT)}: noindex page must not be in sitemap")

    seen_titles: dict[str, str] = {}
    seen_descriptions: dict[str, str] = {}
    seen_social_images: dict[str, str] = {}
    seen_pixels: dict[str, str] = {}
    decoded: dict[Path, tuple[str, tuple[int, int], str]] = {}
    for path, parser in parsed_pages.items():
        if "noindex" in " ".join(parser.robots):
            continue
        rel = path.relative_to(ROOT).as_posix()
        title = "".join(parser.title_parts).strip()
        description = parser.description[0].strip() if parser.description else ""
        if parser.og_images:
            image_url = parser.og_images[0]
            if image_url in seen_social_images:
                errors.append(f"{rel}: social preview image is shared with {seen_social_images[image_url]}")
            else:
                seen_social_images[image_url] = rel
            image_path, _ = local_target(path, image_url)
            if not image_path or not image_path.is_file():
                errors.append(f"{rel}: social preview must be an existing local asset")
            else:
                try:
                    image_path.resolve().relative_to(ROOT.resolve())
                    fingerprint = social_preview_details(image_path)
                    if fingerprint in seen_pixels:
                        errors.append(f"{rel}: identical preview pixels also used by {seen_pixels[fingerprint]}")
                    else:
                        seen_pixels[fingerprint] = rel
                except (OSError, ValueError) as exc:
                    errors.append(f"{rel}: invalid social preview ({exc})")
        for raw, width, height in parser.raster_images:
            target, _ = local_target(path, raw)
            if not target or not target.is_file() or target.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
                continue
            try:
                target.resolve().relative_to(ROOT.resolve())
                if target not in decoded:
                    decoded[target] = raster_details(target)
                fmt, (w, h), _ = decoded[target]
                expected_fmt = {".jpg": "JPEG", ".jpeg": "JPEG", ".png": "PNG", ".webp": "WEBP"}[target.suffix.lower()]
                if fmt != expected_fmt or int(width) <= 0 or int(height) <= 0:
                    raise ValueError("wrong file format or invalid dimensions")
                if abs((int(width) / int(height)) / (w / h) - 1) > .01:
                    raise ValueError(f"declared {width}x{height} has a different aspect ratio from actual {w}x{h}")
            except (OSError, ValueError) as exc:
                errors.append(f"{rel}: image {raw}: {exc}")
        if title in seen_titles:
            errors.append(f"{rel}: duplicate title also used by {seen_titles[title]}")
        else:
            seen_titles[title] = rel
        if description and description in seen_descriptions:
            errors.append(f"{rel}: duplicate meta description also used by {seen_descriptions[description]}")
        elif description:
            seen_descriptions[description] = rel

    for page, parser in parsed_pages.items():
        rel = page.relative_to(ROOT).as_posix()
        for raw in parser.links:
            if raw.startswith(("mailto:", "tel:", "javascript:", "data:")):
                continue
            target, fragment = local_target(page, raw)
            if target is None:
                continue
            try:
                target.resolve().relative_to(ROOT.resolve())
            except ValueError:
                errors.append(f"{rel}: local URL escapes repository: {raw}")
                continue
            if not target.is_file():
                errors.append(f"{rel}: broken local link or asset: {raw}")
                continue
            if fragment and target.suffix.lower() in (".html", ".htm"):
                target_parser = parsed_pages.get(target)
                if target_parser and fragment not in target_parser.ids:
                    errors.append(f"{rel}: missing anchor #{fragment} in {target.relative_to(ROOT)}")

    if errors:
        print(f"Site checks failed with {len(errors)} issue(s):")
        for error in errors:
            print(f" - {error}")
        return 1

    indexable_count = sum(
        "noindex" not in " ".join(parser.robots)
        for parser in parsed_pages.values()
    )
    print(
        f"Site checks passed: {len(parsed_pages)} HTML files, "
        f"{indexable_count} indexable pages, {len(sitemap_paths)} sitemap URLs. "
        f"{len(seen_pixels)} unique, decoded JPEG social previews. Metadata, canonicals, JSON-LD, sitemap mirrors and local links are consistent."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
