# AGENTS.md

Working rules for agents in the project site repository. The project as a
whole (the other repositories, how facts move between them, the tools) is
mapped in [`hub/AGENTS.md`](hub/AGENTS.md); read that first when a task
reaches beyond this site.

## What is here

- `docs/`: the site, published at <https://tag-designs.github.io/>. Tabs:
  Learn (what tags are, the tag families), Use (getting, building and
  deploying tags), Design (architecture, custom tags), About.
- `mkdocs.yml`: configuration, the full `nav`, and the `redirects` map.
- `main.py`: MkDocs macros. `endurance_table()` renders a family's run-time
  table from the software user guide's published `endurance-tables.json`.
- `hub/`: the project map and the script that links it into the parent
  folder. Not published.
- `decisions/`: decisions about the sites and the project, and any that span
  repositories. Not published.
- `TODO.md`: open work on the site.

[`README.md`](README.md) has the layout, the build, and the table saying which
site a page belongs on. Follow that table: a page has one home, and the other
sites link to it.

## Build and check

```sh
mkdocs build --strict -d <site-dir>
python3 check_links.py <site-dir>
```

Both must pass before a commit: `--strict` fails on a bad internal link or a
page missing from `nav`, and `check_links.py` resolves every relative reference
in the built site, including the raw-HTML ones MkDocs does not check. The
build reads the published run-time tables, board facts, releases and the
other sites' search indexes over the network.

## Rules

- **A push to `main` publishes the site.** Check that local `main` matches
  `origin/main` first, and commit only when asked.
- **A page that moves leaves a redirect** in `mkdocs.yml`; the other sites
  link here.
- **Figures come from their source.** Run-time tables come only through
  `endurance_table()`; board sizes and renders only through `board()` and
  `board_figure()`, which read the hardware site's `boards.json`. Set
  `ENDURANCE_TABLES` or `BOARDS_JSON` to a local file to build against
  unpublished data. Any other figure quoted on a page says where it comes from.
- **Raw HTML paths resolve against the served URL** (`use_directory_urls` is
  on), not the source file. `check_links.py` catches the ones that break.
- **Credit photographs and data** under the figure, as the existing pages do.
- **The sibling sites look like this one**; the README's rule lists what
  matches and where it is configured.
- Record a decision about the site in `decisions/`, numbered, in the format of
  `software/docs/decisions/`.
