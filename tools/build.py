#!/usr/bin/env python3
"""
Coloring Asset Builder
----------------------
- Scans svg/<cat>/*.svg → collects numeric IDs
- Writes manifest.json at repo root

Usage:
  python tools/build.py [--dry-run]
"""

import json
import os
import re
import sys
from datetime import datetime, timezone

REPO_ROOT    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SVG_DIR      = os.path.join(REPO_ROOT, "svg")
CAT_FILE     = os.path.join(REPO_ROOT, "categories.json")
MANIFEST_OUT = os.path.join(REPO_ROOT, "manifest.json")

DRY_RUN = "--dry-run" in sys.argv


def get_ids(cat_path: str) -> list[int]:
    ids = []
    if not os.path.isdir(cat_path):
        return ids
    for fname in os.listdir(cat_path):
        m = re.fullmatch(r"(\d+)\.svg", fname, re.IGNORECASE)
        if m:
            ids.append(int(m.group(1)))
    return sorted(ids)


def main():
    with open(CAT_FILE, encoding="utf-8") as f:
        cat_meta = json.load(f)

    categories = []
    total = 0

    for slug, meta in cat_meta.items():
        svg_cat = os.path.join(SVG_DIR, slug)
        ids = get_ids(svg_cat)
        total += len(ids)
        print(f"{slug}: {len(ids)} svg(s) -> ids {ids}")
        categories.append({
            "slug":     slug,
            "title_vi": meta["title_vi"],
            "title_en": meta["title_en"],
            "ids":      ids,
        })

    manifest = {
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "categories":   categories,
    }

    print()
    if not DRY_RUN:
        with open(MANIFEST_OUT, "w", encoding="utf-8") as f:
            json.dump(manifest, f, ensure_ascii=False, indent=2)
        print(f"manifest.json written - {total} svg(s) across {len(categories)} categories")
        if total > 0:
            print("Run: git add . && git commit -m 'assets: ...' && git push")
    else:
        print("[dry-run] manifest:")
        print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
