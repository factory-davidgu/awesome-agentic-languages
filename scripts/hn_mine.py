#!/usr/bin/env python3
"""Mine Hacker News for catalog coverage and for projects, papers and essays mentioned in comments.

Modes:
  - Default (report-only; nothing in the repo is modified):
  1. Find HN stories for every catalog.json entry (by repo URL, homepage/url, and distinctive name),
     plus optional stories for papers.json arXiv works, plus topic searches.
  2. Fetch comment trees for matched stories and the busiest topic stories.
  3. Extract GitHub/GitLab/Codeberg/sr.ht repos, arXiv ids, other links and named projects from comments.
  4. Diff against catalog.json, papers.json and data/discovery/seen.json and print candidates as JSON.

Uses the public HN Algolia API (https://hn.algolia.com/api). Responses are cached on disk so
re-running within --cache-ttl hours costs no requests. Python 3.8+ standard library only.

Usage:
  python3 scripts/hn_mine.py [repo_root] [--out-dir DIR] [--verify-github] [--report-summary]
  python3 scripts/hn_mine.py [repo_root] --refresh-hn [--skip-papers]
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple

ALGOLIA = "https://hn.algolia.com/api/v1"
UA = "awesome-agentic-languages-hn-mine/1.0 (+https://github.com)"

TOPIC_QUERIES = [
    "language for agents", "programming language for agents", "language for AI agents",
    "language for coding agents", "programming language for LLMs", "LLM programming language",
    "language designed for LLMs", "language designed for AI", "AI-native language",
    "AI-native programming language", "agent-native language", "AI-first language",
    "token efficient language", "token efficiency programming language", "language that LLMs write",
    "best language for LLMs", "best programming language for AI", "language for AI-generated code",
    "formal verification LLM", "verified code LLM", "LLM proofs Lean", "vericoding", "Dafny LLM",
    "effect system agents", "capabilities agents language", "sandboxed language agents",
    "code mode", "prompt injection language", "information flow control LLM",
    "DSL for LLM", "DSL for agents", "agent workflow language", "prompt programming language",
    "prompt language", "structured generation", "constrained decoding", "grammar constrained LLM",
    "typed LLM", "LLM as compiler", "natural language programming LLM", "spec driven development language",
    "new programming language AI", "will LLMs kill new programming languages", "programming languages after AI",
    "vibe coded language", "language written by Claude",
]

# Title must look like it is about languages AND about AI for a topic story to be kept.
PL_RX = re.compile(r"\b(lang(uage)?s?|DSLs?|compil\w*|syntax|grammars?|type[sd]?|typing|programming|"
                   r"verif\w*|proofs?|prov\w+|effects?|capabilit\w+|code mode|decoding|interpreter|"
                   r"runtime|semantics|lean|dafny|coq|haskell|rust|ocaml|lisp|python|typescript)\b", re.I)
AI_RX = re.compile(r"\b(LLMs?|AI|agents?|agentic|GPT\w*|Claude|Copilot|Codex|Cursor|models?|"
                   r"vibe|prompts?|generative|ML|machine learning|chatgpt|gemini)\b", re.I)

GENERIC_HOSTS = {
    "github.com", "gitlab.com", "codeberg.org", "arxiv.org", "medium.com", "dev.to", "substack.com",
    "docs.google.com", "youtube.com", "www.youtube.com", "twitter.com", "x.com", "npmjs.com",
    "www.npmjs.com", "pypi.org", "crates.io", "huggingface.co", "openreview.net", "dl.acm.org",
    "news.ycombinator.com", "en.wikipedia.org", "web.archive.org", "gist.github.com",
}
SKIP_LINK_HOSTS = GENERIC_HOSTS | {
    "news.ycombinator.com", "hn.algolia.com", "en.wikipedia.org", "web.archive.org", "archive.ph",
    "archive.org", "youtu.be", "imgur.com", "i.imgur.com", "google.com", "www.google.com",
    "reddit.com", "www.reddit.com", "old.reddit.com", "stackoverflow.com", "chatgpt.com", "claude.ai",
    "openai.com", "www.anthropic.com", "anthropic.com", "bsky.app", "linkedin.com", "www.linkedin.com",
    "raw.githubusercontent.com", "user-images.githubusercontent.com", "docs.rs", "pkg.go.dev",
}
MAINSTREAM = {w.lower() for w in """
Python Rust Go Golang Java JavaScript TypeScript C C++ C# Ruby PHP Perl Swift Kotlin Scala Haskell OCaml F#
Elixir Erlang Clojure Lisp Scheme Racket Julia R Lua Zig Nim Dart Crystal Fortran COBOL Pascal Ada Prolog
Smalltalk Elm PureScript Idris Agda Coq Rocq Lean Isabelle Dafny TLA SQL Bash Shell PowerShell Assembly
WebAssembly Wasm Forth APL J K Mojo Gleam Odin Hare Carbon V D Groovy Objective-C MATLAB Excel YAML JSON
TOML XML HTML CSS Markdown English LLVM GCC Node Deno Bun React Vue Svelte Angular Django Rails Spring
""".split()}
STOPWORDS = {w.lower() for w in """
The This That These Those It Its I We You They He She A An And Or But If Then So Also Just Only Even Not
No Yes Some Any All Most Many Much More Less Other Another Something Anything Everything Nothing What Which
Who Why How When Where There Here My Your Our Their His Her One Two Three First Second New Old Good Bad
Great Nice Cool Interesting Really Very Maybe Perhaps Actually Basically Honestly Edit Update Note PS LLM
LLMs AI AGI ML GPT ChatGPT Claude Gemini Copilot Cursor Codex OpenAI Anthropic Google Microsoft Apple Meta
Amazon Facebook Twitter GitHub HN Show Ask Launch Lang Language Languages DSL DSLs API APIs CLI IDE VS Code
VSCode Emacs Vim Unix Linux Windows Mac MacOS iOS Android Docker Kubernetes AWS GPU CPU Agent Agents Model
Models Rust's Python's Lisp's Haskell's Smalltalk's Prolog's Them Well Sure Thanks Thank Hmm Yeah Ok Okay
Every Each Natural Large Small Programming Turing-complete Turing JVM CLR OOP FP JSX BrainFuck Brainfuck
esolang esolangs proglang proglangs conlang Lojban Esperanto Domain Functional Logic Typed Static Dynamic
Lisps MLs Rust-like Python-like Something Someone People Software Code Coding Computer Computers Human
Humans Unicode ASCII English-like Spanish Chinese Japanese French German Russian
""".split()}

NAME_TRIGGER_RX = re.compile(
    r"\b(?:have you (?:seen|looked at|tried|heard of|considered)|check(?:ed)? out|similar to|reminds me of|"
    r"see also|look(?:ing)? (?:at|into)|compared? (?:to|with)|inspired by|alternatives? (?:like|such as)|"
    r"something like|projects? like|languages? like|tools? like|such as|called|there's|there is|"
    r"i built|we built|i made|i wrote|my (?:project|language)|our (?:project|language))\s+"
    r"([A-Z][\w\.\+#\-]{1,30}(?:[ \-][A-Z][\w\-]{1,20})?)")
NAME_SUFFIX_RX = re.compile(r"\b([A-Z][\w\-]{2,30})\s+(?:lang(?:uage)?|DSL|programming language)\b")
LANGWORD_RX = re.compile(r"\b([A-Za-z][a-z0-9]{2,20}lang)\b")

REPO_RX = re.compile(r"(?:https?://)?(?:www\.)?(github\.com|gitlab\.com|codeberg\.org|git\.sr\.ht)/"
                     r"(~?[A-Za-z0-9_.\-]+)/([A-Za-z0-9_.\-]+)", re.I)
ARXIV_RX = re.compile(r"arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})(?:v\d+)?", re.I)
URL_RX = re.compile(r"https?://[^\s<>\"')\]]+", re.I)
REPO_PATH_STOP = {"features", "topics", "orgs", "sponsors", "marketplace", "about", "pricing", "settings",
                  "login", "explore", "collections", "trending", "apps", "site", "search", "issues", "pulls"}


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


class Http:
    def __init__(self, cache_dir: Path, ttl_hours: float, delay: float, use_cache: bool = True):
        self.cache_dir = cache_dir
        self.ttl = ttl_hours * 3600
        self.delay = delay
        self.use_cache = use_cache
        self.lock = threading.Lock()
        self.last = 0.0
        self.requests = 0
        self.cache_hits = 0
        cache_dir.mkdir(parents=True, exist_ok=True)

    def _path(self, url: str) -> Path:
        return self.cache_dir / (hashlib.sha1(url.encode()).hexdigest() + ".json")

    def get_json(self, url: str, headers: Optional[Dict[str, str]] = None) -> Optional[Any]:
        p = self._path(url)
        if self.use_cache and p.exists() and time.time() - p.stat().st_mtime < self.ttl:
            try:
                self.cache_hits += 1
                return json.loads(p.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                pass
        for attempt in range(4):
            with self.lock:
                wait = self.last + self.delay - time.time()
                if wait > 0:
                    time.sleep(wait)
                self.last = time.time()
                self.requests += 1
            req = urllib.request.Request(url, headers={"User-Agent": UA, **(headers or {})})
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    data = json.loads(resp.read().decode("utf-8"))
                tmp = p.with_suffix(".tmp")
                tmp.write_text(json.dumps(data), encoding="utf-8")
                tmp.replace(p)
                return data
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    return None
                if e.code in (403, 429, 500, 502, 503) and attempt < 3:
                    time.sleep(min(60, 5 * 2 ** attempt))
                    continue
                log(f"[WARN] HTTP {e.code} for {url}")
                return None
            except (urllib.error.URLError, TimeoutError, OSError, ValueError) as e:
                if attempt < 3:
                    time.sleep(2 * (attempt + 1))
                    continue
                log(f"[WARN] {e} for {url}")
                return None
        return None


def algolia_search(http: Http, query: str, restrict: Optional[str] = None, since_ts: Optional[int] = None,
                   hits: int = 50, page: int = 0, tags: str = "story") -> List[Dict[str, Any]]:
    params = {"query": query, "tags": tags, "hitsPerPage": str(hits), "page": str(page)}
    if restrict:
        params["restrictSearchableAttributes"] = restrict
    if since_ts:
        params["numericFilters"] = f"created_at_i>{since_ts}"
    data = http.get_json(f"{ALGOLIA}/search?{urllib.parse.urlencode(params)}")
    return list((data or {}).get("hits", []))


def story_record(h: Dict[str, Any], how: str) -> Dict[str, Any]:
    return {
        "id": int(h["objectID"]), "title": h.get("title") or "", "url": h.get("url"),
        "points": h.get("points") or 0, "num_comments": h.get("num_comments") or 0,
        "created_at": h.get("created_at"), "matched_by": how,
    }


def norm_url(u: Optional[str]) -> str:
    if not u:
        return ""
    u = u.strip().lower()
    u = re.sub(r"^https?://", "", u)
    u = re.sub(r"^www\.", "", u)
    u = u.split("#")[0].split("?")[0]
    return u.rstrip("/")


def host_of(u: str) -> str:
    return norm_url(u).split("/")[0]


def name_variants(name: str) -> List[str]:
    out = []
    base = re.sub(r"\s*\(.*?\)\s*", " ", name).strip()
    for part in [base] + re.findall(r"\(([^)]+)\)", name):
        for piece in re.split(r"\s*(?:/|&|\+| and )\s*", part):
            piece = piece.strip(" .,-")
            if piece:
                out.append(piece)
    return list(dict.fromkeys(out))


def distinctive(name: str) -> bool:
    n = name.strip()
    if len(n) < 3 or n.lower() in STOPWORDS or n.lower() in MAINSTREAM:
        return False
    return True


LANG_TITLE_RX = re.compile(r"\b(lang(uage)?s?|DSLs?|compil\w*|programming|syntax|grammars?|interpreter|calculus|"
                           r"type[- ]?(system|checker|safe|d)|effects?|verif\w+|proofs?|prompt(ing)? language|"
                           r"query language|spec(ification)? language)\b", re.I)


def title_names_project(title: str, name: str) -> bool:
    t = re.sub(r"^(Show|Launch|Ask) HN:\s*", "", title, flags=re.I)
    esc = re.escape(name)
    lead = re.match(rf"^{esc}(?:\s*\d[\w.]*)?\s*(?:[:\u2013\u2014\-,(|]|is\b|–)", t, re.I)
    if not lead and not re.search(rf"\b(?:introducing|announcing|meet)\s+{esc}\b", t, re.I):
        return False
    return bool(LANG_TITLE_RX.search(t))


def load_covered(root: Path) -> Dict[str, Any]:
    cat = json.loads((root / "data/catalog.json").read_text(encoding="utf-8"))["entries"]
    papers = json.loads((root / "data/papers.json").read_text(encoding="utf-8"))["entries"]
    seen_doc = json.loads((root / "data/discovery/seen.json").read_text(encoding="utf-8"))
    repos: Set[str] = set()
    urls: Set[str] = set()
    hosts: Set[str] = set()
    names: Set[str] = set()
    for e in cat:
        if e.get("repo"):
            repos.add(e["repo"].lower())
        for k in ("url", "homepage", "docs"):
            u = e.get(k)
            if u:
                urls.add(norm_url(u))
                m = REPO_RX.search(u)
                if m:
                    repos.add(re.sub(r"\.git$", "", f"{m.group(2)}/{m.group(3)}".lower()))
                elif host_of(u) not in GENERIC_HOSTS:
                    hosts.add(host_of(u))
        for v in name_variants(e["name"]):
            names.add(v.lower())
        names.add(e["id"].lower())
    seen: Set[str] = set()
    for bucket in ("excluded", "longtail"):
        seen |= {s.lower() for s in seen_doc.get(bucket, []) if isinstance(s, str)}
    arxiv_ids = {p["arxiv_id"] for p in papers if p.get("arxiv_id")}
    paper_urls = {norm_url(p.get("url")) for p in papers if p.get("url")}
    return {"catalog": cat, "papers": papers, "repos": repos, "urls": urls, "hosts": hosts,
            "names": names, "seen": seen, "arxiv": arxiv_ids, "paper_urls": paper_urls}


def find_entry_stories(http: Http, e: Dict[str, Any], ambiguous: Set[str],
                       rejected: Set[int]) -> List[Dict[str, Any]]:
    found: Dict[int, Dict[str, Any]] = {}
    targets: List[Tuple[str, str]] = []  # (normalized url prefix, label)
    repo_root = f"github.com/{e['repo'].lower()}" if e.get("repo") else None
    entry_url = norm_url(e.get("url"))
    # An entry that is a feature inside a larger repo (e.g. GBNF in llama.cpp) must not inherit every
    # story about the host repo, so it is matched on its own sub-path only.
    if repo_root and entry_url.startswith(repo_root + "/"):
        targets.append((entry_url, "url"))
    elif repo_root:
        targets.append((repo_root, "repo"))
    for k in ("url", "homepage"):
        u = norm_url(e.get(k))
        if not u or u.startswith("github.com/") and e.get("repo"):
            continue
        host = u.split("/")[0]
        if host in GENERIC_HOSTS and "/" not in u:
            continue
        if host in GENERIC_HOSTS and host != "github.com" and u.count("/") < 1:
            continue
        targets.append((u, k))
    for prefix, label in dict.fromkeys(targets):
        q = prefix.replace("/", " ").replace(".", " ")
        for h in algolia_search(http, q, restrict="url"):
            su = norm_url(h.get("url"))
            host = prefix.split("/")[0]
            ok = su == prefix or su.startswith(prefix + "/") or su.startswith(prefix + ".git")
            if not ok and "/" not in prefix:
                ok = su.split("/")[0] in (host, "www." + host) or su.split("/")[0].endswith("." + host)
            if ok:
                found.setdefault(int(h["objectID"]), story_record(h, label))
    for v in name_variants(e["name"]):
        # Names shared by several catalog entries cannot be attributed from a title alone.
        if not distinctive(v) or v.lower() in ambiguous:
            continue
        for h in algolia_search(http, v, restrict="title"):
            sid = int(h["objectID"])
            if sid in found:
                continue
            if not title_names_project(h.get("title") or "", v):
                continue
            # A name hit that links to some other repo, or predates the project, is a different project.
            rm = REPO_RX.search(h.get("url") or "")
            if rm and f"{rm.group(2)}/{rm.group(3)}".lower() != (e.get("repo") or "").lower():
                continue
            year = e.get("year")
            if isinstance(year, int) and (h.get("created_at") or "9999")[:4] < str(year - 1):
                continue
            found[sid] = story_record(h, "name")
    return sorted((s for s in found.values() if s["id"] not in rejected), key=lambda s: -s["points"])


def find_paper_stories(http: Http, p: Dict[str, Any]) -> List[Dict[str, Any]]:
    found: Dict[int, Dict[str, Any]] = {}
    aid = p.get("arxiv_id")
    if aid:
        for h in algolia_search(http, aid, restrict="url"):
            if aid in (h.get("url") or ""):
                found.setdefault(int(h["objectID"]), story_record(h, "arxiv"))
    elif p.get("url") and host_of(p["url"]) not in GENERIC_HOSTS:
        pre = norm_url(p["url"])
        for h in algolia_search(http, pre.replace("/", " ").replace(".", " "), restrict="url"):
            if norm_url(h.get("url")).startswith(pre):
                found.setdefault(int(h["objectID"]), story_record(h, "url"))
    return sorted(found.values(), key=lambda s: (-s["points"], -s["num_comments"], s["id"]))


def topic_stories(http: Http, since_ts: int, pages: int) -> List[Dict[str, Any]]:
    found: Dict[int, Dict[str, Any]] = {}
    for q in TOPIC_QUERIES:
        for page in range(pages):
            hits = algolia_search(http, q, since_ts=since_ts, hits=100, page=page)
            for h in hits:
                t = h.get("title") or ""
                if PL_RX.search(t) and AI_RX.search(t):
                    rec = found.setdefault(int(h["objectID"]), {**story_record(h, "topic"), "queries": []})
                    rec["queries"].append(q)
            if len(hits) < 100:
                break
    return sorted(found.values(), key=lambda s: -s["num_comments"])


def strip_html(s: str) -> str:
    s = re.sub(r"<a [^>]*href=\"([^\"]+)\"[^>]*>.*?</a>", lambda m: " " + html.unescape(m.group(1)) + " ", s or "")
    s = re.sub(r"<p>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s)


def walk(item: Dict[str, Any]) -> Iterable[Dict[str, Any]]:
    stack = list(item.get("children") or [])
    while stack:
        c = stack.pop()
        if c.get("type") == "comment" and c.get("text"):
            yield c
        stack.extend(c.get("children") or [])


def quote_around(text: str, start: int, end: int, width: int = 110) -> str:
    a = max(0, start - width)
    b = min(len(text), end + width)
    q = re.sub(r"\s+", " ", text[a:b]).strip()
    return ("…" if a > 0 else "") + q + ("…" if b < len(text) else "")


def extract(story_id: int, c: Dict[str, Any]) -> Dict[str, List[Tuple[str, str]]]:
    text = strip_html(c.get("text") or "")
    out: Dict[str, List[Tuple[str, str]]] = {"repo": [], "arxiv": [], "link": [], "name": []}
    for m in REPO_RX.finditer(text):
        owner, repo = m.group(2), re.sub(r"\.git$", "", m.group(3)).rstrip(".")
        if owner.lower() in REPO_PATH_STOP or not repo:
            continue
        out["repo"].append((f"{m.group(1).lower()}/{owner}/{repo}", quote_around(text, m.start(), m.end())))
    for m in ARXIV_RX.finditer(text):
        out["arxiv"].append((m.group(1), quote_around(text, m.start(), m.end())))
    for m in URL_RX.finditer(text):
        u = m.group(0).rstrip(".,;:")
        h = host_of(u)
        if h in SKIP_LINK_HOSTS or REPO_RX.search(u) or ARXIV_RX.search(u):
            continue
        out["link"].append((norm_url(u), quote_around(text, m.start(), m.end())))
    for rx in (NAME_TRIGGER_RX, NAME_SUFFIX_RX, LANGWORD_RX):
        for m in rx.finditer(text):
            n = m.group(1).strip(" .,-")
            first = n.split()[0].lower().rstrip("'s")
            if first in STOPWORDS or n.lower() in MAINSTREAM or first in MAINSTREAM or len(n) < 3:
                continue
            if n.lower() in ("golang", "erlang", "clang", "slang"):
                continue
            out["name"].append((n, quote_around(text, m.start(), m.end())))
    return out


def gh_token() -> Optional[str]:
    t = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if t:
        return t.strip()
    try:
        p = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=10)
        return p.stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None



def build_hn_summary(stories: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    if not stories:
        return None
    cleaned = [
        {
            "id": int(s["id"]),
            "title": str(s.get("title") or ""),
            "url": s.get("url"),
            "points": int(s.get("points") or 0),
            "num_comments": int(s.get("num_comments") or 0),
            "created_at": s.get("created_at"),
        }
        for s in stories
    ]
    cleaned.sort(key=lambda s: (-s["points"], -s["num_comments"], s["id"]))
    return {
        "story_count": len(cleaned),
        "max_points": max(s["points"] for s in cleaned),
        "total_comments": sum(s["num_comments"] for s in cleaned),
        "stories": cleaned,
    }


def refresh_hn_files(
    repo_root: Path,
    catalog_posts: Dict[str, List[Dict[str, Any]]],
    paper_posts: Dict[str, List[Dict[str, Any]]],
    include_papers: bool = True,
) -> Tuple[int, int]:
    cat_path = repo_root / "data/catalog.json"
    cat_doc = json.loads(cat_path.read_text(encoding="utf-8"))
    cat_matched = 0
    for e in cat_doc.get("entries", []):
        hn_obj = build_hn_summary(catalog_posts.get(e["id"], []))
        if hn_obj is not None:
            e["hn"] = hn_obj
            cat_matched += 1
        else:
            e.pop("hn", None)
    cat_path.write_text(json.dumps(cat_doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    pap_matched = 0
    if include_papers:
        pap_path = repo_root / "data/papers.json"
        pap_doc = json.loads(pap_path.read_text(encoding="utf-8"))
        for p in pap_doc.get("entries", []):
            hn_obj = build_hn_summary(paper_posts.get(p["id"], []))
            if hn_obj is not None:
                p["hn"] = hn_obj
                pap_matched += 1
            else:
                p.pop("hn", None)
        pap_path.write_text(json.dumps(pap_doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return cat_matched, pap_matched


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("repo_root", type=Path, nargs="?", default=Path("."), help="Repository root directory (default: .)")
    ap.add_argument("--out-dir", type=Path, help="write hn-catalog-posts.json, hn-topic-stories.json, hn-raw-candidates.json here")
    ap.add_argument("--cache-dir", type=Path, default=Path(os.environ.get("XDG_CACHE_HOME", Path.home() / ".cache")) / "hn_mine")
    ap.add_argument("--cache-ttl", type=float, default=20.0, help="hours before cached API responses are refetched")
    ap.add_argument("--no-cache", action="store_true")
    ap.add_argument("--since", default="2023-01-01", help="topic search start date (YYYY-MM-DD)")
    ap.add_argument("--topic-pages", type=int, default=2)
    ap.add_argument("--max-topic-threads", type=int, default=150)
    ap.add_argument("--min-topic-comments", type=int, default=5)
    ap.add_argument("--skip-papers", action="store_true", help="do not look up HN stories for papers.json works")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--delay", type=float, default=0.12, help="minimum seconds between API requests")
    ap.add_argument("--min-name-threads", type=int, default=2, help="named (unlinked) mentions need this many threads")
    ap.add_argument("--verify-github", action="store_true", help="fetch stars/dates/license for new repo candidates")
    ap.add_argument("--overrides", type=Path, help="JSON {\"reject\": {entry_id: [story ids]}, \"reject_all\": [story ids]}; "
                    "defaults to <repo_root>/data/discovery/hn_overrides.json when present")
    ap.add_argument("--refresh-hn", action="store_true", help="refresh per-entry hn objects in data/catalog.json and data/papers.json and exit")
    ap.add_argument("--report-summary", action="store_true", help="print a concise human-readable report instead of full JSON to stdout")
    ap.add_argument("--limit", type=int, default=20, help="max candidate items per section in --report-summary output")
    args = ap.parse_args()

    cov = load_covered(args.repo_root)
    ov_path = args.overrides or args.repo_root / "data/discovery/hn_overrides.json"
    overrides = json.loads(ov_path.read_text(encoding="utf-8")) if ov_path.exists() else {}
    reject_all = {int(i) for i in overrides.get("reject_all", [])}
    reject_by_entry = {k: {int(i) for i in v} | reject_all for k, v in overrides.get("reject", {}).items()}
    variant_counts: Dict[str, int] = {}
    for e in cov["catalog"]:
        for v in {x.lower() for x in name_variants(e["name"])}:
            variant_counts[v] = variant_counts.get(v, 0) + 1
    ambiguous = {v for v, n in variant_counts.items() if n > 1}
    http = Http(args.cache_dir, args.cache_ttl, args.delay, not args.no_cache)
    since_ts = int(datetime.strptime(args.since, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp())

    log(f"[1/4] catalog stories for {len(cov['catalog'])} entries")
    with ThreadPoolExecutor(args.workers) as ex:
        entry_hits = list(ex.map(lambda e: find_entry_stories(
            http, e, ambiguous, reject_by_entry.get(e["id"], reject_all)), cov["catalog"]))
    catalog_posts = {e["id"]: hits for e, hits in zip(cov["catalog"], entry_hits)}
    paper_posts: Dict[str, List[Dict[str, Any]]] = {}
    if not args.skip_papers:
        log(f"      paper stories for {len(cov['papers'])} works")
        with ThreadPoolExecutor(args.workers) as ex:
            ph = list(ex.map(lambda p: find_paper_stories(http, p), cov["papers"]))
        paper_posts = {p["id"]: h for p, h in zip(cov["papers"], ph) if h}
    if args.refresh_hn:
        cat_matched, pap_matched = refresh_hn_files(
            args.repo_root, catalog_posts, paper_posts, include_papers=not args.skip_papers
        )
        print(
            f"Refreshed HN data: {cat_matched}/{len(cov['catalog'])} catalog entries, "
            f"{pap_matched}/{len(cov['papers'])} papers/essays "
            f"(HTTP requests: {http.requests}, cache hits: {http.cache_hits})."
        )
        return 0
    log(f"[2/4] topic searches ({len(TOPIC_QUERIES)} queries since {args.since})")
    topics = topic_stories(http, since_ts, args.topic_pages)

    threads: Dict[int, Dict[str, Any]] = {}
    for eid, hits in catalog_posts.items():
        for s in hits:
            if s["num_comments"] > 0:
                threads.setdefault(s["id"], {**s, "sources": []})["sources"].append(f"catalog:{eid}")
    for pid, hits in paper_posts.items():
        for s in hits:
            if s["num_comments"] > 0:
                threads.setdefault(s["id"], {**s, "sources": []})["sources"].append(f"paper:{pid}")
    for s in [t for t in topics if t["num_comments"] >= args.min_topic_comments][: args.max_topic_threads]:
        threads.setdefault(s["id"], {**s, "sources": []})["sources"].append("topic")

    log(f"[3/4] fetching {len(threads)} comment trees")
    with ThreadPoolExecutor(args.workers) as ex:
        items = dict(zip(threads, ex.map(lambda i: http.get_json(f"{ALGOLIA}/items/{i}"), threads)))

    agg: Dict[str, Dict[str, Dict[str, Any]]] = {"repo": {}, "arxiv": {}, "link": {}, "name": {}}
    n_comments = 0
    for sid, item in items.items():
        if not item:
            continue
        for c in walk(item):
            n_comments += 1
            for kind, pairs in extract(sid, c).items():
                for key, quote in pairs:
                    k = key.lower() if kind != "arxiv" else key
                    rec = agg[kind].setdefault(k, {"key": key, "threads": set(), "mentions": []})
                    if (sid, c["id"]) in {(m["story_id"], m["comment_id"]) for m in rec["mentions"]}:
                        continue
                    rec["threads"].add(sid)
                    rec["mentions"].append({"story_id": sid, "comment_id": c["id"], "quote": quote[:300]})

    log("[4/4] diffing against catalog.json, papers.json and seen.json")

    def covered_repo(k: str) -> bool:
        slug = k.split("/", 1)[1]
        return slug in cov["repos"] or slug in cov["seen"]

    def pack(rec: Dict[str, Any]) -> Dict[str, Any]:
        return {"key": rec["key"], "thread_count": len(rec["threads"]), "mention_count": len(rec["mentions"]),
                "mentions": rec["mentions"][:12]}

    repos = [pack(r) for k, r in agg["repo"].items() if not covered_repo(k)]
    arxiv = [pack(r) for k, r in agg["arxiv"].items() if k not in cov["arxiv"]]
    links = [pack(r) for k, r in agg["link"].items()
             if k not in cov["urls"] and k not in cov["paper_urls"] and host_of(k) not in cov["hosts"]]
    def covered_name(k: str) -> bool:
        base = re.sub(r"[-_ ]?lang(uage)?$", "", k)
        return k in cov["names"] or base in cov["names"] or base in MAINSTREAM or base in STOPWORDS

    names = [pack(r) for k, r in agg["name"].items()
             if not covered_name(k) and len(r["threads"]) >= args.min_name_threads]
    for lst in (repos, arxiv, links, names):
        lst.sort(key=lambda r: (-r["thread_count"], -r["mention_count"], r["key"]))

    report_extra: Dict[str, Any] = {}
    if args.verify_github and repos:
        tok = gh_token()
        hdr = {"Accept": "application/vnd.github+json", **({"Authorization": f"Bearer {tok}"} if tok else {})}
        gh_http = Http(args.cache_dir / "github", args.cache_ttl, 0.05, not args.no_cache)
        def meta(r: Dict[str, Any]) -> None:
            host, slug = r["key"].split("/", 1)
            if host != "github.com":
                return
            d = gh_http.get_json(f"https://api.github.com/repos/{slug}", hdr)
            if d and "full_name" in d:
                r["github"] = {"full_name": d["full_name"], "stars": d.get("stargazers_count"),
                               "description": d.get("description"), "created_at": d.get("created_at"),
                               "pushed_at": d.get("pushed_at"), "archived": d.get("archived"),
                               "license": (d.get("license") or {}).get("spdx_id"), "homepage": d.get("homepage"),
                               "topics": d.get("topics", []), "fork": d.get("fork")}
                r["already_covered_after_redirect"] = d["full_name"].lower() in cov["repos"] | cov["seen"]
            else:
                r["github"] = None
        with ThreadPoolExecutor(args.workers) as ex:
            list(ex.map(meta, repos))
        redirected = [r for r in repos if r.get("already_covered_after_redirect")]
        repos = [r for r in repos if not r.get("already_covered_after_redirect")]
        merged: Dict[str, Dict[str, Any]] = {}
        for r in repos:
            canon = ((r.get("github") or {}).get("full_name") or r["key"].split("/", 1)[1]).lower()
            if canon not in merged:
                merged[canon] = {**r, "aliases": [r["key"]]}
                continue
            m = merged[canon]
            m["aliases"].append(r["key"])
            seen_ids = {(x["story_id"], x["comment_id"]) for x in m["mentions"]}
            m["mentions"] += [x for x in r["mentions"] if (x["story_id"], x["comment_id"]) not in seen_ids]
            m["mention_count"] = len(m["mentions"])
            m["thread_count"] = len({x["story_id"] for x in m["mentions"]})
        repos = sorted(merged.values(), key=lambda r: (-r["thread_count"], -r["mention_count"], r["key"]))
        report_extra["covered_after_redirect"] = [r["key"] + " -> " + r["github"]["full_name"] for r in redirected]

    covered_with_posts = sum(1 for v in catalog_posts.values() if v)
    report = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "stats": {
            "catalog_entries": len(cov["catalog"]), "catalog_entries_with_hn_posts": covered_with_posts,
            "catalog_stories": len({s["id"] for v in catalog_posts.values() for s in v}),
            "papers_with_hn_posts": len(paper_posts), "topic_stories": len(topics),
            "threads_fetched": sum(1 for v in items.values() if v), "comments_scanned": n_comments,
            "http_requests": http.requests, "cache_hits": http.cache_hits,
            "new_repo_candidates": len(repos), "new_arxiv_ids": len(arxiv),
            "new_links": len(links), "new_named_mentions": len(names),
        },
        "candidates": {"repos": repos, "arxiv": arxiv, "names": names, "links": links},
        **report_extra,
    }
    if args.out_dir:
        args.out_dir.mkdir(parents=True, exist_ok=True)
        (args.out_dir / "hn-catalog-posts.json").write_text(json.dumps(
            {"generated_at": report["generated_at"], "entries": catalog_posts}, indent=1), encoding="utf-8")
        (args.out_dir / "hn-paper-posts.json").write_text(json.dumps(paper_posts, indent=1), encoding="utf-8")
        (args.out_dir / "hn-topic-stories.json").write_text(json.dumps(topics, indent=1), encoding="utf-8")
        (args.out_dir / "hn-threads.json").write_text(json.dumps(list(threads.values()), indent=1), encoding="utf-8")
        (args.out_dir / "hn-raw-candidates.json").write_text(json.dumps(report, indent=1), encoding="utf-8")
    if args.report_summary:
        st = report["stats"]
        print(
            f"HN Mining Report ({report['generated_at']}): "
            f"{st['catalog_entries_with_hn_posts']}/{st['catalog_entries']} catalog entries with HN stories "
            f"({st['catalog_stories']} unique stories), {st['papers_with_hn_posts']} papers/essays with HN stories, "
            f"{st['threads_fetched']} threads ({st['comments_scanned']} comments) scanned."
        )
        print(
            f"Uncovered candidates: {st['new_repo_candidates']} repos, {st['new_arxiv_ids']} arXiv IDs, "
            f"{st['new_named_mentions']} repeated names, {st['new_links']} links."
        )
        for label, key in [("Top uncovered repos", "repos"), ("Top uncovered arXiv IDs", "arxiv"), ("Top repeated names", "names")]:
            items_list = report["candidates"][key][: args.limit]
            if items_list:
                print(f"\n{label} (showing {len(items_list)}):")
                for item in items_list:
                    print(f"  - {item['key']} ({item['thread_count']} threads, {item['mention_count']} mentions)")
    else:
        json.dump(report, sys.stdout, indent=1)
        print()
    log(json.dumps(report["stats"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
