# Tag Designs: project map

The tag designs project is ultralight archival data loggers ("tags") for
songbirds: the boards, the firmware and desktop tools, and three documentation
sites. It is spread over the repositories below, cloned side by side in one
parent folder (here `~/Research/tag-designs/`).

This file is the map. It says where things live, how facts move between the
repositories, where decisions are recorded, and which tools exist. It is linked
into the parent folder as `CLAUDE.md` and `AGENTS.md` by
`tag-designs.github.io/hub/link-workspace.sh`, so every agent session in any of
the repositories reads it. Paths below are written from the parent folder. **Keep it short**: it points at the documents that hold
the detail, and never repeats them.

## Repositories

| Folder | Holds | Publishes | Read first |
| --- | --- | --- | --- |
| `tag-designs.github.io/` | The project site: what tags are, how they are used and built; this map; decisions that span repositories | <https://tag-designs.github.io/> | its `AGENTS.md` |
| `software/` | Firmware (`embedded/`), desktop and command-line tools (`host/`), protobuf (`proto/`), shared C headers (`include/`), developer docs (`docs/`) | `/software/user/` (user guide, also the tools' installed help) and `/software/developer/` | its `AGENTS.md`, then `host/` or `embedded/AGENTS.md` |
| `hardware/` | KiCad board designs (`BoardDesigns/`), OpenSCAD cases and jigs (`Mechanical/`), datasheets, board renders and schematic PDFs | `/hardware/` | its `AGENTS.md` |
| `data/` | **Private** (`github.iu.edu/geobrown/tag-data`): recordings that cannot be regenerated, such as flight logs, bench captures and tag downloads | nothing | its `README.md` |

All but `data/` are public, in the `tag-designs` GitHub organization.
**Nothing from `data/` may be copied into a public repository**: no logs,
coordinates or excerpts that would identify a site or a person.

The parent folder also holds things that are not repositories: `captures/`
(bench captures, to move into `data/bench/`), `protobuf/` (an older copy of the
protocol files; `software/proto/` is current), `ci-figures/` (a downloaded CI
artifact), `Claude outputs/` and loose replay logs cited by a `software`
investigation. Do not treat any of them as source.

## How facts move between repositories

Information flows one way: from `hardware` to `software`, and from both to the
sites. Each fact has one home; everything else links to it.

| Fact | Home | How it reaches the others |
| --- | --- | --- |
| Board design, parts, size | `hardware/BoardDesigns/<Group>/<board>/` | Board size on the site's family pages is copied by hand |
| Pin assignments | The board's KiCad schematic; `hardware/BoardDesigns/kicad-helpers/stm32_pinmap.py` lists them | Copied by hand into `software/embedded/boards/<board>/cfg/board-customizations.json`; **nothing checks they agree** |
| Datasheets | `hardware/BoardDesigns/libraries/datasheets/` | Linked, never copied |
| Board renders, schematic PDFs | Generated into `hardware/docs/src/images/boards/` and `schematics/` | The site links to them at `/hardware/images/boards/` |
| Run-time estimates | `software/embedded/tags/<tag>/endurance.toml` | Generated into the user guide's `data/endurance-tables.json`, which the site's `main.py` reads at build time; the hardware pages copy figures by hand |
| Log and file formats | `software/host/docs/src/reference/sqlite-logs.md` | Linked |
| Which site a page belongs on | "Which site a page belongs on" in `tag-designs.github.io/README.md` | All three READMEs point to it |

## Decisions, history and open work

| Where | What |
| --- | --- |
| `software/docs/decisions/` | Numbered decision records for firmware, host tools and builds |
| `software/**/design/`, `software/docs/investigations/` | How things work and why; dated investigations |
| `tag-designs.github.io/decisions/` | Decisions about the sites and the project as a whole, and any decision that spans repositories |
| `hardware/AGENTS.md`; each board's `.kicad-happy.json` | House design conventions; one board's design intent and accepted review findings |
| `TODO.md` at the root of each repository | Open work, one list per repository |

## Finding a document

Every document in each repository is listed, with a one-line summary, in that
repository's generated index; CI checks that each is current:

- `software/docs/index.md` (developer documents; the user guide's pages are in
  `software/host/docs/mkdocs.yml`)
- `hardware/docs-index.md`
- `tag-designs.github.io/docs-index.md`

To search all three at once, list them together, one document a line (path,
type, status, title, summary, tab-separated):

```sh
software/docs/tools/docs.py catalogue software hardware tag-designs.github.io
```

The front matter that feeds the indexes is described in
`software/docs/documentation-guide.md`; the other two repositories configure
the same tool with a `docs-config.json`.

## Tools and checks

| Tool | Where | Does |
| --- | --- | --- |
| `mkdocs build --strict`, then `check_links.py` | `tag-designs.github.io/` | Builds the site and checks every relative link; see its `AGENTS.md` |
| `docs.py check` | `software/docs/tools/` | Checks developer-document front matter, links and the index |
| `board-docs` CMake target; `check_renders.py`, `check_models.py` | `hardware/BoardDesigns/` | Regenerates and checks board renders and schematics; see `BoardDesigns/REGENERATING.md` |
| `stm32_pinmap.py` | `hardware/BoardDesigns/kicad-helpers/` | Lists a board's STM32 pins, nets and functions |
| `tagcore` test `manual_tables` | `software/host/` | Regenerates the run-time tables (`ENDURANCE_MANUAL_BLESS=1`) |
| `tag-txt-import` | `software/host/commandline/` | Converts an old `.txt` tag log to SQLite |

Skills: the `kicad-happy` suite (`kicad`, `emc`, `spice`, `datasheets`, `bom`
and the distributor and fab skills) is installed for the user, and is what
hardware reviews use. `hardware/.agents/skills/kicad/` is an older committed
copy of its `kicad` skill; the installed one is newer. There are no project
skills yet.

## Working across repositories

- Read the owning repository's `AGENTS.md` before changing anything in it.
- **A push to `main` publishes**, in all three public repositories. Before
  pushing, check that local `main` matches `origin/main`. When the run-time
  tables change, publish `software` before the site.
- Commit only when asked, and report changes per repository.
- Link rather than copy. A figure that has to be quoted says where it comes
  from, so it can be checked when its source changes.
- Record a decision that spans repositories in
  `tag-designs.github.io/decisions/`, in the same format as
  `software/docs/decisions/`.
