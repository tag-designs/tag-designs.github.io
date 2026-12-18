---
type: decision
status: proposed
summary: A hardware release is a design change made for fabrication, numbered per design and tagged by category (tag, case, support); an order is one run of a release at one fab (JLCPCB, PCBWay or CircuitHub) and records what that fab received; the release's KiCad sources are its primary artifact and must stand alone; a case releases only when a geometry fingerprint changes; firmware names the releases it supports. CI's blocking checks and the programming record are still open.
---

# 0014. Hardware releases and orders

Date: 2026-12-18

## Context

The hardware repository has no release model:
- Its `v1.2`–`v2.1` tags date from when hardware and software shared a
  repository, and mark nothing about a board.
- Fourteen `review/<board>-<date>` tags record review close-outs. Their
  messages carry release states ("ready to order", "shipped to JLCPCB") and,
  in places, the only record of an order's specification.
- Fab packages are committed in two layouts: loose gerbers in
  `jlcpcb/gerber/`, or `BOM-`, `CPL-` and `GERBER-` files in
  `jlcpcb/production_files/` (and `pcbway_production/`). A package alone is
  not evidence of an order.
- Revisions live in directory names (`BitTagv7`, `tagbase-lipo-v1`).
- There are no GitHub releases.

Boards go to three fabs, by stage:
- **JLCPCB** for test boards and prototypes;
- **PCBWay** for more demanding fabrication;
- **CircuitHub** for bulk orders. CircuitHub reads the KiCad schematic and PCB
  directly and generates its own gerbers.

The firmware's tie to hardware is weak:
- A firmware board directory's `hardware.json` points at the contract on
  hardware's `main` ([0012](0012-board-contracts.md)), which is not
  versioned.
- A tag reports `BOARD_NAME` but no revision.
- Programming a field tag records the image hash (`flash_release.py`), but
  not the board's hardware.

There are three kinds of thing to release: tags, tag cases, and support
hardware (bases and chargers).

## Decision

### Releases

- **A release is any design change made for fabrication.** This includes a
  change of parts for availability, with the layout unchanged.
- **Releases are numbered per design.** A design is a directory in
  `BoardDesigns/Tags/`, `Bases/` or `Chargers/`, or a case in `Mechanical/`.
  Its releases are `r1`, `r2`, and so on. The directory name stays the
  design's name. A layout generation that already has its own directory
  (`UIUCTag`, `UIUCTagv2`) remains a separate design.
- **Three categories, tagged apart** from `fw-v*`, `vX.Y` and `review/`:
  `hw/tag/<design>/r<N>`, `hw/support/<design>/r<N>` and
  `hw/case/<case>/r<N>`. Each tag has a GitHub release.

### Orders

- **An order is one run of a release at one fab.** It records:
  - the fab, the date and the quantity;
  - the order spec: layers, thickness, finish, via and trace process, mask
    colour, assembly side;
  - what the fab received.
- A reorder, at the same fab or another, is a new order of the same release,
  not a new release. Orders are added to an existing release without a new
  tag.
- What an order keeps depends on the fab:

  | Fab | What it receives, and what the order keeps |
  | --- | --- |
  | JLCPCB | Gerber and drill zip, and its BOM and CPL |
  | PCBWay | Gerbers and its BOM |
  | CircuitHub | The release's KiCad sources, which are already in the release; plus CircuitHub's quote or review export, if one is given |

  Plugin gerbers differ from a `kicad-cli` re-plot, so an order keeps the
  files actually sent, never a regeneration.

### What a release contains

A board release (tag or support):

| Asset | Why |
| --- | --- |
| The KiCad sources at the tag (GitHub's source archive) | The primary artifact: CircuitHub builds from it, and every other output derives from it |
| Release notes: what changed since the previous release, the reason, and the review | Says why the release exists, for example "U2 → XC6808ANC28R-G, LCSC stock" |
| Schematic PDF and renders | Reading the design without KiCad |
| STEP of the assembled board | Cases are designed and fit-checked against it |
| The frozen contract | What firmware checks against |
| Geometry fingerprint (tags) | Decides whether the case still fits |
| Its orders | What each fab received, with each order's spec |

A support release also names the base firmware it runs, released in
software's `fw-v*` releases.

A case release:

| Asset | Why |
| --- | --- |
| Final renders | What it looks like |
| STLs (base, lid, no-battery lid) | What is printed |
| Fit report (`make assembly`) and the board releases and fingerprint it fits | That it fits what it claims |
| Print notes, where they matter | A print that only works one way |

### Cases follow the tag mechanics

A case releases only when the tag mechanics change. The mechanics are what
`Mechanical/tools/board_geometry.py` reports:
- outline and thickness;
- the pogo pads (`J201`) and mounting holes (`J30x`);
- the cell (`J401`);
- each side's part envelope.

A board release whose fingerprint matches its predecessor's fits the same
case. One that differs needs a case release, or a recorded reason why the old
case still fits.

### The sources must stand alone

Because CircuitHub builds from the sources, and because a release is the
record of a design, a release's KiCad files must be fabricable as they
stand:
- **They open anywhere.** No machine-specific library paths or variables, for
  symbols, footprints or 3D models. `check_models.py` already enforces this
  for models.
- **The BOM is in the schematic.** Every placed part has a correct `MPN`, and
  its `Value` agrees (`bom_value_mpn.py`).
- **DRC and ERC pass** with the project's own rules.

### Firmware names the releases it supports

A firmware board directory's `hardware.json` names a design and its
supported releases, rather than `main`. The board-file check runs against
each named release's frozen contract, published under `/hardware/data/`.

## Still open

- **Which checks block a release tag.** The candidates are:
  - the three source checks above;
  - the contract and figures being current;
  - the title block's revision matching the tag;
  - the fingerprint compared with the previous release's.

  DRC and ERC need KiCad, which only the weekly figures job's container has.
- **How an order is recorded.** Proposed: a script or skill that adds the
  order's files and spec to the release, and commits the package under that
  fab's directory in a common layout.
- **The programming record.** Programming should record the board's label and
  hardware release beside the image hash. How the release is known (from the
  label, an operator's entry, or the board database) and where the record
  lives need more thought.
- **Existing boards.** Whether boards already fabricated get a retroactive
  `r1`, with orders reconstructed from their committed packages and review
  tags.
