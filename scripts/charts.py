#!/usr/bin/env python3
"""Render clean, zero-dependency SVG summary charts from data/catalog.json into docs/charts/."""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path
from typing import Dict, List, Tuple

CATEGORY_LABELS = {
    "token-efficient-ai-first": "Token-Efficient / AST-First",
    "formally-verifiable": "Formally Verifiable",
    "capability-effect-sandbox": "Capability / Effect / Sandbox",
    "llm-integrated": "LLM-Integrated PLs",
    "agentic-workflow-dsl": "Agentic Workflow DSLs",
    "constrained-decoding": "Constrained Decoding",
    "verification-ecosystem": "Verification Ecosystems",
    "pl-design-inspiration": "PL Design Inspirations",
    "adjacent-programming-model": "Adjacent Models",
    "classical-aop": "Classical AOP Lineage",
}

PALETTE = [
    "#2563eb",
    "#0d9488",
    "#7c3aed",
    "#db2777",
    "#ea580c",
    "#ca8a04",
    "#16a34a",
    "#4f46e5",
    "#0284c7",
    "#64748b",
]


def fmt_num(n: int) -> str:
    if n >= 1000:
        return f"{n / 1000.0:.1f}k"
    return str(n)


def render_stacked_horizontal_svg(
    title: str,
    subtitle: str,
    rows: List[Tuple[str, int, int]],
) -> str:
    width = 880
    left_pad = 240
    right_pad = 120
    top_pad = 86
    row_h = 34
    bar_h = 22
    bottom_pad = 36
    height = top_pad + len(rows) * row_h + bottom_pad
    max_val = max((f + w for _, f, w in rows), default=1) or 1
    chart_w = width - left_pad - right_pad

    lines: List[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        "  <style>",
        "    .bg { fill: #ffffff; }",
        "    .title { font: 700 18px -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; fill: #0f172a; }",
        "    .sub { font: 400 12px -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; fill: #475569; }",
        "    .label { font: 500 13px -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; fill: #1e293b; }",
        "    .val { font: 600 12px -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; fill: #334155; }",
        "    .grid { stroke: #e2e8f0; stroke-width: 1; }",
        "  </style>",
        f'  <rect class="bg" x="0" y="0" width="{width}" height="{height}" rx="8"/>',
        f'  <text class="title" x="24" y="32">{html.escape(title)}</text>',
        f'  <text class="sub" x="24" y="52">{html.escape(subtitle)}</text>',
        '  <rect x="24" y="62" width="12" height="12" rx="2" fill="#2563eb"/>',
        '  <text class="sub" x="42" y="72">Featured (README)</text>',
        '  <rect x="172" y="62" width="12" height="12" rx="2" fill="#93c5fd"/>',
        '  <text class="sub" x="190" y="72">Watchlist (docs/watchlist.md)</text>',
    ]

    for tick in range(5):
        x = left_pad + (chart_w * tick) / 4.0
        lines.append(
            f'  <line class="grid" x1="{x:.1f}" y1="{top_pad - 6}" x2="{x:.1f}" y2="{height - bottom_pad + 4}"/>'
        )

    for idx, (label, feat, wl) in enumerate(rows):
        y = top_pad + idx * row_h
        tot = feat + wl
        fw = (feat / max_val) * chart_w if feat > 0 else 0.0
        ww = (wl / max_val) * chart_w if wl > 0 else 0.0
        lines.append(
            f'  <text class="label" x="{left_pad - 12}" y="{y + 15}" text-anchor="end">{html.escape(label)}</text>'
        )
        if fw > 0:
            lines.append(
                f'  <rect x="{left_pad}" y="{y}" width="{max(2.0, fw):.1f}" height="{bar_h}" rx="3" fill="#2563eb"/>'
            )
        if ww > 0:
            lines.append(
                f'  <rect x="{left_pad + fw:.1f}" y="{y}" width="{max(2.0, ww):.1f}" height="{bar_h}" rx="3" fill="#93c5fd"/>'
            )
        lines.append(
            f'  <text class="val" x="{left_pad + fw + ww + 8:.1f}" y="{y + 15}">{tot} ({feat}F / {wl}W)</text>'
        )

    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def render_horizontal_bar_svg(
    title: str,
    subtitle: str,
    rows: List[Tuple[str, int]],
    value_formatter=str,
) -> str:
    width = 880
    left_pad = 240
    right_pad = 96
    top_pad = 72
    row_h = 34
    bar_h = 22
    bottom_pad = 36
    height = top_pad + len(rows) * row_h + bottom_pad
    max_val = max((v for _, v in rows), default=1) or 1
    chart_w = width - left_pad - right_pad

    lines: List[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        "  <style>",
        "    .bg { fill: #ffffff; }",
        "    .title { font: 700 18px -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; fill: #0f172a; }",
        "    .sub { font: 400 12px -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; fill: #475569; }",
        "    .label { font: 500 13px -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; fill: #1e293b; }",
        "    .val { font: 600 12px -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; fill: #334155; }",
        "    .grid { stroke: #e2e8f0; stroke-width: 1; }",
        "  </style>",
        f'  <rect class="bg" x="0" y="0" width="{width}" height="{height}" rx="8"/>',
        f'  <text class="title" x="24" y="32">{html.escape(title)}</text>',
        f'  <text class="sub" x="24" y="52">{html.escape(subtitle)}</text>',
    ]

    for tick in range(5):
        x = left_pad + (chart_w * tick) / 4.0
        lines.append(
            f'  <line class="grid" x1="{x:.1f}" y1="{top_pad - 6}" x2="{x:.1f}" y2="{height - bottom_pad + 4}"/>'
        )

    for idx, (label, val) in enumerate(rows):
        y = top_pad + idx * row_h
        bw = max(2.0, (val / max_val) * chart_w) if val > 0 else 0.0
        color = PALETTE[idx % len(PALETTE)]
        lines.append(
            f'  <text class="label" x="{left_pad - 12}" y="{y + 15}" text-anchor="end">{html.escape(label)}</text>'
        )
        lines.append(
            f'  <rect x="{left_pad}" y="{y}" width="{bw:.1f}" height="{bar_h}" rx="4" fill="{color}"/>'
        )
        lines.append(
            f'  <text class="val" x="{left_pad + bw + 8:.1f}" y="{y + 15}">{html.escape(value_formatter(val))}</text>'
        )

    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def render_stacked_vertical_svg(
    title: str,
    subtitle: str,
    cols: List[Tuple[str, int, int]],
) -> str:
    width = 880
    height = 396
    left_pad = 56
    right_pad = 32
    top_pad = 92
    bottom_pad = 54
    chart_w = width - left_pad - right_pad
    chart_h = height - top_pad - bottom_pad
    max_val = max((f + w for _, f, w in cols), default=1) or 1
    slot_w = chart_w / max(len(cols), 1)
    bar_w = min(50.0, slot_w * 0.62)

    lines: List[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img">',
        "  <style>",
        "    .bg { fill: #ffffff; }",
        "    .title { font: 700 18px -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; fill: #0f172a; }",
        "    .sub { font: 400 12px -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; fill: #475569; }",
        "    .label { font: 500 12px -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; fill: #1e293b; }",
        "    .val { font: 600 12px -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; fill: #0f172a; }",
        "    .grid { stroke: #e2e8f0; stroke-width: 1; }",
        "  </style>",
        f'  <rect class="bg" x="0" y="0" width="{width}" height="{height}" rx="8"/>',
        f'  <text class="title" x="24" y="32">{html.escape(title)}</text>',
        f'  <text class="sub" x="24" y="52">{html.escape(subtitle)}</text>',
        '  <rect x="24" y="62" width="12" height="12" rx="2" fill="#0d9488"/>',
        '  <text class="sub" x="42" y="72">Featured</text>',
        '  <rect x="112" y="62" width="12" height="12" rx="2" fill="#99f6e4"/>',
        '  <text class="sub" x="130" y="72">Watchlist</text>',
    ]

    for tick in range(5):
        y = top_pad + chart_h - (chart_h * tick) / 4.0
        lines.append(f'  <line class="grid" x1="{left_pad}" y1="{y:.1f}" x2="{width - right_pad}" y2="{y:.1f}"/>')

    for idx, (label, feat, wl) in enumerate(cols):
        cx = left_pad + slot_w * (idx + 0.5)
        tot = feat + wl
        fh = (feat / max_val) * chart_h if feat > 0 else 0.0
        wh = (wl / max_val) * chart_h if wl > 0 else 0.0
        x = cx - bar_w / 2.0
        y_feat = top_pad + chart_h - fh
        y_wl = y_feat - wh
        if wh > 0:
            lines.append(f'  <rect x="{x:.1f}" y="{y_wl:.1f}" width="{bar_w:.1f}" height="{wh:.1f}" rx="3" fill="#99f6e4"/>')
        if fh > 0:
            lines.append(f'  <rect x="{x:.1f}" y="{y_feat:.1f}" width="{bar_w:.1f}" height="{fh:.1f}" rx="3" fill="#0d9488"/>')
        lines.append(f'  <text class="val" x="{cx:.1f}" y="{y_wl - 6:.1f}" text-anchor="middle">{tot}</text>')
        lines.append(
            f'  <text class="label" x="{cx:.1f}" y="{top_pad + chart_h + 22}" text-anchor="middle">{html.escape(label)}</text>'
        )

    lines.append("</svg>")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Render SVG summary charts from data/catalog.json.")
    parser.add_argument("--root", default=".", help="Repository root directory")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    catalog = json.loads((root / "data" / "catalog.json").read_text(encoding="utf-8"))
    entries = catalog.get("entries", [])
    out_dir = root / "docs" / "charts"
    out_dir.mkdir(parents=True, exist_ok=True)

    feat_total = sum(1 for e in entries if e.get("tier") == "featured")
    wl_total = sum(1 for e in entries if e.get("tier") == "watchlist")

    cat_feat: Dict[str, int] = {}
    cat_wl: Dict[str, int] = {}
    cat_stars: Dict[str, int] = {}
    for e in entries:
        c = e["category"]
        if e.get("tier") == "featured":
            cat_feat[c] = cat_feat.get(c, 0) + 1
        else:
            cat_wl[c] = cat_wl.get(c, 0) + 1
        stars = int((e.get("metrics") or {}).get("stars") or 0)
        cat_stars[c] = cat_stars.get(c, 0) + stars

    all_cats = sorted(set(cat_feat) | set(cat_wl), key=lambda c: (-(cat_feat.get(c, 0) + cat_wl.get(c, 0)), c))
    cat_rows = [(CATEGORY_LABELS.get(c, c), cat_feat.get(c, 0), cat_wl.get(c, 0)) for c in all_cats]
    star_rows = [
        (CATEGORY_LABELS.get(c, c), s)
        for c, s in sorted(cat_stars.items(), key=lambda kv: (-kv[1], kv[0]))
    ]

    year_feat: Dict[str, int] = {"<=2019": 0}
    year_wl: Dict[str, int] = {"<=2019": 0}
    for yr in range(2020, 2027):
        year_feat[str(yr)] = 0
        year_wl[str(yr)] = 0
    for e in entries:
        yr = int(e["year"])
        key = "<=2019" if yr <= 2019 else str(yr)
        year_feat.setdefault(key, 0)
        year_wl.setdefault(key, 0)
        if e.get("tier") == "featured":
            year_feat[key] += 1
        else:
            year_wl[key] += 1
    year_cols = [(k, year_feat[k], year_wl[k]) for k in year_feat.keys()]

    gen_date = str(catalog.get("generated_at", ""))[:10]

    (out_dir / "entries-by-category.svg").write_text(
        render_stacked_horizontal_svg(
            "Awesome Agentic Languages: Entries by Category",
            f"Total: {len(entries)} entries ({feat_total} featured, {wl_total} watchlist) as of {gen_date}",
            cat_rows,
        ),
        encoding="utf-8",
    )
    (out_dir / "entries-by-year.svg").write_text(
        render_stacked_vertical_svg(
            "Awesome Agentic Languages: Entries by First Public Year",
            f"Total: {len(entries)} entries ({feat_total} featured, {wl_total} watchlist) as of {gen_date}",
            year_cols,
        ),
        encoding="utf-8",
    )
    (out_dir / "stars-by-category.svg").write_text(
        render_horizontal_bar_svg(
            "Awesome Agentic Languages: Total GitHub Stars by Category",
            f"Live GitHub API star sums across {len(entries)} tracked catalog entries (as of {gen_date})",
            star_rows,
            value_formatter=fmt_num,
        ),
        encoding="utf-8",
    )

    hn_entries = [
        (e["name"], int((e.get("hn") or {}).get("max_points") or 0), int((e.get("hn") or {}).get("story_count") or 0))
        for e in entries
        if isinstance(e.get("hn"), dict) and int((e.get("hn") or {}).get("max_points") or 0) > 0
    ]
    hn_entries.sort(key=lambda x: (-x[1], -x[2], x[0]))
    hn_top = hn_entries[:20]
    hn_rows = [(name, pts) for name, pts, _ in hn_top]
    hn_matched = sum(1 for e in entries if isinstance(e.get("hn"), dict) and (e.get("hn") or {}).get("story_count", 0) > 0)
    (out_dir / "hn-top-discussed.svg").write_text(
        render_horizontal_bar_svg(
            "Awesome Agentic Languages: Top 20 Projects by Hacker News Peak Points",
            f"{hn_matched}/{len(entries)} catalog entries have HN stories (showing peak story points as of {gen_date})",
            hn_rows,
            value_formatter=lambda v: f"{v} pts",
        ),
        encoding="utf-8",
    )

    print(f"Rendered 4 SVG charts in {out_dir.relative_to(root)}/.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
