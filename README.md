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

## Publishing

`.github/workflows/pages.yml` builds and deploys on every push to `main`. A
manual run from the Actions tab builds only, unless the deploy box is ticked.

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

**Two known broken links.** The licenses page points at `/lgplv3.txt` and
`/software_license`, neither of which has ever existed in this repository.
`check_links.py` reports them; the CI step is non-blocking because of it.
