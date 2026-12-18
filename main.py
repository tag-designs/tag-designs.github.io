"""mkdocs-macros module: renders the tag-building tools and supplies tables,
the tag families' run-time tables, and the board facts on the family pages.

docs/use/get-tags/materials.yaml is the single source for every tool
and supply. Each item is one entry, so a supplier or part number is fixed in
one place however many assembly steps use it. The file's header documents the
fields, and the page links to the file itself for readers who want the list.

The run-time tables come from the software repo, which generates them from
embedded/tags/*/endurance.toml and publishes them with its user guide as
data/endurance-tables.json; the same tables appear in its Tag Monitor guide.
Set ENDURANCE_TABLES to a local path or another URL to build against an
unpublished copy, for example the software checkout's
host/docs/src/data/endurance-tables.json.

Board facts (outline size, thickness, renders) come from the hardware repo,
which generates them from each board's layout and publishes them with its site
as data/boards.json. Set BOARDS_JSON to a local path, such as the hardware
checkout's docs/src/data/boards.json, to build against an unpublished copy.

Macros only run on pages that set `render_macros: true` in front matter.
"""

import functools
import json
import os
import urllib.request
from pathlib import Path

import yaml

MATERIALS = Path(__file__).parent / "docs/use/get-tags/materials.yaml"
# Relative to the YAML, which sits beside the page that renders it, so the
# same path works as a link from that page.
IMAGES = "tools/images"
ENDURANCE_TABLES = os.environ.get(
    "ENDURANCE_TABLES",
    "https://tag-designs.github.io/software/user/data/endurance-tables.json",
)
BOARDS_JSON = os.environ.get(
    "BOARDS_JSON",
    "https://tag-designs.github.io/hardware/data/boards.json",
)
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


def _read_json(source, variable):
    try:
        if source.startswith(("https://", "http://")):
            with urllib.request.urlopen(source, timeout=30) as response:
                data = json.load(response)
        else:
            with open(source, encoding="utf-8") as f:
                data = json.load(f)
    except (OSError, ValueError) as e:
        raise RuntimeError(
            f"cannot read {source}: {e}. Set {variable} to a local copy to build without it."
        ) from e
    if data.get("schema") != 1:
        raise RuntimeError(f"{source}: unknown schema {data.get('schema')!r}")
    return data


@functools.cache
def _boards():
    return _read_json(BOARDS_JSON, "BOARDS_JSON")


def _mm(value):
    return f"{value:g}"


def _board(key):
    data = _boards()
    boards = data["boards"]
    if key not in boards:
        raise ValueError(f"no board {key!r} in {BOARDS_JSON}; there are {sorted(boards)}")
    b = dict(boards[key])
    w, h = b["outline_mm"]
    b["size"] = f"{_mm(w)} × {_mm(h)} mm"
    b["thickness"] = f"{_mm(b['thickness_mm'])} mm"
    site = data["site"]
    # The hardware site serves pages as .html (use_directory_urls is off).
    b["page_url"] = site + b["page"].removesuffix(".md") + ".html"
    b["render_top_url"] = site + b["render_top"] if b.get("render_top") else ""
    return b


@functools.cache
def _endurance_tables():
    return _read_json(ENDURANCE_TABLES, "ENDURANCE_TABLES")["tables"]


def define_env(env):
    @env.macro
    def board(key):
        """One board's facts from the hardware site's boards.json, with
        .size ("17 × 9 mm"), .thickness ("0.6 mm"), .page_url and
        .render_top_url ready to use."""
        return _board(key)

    @env.macro
    def board_figure(key, alt):
        """The board's top render, floated right, captioned with its name and
        size and linked to its page on the hardware site."""
        b = _board(key)
        if not b["render_top_url"]:
            raise ValueError(f"board {key!r} has no published top render")
        size = b["size"].replace(" ", "&nbsp;")
        return (
            '<figure class="float-right" style="width: 150px;" markdown>\n'
            f'![{alt}]({b["render_top_url"]})\n'
            f'<figcaption>{b["name"]}, {size}. <a href="{b["page_url"]}">Board design</a></figcaption>\n'
            "</figure>"
        )

    @env.macro
    def endurance_table(target, drop=()):
        """A tag's run-time table, as in the software guide's Tag Monitor page,
        less any columns named in `drop`, with the note that follows it."""
        tables = _endurance_tables()
        if target not in tables:
            raise ValueError(f"no run-time table for {target!r}; there are {sorted(tables)}")
        lines = tables[target].split("\n")
        rows = [line.strip().strip("|").split(" | ") for line in lines if line.startswith("|")]
        headings = [h.strip() for h in rows[0]]
        if missing := [d for d in drop if d not in headings]:
            raise ValueError(f"{target} table has no column {missing}; columns are {headings}")
        keep = [i for i, h in enumerate(headings) if h not in drop]
        table = ["| " + " | ".join(row[i].strip() for i in keep) + " |" for row in rows]
        note = [line for line in lines if line.strip() and not line.startswith("|")]
        return "\n".join(table + [""] + note)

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
