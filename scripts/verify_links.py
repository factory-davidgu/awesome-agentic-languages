#!/usr/bin/env python3
"""Zero-dependency link, anchor, and deduplication verifier for awesome-agentic-languages."""

from __future__ import annotations

import argparse
import concurrent.futures
import http.client
import re
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
LIST_FIRST_LINK_RE = re.compile(r"^\s*[-*]\s+\[([^\]]+)\]\((https?://[^)\s]+)\)")

# Hosts that routinely return 403/429/999 to automated HTTP clients despite valid pages
RATE_LIMITED_HOSTS = {
    "dl.acm.org",
    "www.sciencedirect.com",
    "onlinelibrary.wiley.com",
    "link.springer.com",
    "adamtornhill.substack.com",
    "news.ycombinator.com",
    "x.com",
    "twitter.com",
    "cacm.acm.org",
    "blog.sigplan.org",
}

USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)


def github_slug(heading_text: str) -> str:
    """Compute GitHub-flavored Markdown heading anchor slug."""
    # Strip inline markdown links [label](url) -> label
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", heading_text)
    # Strip inline code backticks, bold/italic markers, escaped chars
    text = text.replace("`", "").replace("*", "").replace("\\", "")
    # Remove HTML tags if any
    text = re.sub(r"<[^>]+>", "", text)
    text = text.strip().lower()
    out: List[str] = []
    for ch in text:
        if ch.isalnum() or ch in (" ", "-", "_"):
            out.append(ch)
    slug = "".join(out).replace(" ", "-")
    return slug


def extract_anchors(md_path: Path) -> Set[str]:
    """Extract all GitHub-style heading anchors from a Markdown file."""
    anchors: Set[str] = set()
    counts: Dict[str, int] = {}
    in_fence = False
    for line in md_path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING_RE.match(line)
        if not m:
            continue
        base = github_slug(m.group(2))
        if not base:
            continue
        if base in counts:
            counts[base] += 1
            anchors.add(f"{base}-{counts[base]}")
        else:
            counts[base] = 0
            anchors.add(base)
    return anchors


def extract_links(md_path: Path) -> List[Tuple[int, str, str]]:
    """Return list of (line_no, label, target) for all non-image Markdown links."""
    links: List[Tuple[int, str, str]] = []
    in_fence = False
    for idx, line in enumerate(md_path.read_text(encoding="utf-8").splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        # Remove inline code spans so examples in backticks aren't parsed as links
        cleaned = re.sub(r"`[^`]*`", "", line)
        for m in LINK_RE.finditer(cleaned):
            links.append((idx, m.group(1), m.group(2)))
    return links


def normalize_url(url: str) -> str:
    parsed = urllib.parse.urlsplit(url)
    scheme = parsed.scheme.lower()
    netloc = parsed.netloc.lower()
    path = parsed.path.rstrip("/") or "/"
    return urllib.parse.urlunsplit((scheme, netloc, path, parsed.query, ""))


def check_readme_duplicates(readme_path: Path) -> List[Tuple[str, List[Tuple[int, str]]]]:
    """Detect duplicate primary external URLs across list items in README.md."""
    seen: Dict[str, List[Tuple[int, str]]] = {}
    in_fence = False
    for idx, line in enumerate(readme_path.read_text(encoding="utf-8").splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = LIST_FIRST_LINK_RE.match(line)
        if not m:
            continue
        label, url = m.group(1), m.group(2)
        norm = normalize_url(url)
        seen.setdefault(norm, []).append((idx, label))
    return [(u, hits) for u, hits in seen.items() if len(hits) > 1]


def check_external_url(url: str, timeout: float = 15.0) -> Tuple[str, str, Optional[int], str]:
    """Check one HTTP/HTTPS URL. Returns (url, status_kind, http_code, detail).
    status_kind is one of: ok, rate_limited, broken, error
    """
    host = urllib.parse.urlsplit(url).netloc.lower()
    ctx = ssl.create_default_context()
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    }

    last_code: Optional[int] = None
    last_err = ""

    # Try HEAD first for speed, then GET on 403/405/400/501 or connection error
    methods = ["HEAD", "GET"] if host not in RATE_LIMITED_HOSTS else ["GET"]
    for attempt in range(2):
        for method in methods:
            req = urllib.request.Request(url, headers=headers, method=method)
            try:
                with urllib.request.urlopen(req, timeout=timeout, context=ctx) as resp:
                    code = getattr(resp, "status", 200)
                    if 200 <= code < 400:
                        return (url, "ok", code, "OK")
                    last_code = code
                    last_err = f"HTTP {code}"
            except urllib.error.HTTPError as e:
                last_code = e.code
                last_err = f"HTTP {e.code}"
                if e.code in (400, 403, 405, 501) and method == "HEAD":
                    continue
                if e.code == 404:
                    return (url, "broken", 404, "HTTP 404 Not Found")
                if e.code in (401, 403, 429, 999) and host in RATE_LIMITED_HOSTS:
                    return (url, "rate_limited", e.code, f"HTTP {e.code} (rate-limited/bot-protected host)")
                if e.code == 429:
                    time.sleep(1.5 * (attempt + 1))
                    break
                if e.code in (403, 406):
                    return (url, "rate_limited", e.code, f"HTTP {e.code} (bot-protected)")
                if e.code >= 500:
                    time.sleep(1.0)
                    break
                return (url, "broken", e.code, f"HTTP {e.code}")
            except (urllib.error.URLError, http.client.HTTPException, TimeoutError, OSError) as e:
                last_err = str(e)
                if method == "HEAD":
                    continue
                time.sleep(0.5)
                break

    if last_code in (403, 429, 999) or (host in RATE_LIMITED_HOSTS and "Remote end closed connection" in last_err):
        return (url, "rate_limited", last_code, f"{last_err} (rate-limited/WAF-protected)")
    return (url, "error", last_code, last_err or "Unknown error")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify Markdown links, anchors, and duplicates.")
    parser.add_argument("--root", default=".", help="Repository root directory")
    parser.add_argument("--offline", action="store_true", help="Skip live HTTP checks")
    parser.add_argument("--workers", type=int, default=16, help="Concurrent HTTP workers")
    parser.add_argument("--timeout", type=float, default=15.0, help="HTTP timeout seconds")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    md_files: List[Path] = []
    for name in ("README.md", "CONTRIBUTING.md"):
        p = root / name
        if p.exists():
            md_files.append(p)
    docs_dir = root / "docs"
    if docs_dir.is_dir():
        md_files.extend(sorted(docs_dir.glob("*.md")))

    anchor_cache: Dict[Path, Set[str]] = {p: extract_anchors(p) for p in md_files}
    internal_errors: List[str] = []
    external_urls: Dict[str, List[Tuple[str, int]]] = {}
    total_links = 0

    for md_path in md_files:
        rel = md_path.relative_to(root)
        for line_no, _label, target in extract_links(md_path):
            total_links += 1
            if target.startswith(("mailto:", "javascript:")):
                continue
            if target.startswith(("http://", "https://")):
                external_urls.setdefault(target, []).append((str(rel), line_no))
                continue

            # Internal file or anchor link
            if target.startswith("#"):
                anchor = target[1:]
                if anchor not in anchor_cache[md_path]:
                    internal_errors.append(f"{rel}:{line_no} -> missing local anchor #{anchor}")
                continue

            parts = target.split("#", 1)
            file_part = urllib.parse.unquote(parts[0])
            anchor_part = parts[1] if len(parts) > 1 else None
            resolved = (md_path.parent / file_part).resolve()
            if not resolved.exists():
                internal_errors.append(f"{rel}:{line_no} -> missing file {target}")
                continue
            if anchor_part is not None:
                if resolved not in anchor_cache and resolved.suffix.lower() == ".md":
                    anchor_cache[resolved] = extract_anchors(resolved)
                if resolved in anchor_cache and anchor_part not in anchor_cache[resolved]:
                    internal_errors.append(
                        f"{rel}:{line_no} -> missing anchor #{anchor_part} in {file_part}"
                    )

    readme_path = root / "README.md"
    duplicates = check_readme_duplicates(readme_path) if readme_path.exists() else []

    print(f"Scanned {len(md_files)} Markdown files ({total_links} links, {len(external_urls)} unique external URLs).")
    print(f"Internal link/anchor errors: {len(internal_errors)}")
    for err in internal_errors:
        print(f"  [INTERNAL] {err}")

    print(f"Duplicate primary URLs in README.md: {len(duplicates)}")
    for norm_url, hits in duplicates:
        where = ", ".join(f"L{ln} ({lbl})" for ln, lbl in hits)
        print(f"  [DUP] {norm_url} -> {where}")

    broken: List[Tuple[str, Optional[int], str]] = []
    rate_limited: List[Tuple[str, Optional[int], str]] = []
    errors: List[Tuple[str, Optional[int], str]] = []
    ok_count = 0

    if not args.offline and external_urls:
        print(f"\nChecking {len(external_urls)} unique external URLs with {args.workers} workers...")
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            futs = {
                pool.submit(check_external_url, url, args.timeout): url
                for url in sorted(external_urls.keys())
            }
            for fut in concurrent.futures.as_completed(futs):
                url, kind, code, detail = fut.result()
                if kind == "ok":
                    ok_count += 1
                elif kind == "rate_limited":
                    rate_limited.append((url, code, detail))
                elif kind == "broken":
                    broken.append((url, code, detail))
                else:
                    errors.append((url, code, detail))

        print(f"External HTTP results: {ok_count} OK, {len(rate_limited)} rate-limited/bot-protected, "
              f"{len(broken)} broken (4xx), {len(errors)} network/timeout errors.")
        if rate_limited:
            print("\nRate-limited / bot-protected hosts (verify manually if needed):")
            for url, code, detail in sorted(rate_limited):
                locs = ", ".join(f"{f}:{ln}" for f, ln in external_urls[url][:3])
                print(f"  [WARN {code}] {url} ({detail}) @ {locs}")
        if broken:
            print("\nBroken URLs:")
            for url, code, detail in sorted(broken):
                locs = ", ".join(f"{f}:{ln}" for f, ln in external_urls[url][:3])
                print(f"  [BROKEN {code}] {url} ({detail}) @ {locs}")
        if errors:
            print("\nNetwork / other errors:")
            for url, code, detail in sorted(errors):
                locs = ", ".join(f"{f}:{ln}" for f, ln in external_urls[url][:3])
                print(f"  [ERROR] {url} ({detail}) @ {locs}")

    if internal_errors or duplicates or broken or errors:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
