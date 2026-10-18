"""mkdocs-macros module: renders the tag-building tools and supplies tables.

docs/userguides/fabrication/materials.csv is the single source for every tool
and supply. Each item is one row, so a supplier or part number is fixed in one
place however many assembly steps use it. Columns:

    item         what it is, as the reader should look for it
    kind         tool | supply
    steps        space-separated assembly step numbers that use it
    spec         what to look for when buying one; full table only
    comment      how the item is used; per-step tables only
    supplier     blank means not yet chosen and renders as TBD
    part_number  supplier's part number; blank renders as TBD
    url          supplier page, or a site-relative link to a page that
                 explains how to make the item
    image        file name in IMAGES; shown as a thumbnail that links to
                 the full-size image

Macros only run on pages that set `render_macros: true` in front matter.
"""

import csv
from pathlib import Path

MATERIALS = Path(__file__).parent / "docs/userguides/fabrication/materials.csv"
# Relative to the CSV, which sits beside the page that renders it, so the same
# path works as a link from that page.
IMAGES = "Tools/images"
KINDS = ("tool", "supply")


def _load():
    with MATERIALS.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        if row["kind"] not in KINDS:
            raise ValueError(f"{MATERIALS.name}: {row['item']!r} has unknown kind {row['kind']!r}")
        row["steps"] = row["steps"].split()
        if row["image"] and not (MATERIALS.parent / IMAGES / row["image"]).is_file():
            raise ValueError(f"{MATERIALS.name}: {row['item']!r} image {row['image']!r} not in {IMAGES}")
    return rows


def _table(headings, rows):
    # A bare | would end the table cell.
    def cell(text):
        return text.replace("|", r"\|")

    lines = ["| " + " | ".join(headings) + " |", "|" + "---|" * len(headings)]
    lines += ["| " + " | ".join(cell(c) for c in row) + " |" for row in rows]
    return "\n".join(lines)


def _thumb(row):
    if not row["image"]:
        return ""
    src = f"{IMAGES}/{row['image']}"
    return f"[![{row['item']}]({src}){{ .materials-thumb loading=lazy }}]({src})"


def define_env(env):
    @env.macro
    def materials(step):
        """Table of the tools and supplies one assembly step uses."""
        items = [r for r in _load() if str(step) in r["steps"]]
        if not items:
            raise ValueError(f"no rows for step {step} in {MATERIALS.name}")
        return _table(
            ["Item", "Image", "Kind", "Comment"],
            [[r["item"], _thumb(r), r["kind"], r["comment"]] for r in items],
        )

    @env.macro
    def materials_table():
        """Every tool and supply, with the steps that use it and its sourcing."""
        return _table(
            ["Item", "Image", "Kind", "Steps", "Spec", "Supplier", "Part number", "URL"],
            [
                [
                    r["item"],
                    _thumb(r),
                    r["kind"],
                    ", ".join(r["steps"]),
                    r["spec"],
                    r["supplier"] or "TBD",
                    r["part_number"] or "TBD",
                    f"[link]({r['url']})" if r["url"] else "",
                ]
                for r in _load()
            ],
        )
