#!/usr/bin/env python3
"""Regenerate only the category tables and their counts from bilingual entries."""

import argparse
from collections import defaultdict
from pathlib import Path
import re
import sys

from check_catalog import (
    BROWSE_TOTAL, CATEGORIES, CATEGORY_BLOCK, INDEX_ANCHORS, SEPARATOR,
    TABLE_HEADERS, category_label, cell, read_evidence,
)


def read_groups(root):
    groups = defaultdict(list)
    for path in sorted((root / "docs").glob("*.md")):
        data = read_evidence(path.read_text(encoding="utf-8"))
        meta = data["metadata"]
        if path.stem != meta["id"] or meta["category"] not in CATEGORIES:
            raise ValueError(f"{path}: invalid id or category")
        groups[meta["category"]].append((meta, data["snapshot"]["stargazers_count"]))
    if not groups:
        raise ValueError("no entries found")
    for items in groups.values():
        items.sort(key=lambda item: (item[0]["name"].casefold(), item[0]["id"]))
    return groups


def table(key, items, lang, anchor):
    label = category_label(key, lang)
    unit = "项" if lang == "zh-CN" else "projects"
    lines = [
        f'<a id="included-{key}"></a>', "", "<details>",
        f"<summary><strong>{label}</strong> · {len(items)} {unit}</summary>",
        "", TABLE_HEADERS[lang], SEPARATOR,
    ]
    for meta, stars in items:
        name = meta.get("name_zh", meta["name"]) if lang == "zh-CN" else meta["name"]
        summary = meta["summary"][lang]
        link = f'[{cell(name)}](docs/{meta["id"]}.md#{anchor})'
        lines.append(f"| {link} | {cell(summary)} | {label} | {stars} |")
    return "\n".join([*lines, "", "</details>"])


def render(text, readme, groups):
    lang = "en" if readme == "README.md" else "zh-CN"
    total = sum(map(len, groups.values()))
    keys = [m[1] for m in CATEGORY_BLOCK.finditer(text)]
    if len(keys) != len(groups) or set(keys) != groups.keys():
        raise ValueError(f"{readme}: expected one details block for each populated category")

    def count(pattern, value):
        nonlocal text
        matches = list(re.finditer(pattern, text, re.M))
        if len(matches) != 1:
            raise ValueError(f"{readme}: expected one count matching {pattern}")
        start, end = matches[0].span(1)
        text = text[:start] + str(value) + text[end:]

    for badge, suffix, value in (("included", "included projects", total),
                                 ("categories", "categories", len(groups))):
        count(rf"/badge/{badge}-(\d+)-", value)
        count(rf"""alt=["'](\d+) {suffix}["']""", value)
    count(r"^(?:现有\s*|The catalog contains\s+)(?:\*\*)?(\d+)", total)
    count(BROWSE_TOTAL[lang], total)
    count(r"^## (?:已收录|Included)\s*[（(](\d+)[）)]", total)
    for key, items in groups.items():
        count(rf"^\| \[.*?\]\(#included-{key}\) \| [^|\n]+ \| \[(\d+)\]\(#included-{key}\) \|$", len(items))
    return CATEGORY_BLOCK.sub(lambda m: table(m[1], groups[m[1]], lang, INDEX_ANCHORS[readme]), text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    changes = {}
    try:
        groups = read_groups(args.root)
        for name in INDEX_ANCHORS:
            path = args.root / name
            old = path.read_text(encoding="utf-8")
            new = render(old, name, groups)
            if old != new:
                changes[path] = new
        # Render both languages successfully before changing either file.
        for path, new in changes.items():
            if args.write:
                path.write_text(new, encoding="utf-8")
                print(f"Updated {path.name}")
            else:
                print(f"{path.name} differs from docs. Run python3 scripts/sync_readme.py --write", file=sys.stderr)
    except (OSError, KeyError, TypeError, ValueError, AttributeError) as exc:
        print(f"Cannot sync README: {exc}", file=sys.stderr)
        return 2
    return int(args.check and bool(changes))


if __name__ == "__main__":
    raise SystemExit(main())
