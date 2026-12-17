"""mkdocs-macros module: renders the tag-building tools and supplies tables.

docs/userguides/fabrication/materials.yaml is the single source for every tool
and supply. Each item is one entry, so a supplier or part number is fixed in
one place however many assembly steps use it. The file's header documents the
fields, and the page links to the file itself for readers who want the list.

Macros only run on pages that set `render_macros: true` in front matter.
"""

from pathlib import Path

import yaml

MATERIALS = Path(__file__).parent / "docs/userguides/fabrication/materials.yaml"
# Relative to the YAML, which sits beside the page that renders it, so the
# same path works as a link from that page.
IMAGES = "Tools/images"
KINDS = ("tool", "supply")
REQUIRED = ("item", "kind", "steps")
FIELDS = REQUIRED + ("spec", "comment", "supplier", "part_number", "url", "image")


def _load():
    with MATERIALS.open(encoding="utf-8") as f:
        entries = yaml.safe_load(f) or []
    rows = []
    for n, entry in enumerate(entries, 1):
        where = f"{MATERIALS.name}, entry {n}"
        if not isinstance(entry, dict):
            raise ValueError(f"{where}: expected '- item: ...' fields, got {entry!r}")
        where = f"{MATERIALS.name}: {entry.get('item', f'entry {n}')!r}"
        if unknown := set(entry) - set(FIELDS):
            raise ValueError(f"{where} has unknown field(s) {sorted(unknown)}; fields are {list(FIELDS)}")
        if missing := [f for f in REQUIRED if entry.get(f) in (None, "", [])]:
            raise ValueError(f"{where} is missing {missing}")
        row = {}
        for field in FIELDS:
            value = entry.get(field)
            if field == "steps":
                if not isinstance(value, list):
                    value = [value]
                row[field] = [str(s) for s in value]
            elif value is None:
                row[field] = ""
            elif isinstance(value, bool):
                # yes/no/true/false read as a boolean; it was meant as text.
                raise ValueError(f"{where}: put the {field} value in quotes")
            else:
                row[field] = str(value)
        if row["kind"] not in KINDS:
            raise ValueError(f"{where} has unknown kind {row['kind']!r}; use one of {KINDS}")
        if row["image"] and not (MATERIALS.parent / IMAGES / row["image"]).is_file():
            raise ValueError(f"{where} image {row['image']!r} not in {IMAGES}")
        rows.append(row)
    return rows


def _table(headings, rows):
    # A bare | would end the table cell.
    def cell(text):
        return text.replace("|", r"\|")

    lines = ["| " + " | ".join(headings) + " |", "|" + "---|" * len(headings)]
    lines += ["| " + " | ".join(cell(c) for c in row) + " |" for row in rows]
    return "\n".join(lines)


def _hover(row):
    """attr_list title for a thumbnail's link: the item and its sourcing.

    The theme's content.tooltips feature shows it as a tooltip on hover.
    """
    parts = [row["item"]]
    for label, field in (("Spec", "spec"), ("Supplier", "supplier"), ("Part", "part_number")):
        if row[field]:
            parts.append(f"{label}: {row[field]}")
    text = " · ".join(parts)
    # attr_list ends a quoted value at the next quote of the same kind and has
    # no escape, so quote with whichever kind the text lacks. With both, an
    # inch mark becomes a double prime.
    if '"' not in text:
        return f'title="{text}"'
    if "'" not in text:
        return f"title='{text}'"
    return 'title="{}"'.format(text.replace('"', "″"))


def _thumb(row):
    if not row["image"]:
        return ""
    src = f"{IMAGES}/{row['image']}"
    return f"[![{row['item']}]({src}){{ .materials-thumb loading=lazy }}]({src}){{ {_hover(row)} }}"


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
