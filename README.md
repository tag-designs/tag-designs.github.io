---
type: readme
status: current
summary: How to build, check and publish the project site, its layout, and the table saying which of the three sites each kind of page belongs on.
---

# Tag Designs Documentation

The documentation site for the tag designs project, published to GitHub Pages
at <https://tag-designs.github.io/>. Built with
[MkDocs](https://www.mkdocs.org/) and
[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).

## Building

```sh
python3 -m pip install -r requirements.txt
mkdocs serve          # http://127.0.0.1:8000, live-reloads on edit
mkdocs build --strict # writes ./site
```

That is the whole toolchain: Python and two pip packages. `--strict` turns a
bad internal link or a page missing from `nav` into a failure rather than a
warning.

The tag family pages' run-time tables are not kept here: `main.py` reads
them at build time from the software user guide's published
`data/endurance-tables.json`, which the software repo generates from its
`endurance.toml` files. To build offline, or against a change not yet
published, point `ENDURANCE_TABLES` at a local copy:

```sh
ENDURANCE_TABLES=../software/host/docs/src/data/endurance-tables.json mkdocs serve
```

Board sizes and renders on the family pages work the same way: `main.py`'s
`board()` and `board_figure()` macros read the hardware site's published
`data/boards.json`, which the hardware repo generates from each board's
layout. `BOARDS_JSON` points a build at a local copy, such as
`../hardware/docs/src/data/boards.json`.

The Downloads page reads the software and hardware repositories' GitHub
releases (`RELEASES_JSON` points at a local copy; `GITHUB_TOKEN` raises the
API's rate limit). And `search_merge.py`, a hook, adds the hardware and
software sites' published search indexes to this site's, so its search box
finds their pages too; `SEARCH_MERGE=off` builds without them.

Through CMake, matching the rest of the project:

```sh
cmake -S . -B build
cmake --build build --target docs        # site into build/site
```

## Layout

| Path | |
| --- | --- |
| `mkdocs.yml` | Site configuration and the full `nav` |
| `docs/` | The pages, with each page's images beside it |
| `docs/learn/` | What tags are: background, tag families, experimental tags |
| `docs/use/` | For researchers: getting tags, software, deployment |
| `docs/design/` | For designers: repositories, architecture, custom tags |
| `docs/about/` | Licenses, acknowledgement, contacts |
| `docs/stylesheets/extra.css` | Two-column grids, floated figures, reference lists |
| `check_links.py` | Resolves every relative reference in a build against disk |
| `tikz/`, `tex-images/` | LaTeX sources for the architecture diagrams |
| `bibliography/` | Zotero exports the reference lists were generated from |
| `attachments/` | Files kept with the project but not published |
| `AGENTS.md`, `CLAUDE.md` | Working rules for coding agents in this repository |
| `hub/` | The project map for agents across all repositories, and the script that links it into the parent folder |
| `decisions/` | Decision records for the sites and the project, and for decisions that span repositories |
| `TODO.md` | Open work on the site and across repositories |

## Which site a page belongs on

The project's documentation is three sites, each published from the
repository whose work it describes. Every page has one home; the others link
to it rather than copy it, because copies drift.

| Content | Home | Published at |
| --- | --- | --- |
| What the project is; what tags are and how they are used; tag families and experimental tags, for users | this repository | <https://tag-designs.github.io/> |
| Building, calibrating, charging, configuring, harnessing, downloading and viewing tags: the steps, for every tag type | this repository, `docs/use/` | `/use/` |
| The system architecture, at the level of one page | this repository, `docs/design/architecture/` | `/design/architecture/` |
| Board and mechanical designs, per-board hardware detail, datasheets, fabrication | `hardware` | `/hardware/` |
| What each desktop application and command-line tool does, field by field; log and file formats | `software`, `host/docs/` | `/software/user/` |
| Firmware and host internals, design documents, decisions, measurements, API reference | `software`, next to the code | `/software/developer/` |

Rules that keep it that way:

- **Measured figures live with the measurements**, in the `software`
  repository's design documents and endurance files, and the hardware
  repository's datasheets. Run-time tables reach this site only as generated
  data (see [Building](#building)). Any other figure quoted here should say
  where it comes from, so it can be checked when the source changes.
- **Steps live here; field-by-field reference lives with the tool.** A page in
  `docs/use/` says what to do and why, and links to the tool's guide for every
  field and menu.
- **A page that moves leaves a redirect**, here in `mkdocs.yml`, because the
  other two sites link to this one.
- **The other sites look like this one and lead back to it.** They use this
  site's logo and colours, tabs across the top, names of the form
  "Tag Designs: …", and two first tabs that come here: **Project Home**, and
  **Downloads**, the page listing the latest tools, firmware and boards. On
  the hardware and developer sites the logo comes here too; the software user
  guide's logo stays on its own home, because it is also the help installed
  with the desktop tools and has to work as a standalone manual. Keep them the
  same in `hardware/docs/mkdocs.yml`, `software/host/docs/mkdocs.yml` and
  `software/docs/developer/mkdocs.yml`.

## Publishing

`.github/workflows/pages.yml` builds and deploys on every push to `main`, and
every day, to pick up run-time tables changed in the `software` repository
and new releases for the Downloads page. A manual run from the Actions tab builds only, unless the deploy
box is ticked. The family pages need the `software` user guide's
`data/endurance-tables.json` to be published first.

## Notes

**`use_directory_urls` is `true`**, unlike the MkDocs sites in the `software`
repository. Pages are served at `/learn/tags/bittag/` rather than as `.html`
files. Raw HTML in the content writes relative paths like
`../images/x.png` that depend on it.

**Moving a page.** Add the old path to the `redirects` map in `mkdocs.yml`,
because old URLs may be cited or linked from the other two sites. Raw HTML
`src` and `href` paths resolve against the page's served URL, not its source
file, so they change when a page moves to a different depth; `check_links.py`
catches any that were missed.

**Citations are plain text.** Inline references are author-year links into a
reference list at the foot of each citing page. There is no citation plugin;
the lists were generated once from `bibliography/Nanotag-hugo.json`, which is
kept as the upstream source. A new reference is added by hand.

**Diagrams.** `cmake --build build --target images-svg` regenerates the TikZ
diagrams, and needs `pdflatex` and `pdf2svg`. The SVGs are committed, so this
is only needed when a diagram changes.
