---
type: decision
status: proposed
summary: A hardware release is a design change made for fabrication, numbered per design and tagged by category (tag, case, support); an order is one run of a release at one fab, kept in an order database (what, how many, from whom, when, thickness, board text, part substitutions made at order time) built from each fab's order history; the release's KiCad sources are its primary artifact and must stand alone; a case releases only when a geometry fingerprint changes; firmware records the board and its assumed release in the image's identity record. Ends with a plan of separate work items; CI's blocking checks are still open.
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
- Every image's identity record already carries two board strings: `board`
  (the firmware board directory, entry 0x0103) and `board_revision` (entry
  0x0105, from `TAG_IDENTITY_BOARD_REVISION`). No build sets the second, so it
  is empty in every image.
- Programming a field tag records the image hash and the label the operator
  gives (`flash_release.py --label`), but not the board's hardware release.

Each fab's account keeps the history of every order: its date, quantity and
spec, and the files it was given. JLCPCB and PCBWay are reached through their
web sites; CircuitHub also has an MCP server. Nothing in the repositories
lists what was ordered.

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
  - which board: the design, its release, and the **board text**, meaning the
    name and revision printed on the board's silkscreen, which is how a board
    in hand is matched to its order;
  - from whom: the fab, and its order number;
  - when: the date ordered and the date received;
  - how many: ordered and received, and whether assembled;
  - the order spec: layers, **thickness**, finish, via and trace process,
    mask colour, assembly side;
  - **part substitutions made at order time**: for each, the reference, the
    MPN the release names, the MPN fitted, who chose it (the fab or us) and
    why;
  - what the fab received.
- **The order database is the list of every order.** It is one file, one
  order per entry, and it is the only home of these facts. A release's notes
  and the board pages link to it.
- **A substitution at order time is part of the order, not a new release.**
  Fabs, CircuitHub in particular, substitute parts when an order is placed,
  so the boards received can differ from the release's BOM while the design
  files do not. The order records it. If the substitution is then adopted
  into the schematic, that change is a new release. A substitution of a part
  the contract lists (the processor or a sensor) is flagged, because firmware
  may depend on it.
- **The thickness ordered is recorded, not assumed.** The design's thickness
  comes from its `.kicad_pcb`, through `boards.json`, but the fab is told the
  thickness separately. An order whose thickness differs from the design's is
  flagged, because a case is fitted to the design's thickness.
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

### The programming record

- **The image records the board and its assumed release** in the identity
  record's existing strings: `board` stays the firmware board directory, and
  `board_revision` becomes `<design>/r<N>`, the release the build assumes. It
  is set from the board directory's `hardware.json`.
- **"Assumed"**, because an image cannot know which board it is on: the
  identity record says what the build was made for. `tag-info` reports it, and
  `flash_release.py` writes it into the programming record beside the label
  and the image hash.
- The label is what joins a programmed tag to the order database: the board
  text and the order say which release the label's board really is.

## Still open

- **Which checks block a release tag.** The candidates are:
  - the three source checks above;
  - the contract and figures being current;
  - the title block's revision matching the tag;
  - the fingerprint compared with the previous release's.

  DRC and ERC need KiCad, which only the weekly figures job's container has.
- **What is public.** The fabs' order pages also carry prices, invoices and
  shipping addresses. Proposed: the raw downloads go to the private `data/`
  repository, as fetched; the order database in `hardware` holds only the
  fields listed above, and a release attaches an order's gerbers, BOM and CPL,
  which derive from the public design.
- **Retroactive releases.** Settled by plan item 4, below: the order history
  decides them, and each order says how its source commit is known
  (`evidence`) and why it may be wrong (`uncertain`). Tagging them waits for
  the user's look over them.

## Plan

Each item is a separate piece of work, in this order:

1. **The order database.** Settle its fields (above), its file and format in
   `hardware`, and the layout of the raw downloads in `data/orders/<fab>/`.
   Add a check that each entry names a known design, that its thickness
   agrees with `boards.json`, and that each substitution names a reference
   in the release's BOM. *Done:* `hardware/BoardDesigns/orders.toml` and
   `kicad-helpers/check_orders.py`, which reads the thickness from the layout
   itself, so it covers designs not in `boards.json`.
2. **CircuitHub's history**, through its MCP server
   (`https://mcp.circuithub.com/mcp`), connected with read-only access:
   `list_orders`, `get_order`, `get_bom` and `get_quote_parts`. The server
   downloads no design or order files, so a CircuitHub order points to the
   release's KiCad sources rather than keeping files. It has no substitution
   tool either: substitutions come from comparing each BOM line's approved
   parts with the release's MPNs.
   *Done:* its five tag orders (2020–2024: BitTagv7 and PresTag); a 2018
   order of a patched BitTag is left out.
3. **JLCPCB's and PCBWay's history**, through Claude in Chrome, signed in to
   each account. For each order: the details page, and the gerber, BOM and CPL
   downloads, into `data/orders/<fab>/<order>/`. A script then turns each
   order's downloads into a database entry, and reads the board text from the
   silkscreen gerber.
   Items 2 and 3 each add their fab's steps to a `fab-orders` skill in
   `hardware`, written from what worked during the harvest: how to reach the
   fab, where its order history and downloads are, what each download
   contains, and how an order becomes a database entry. The skill is what
   records a new order afterwards.
   *JLCPCB done:* all 32 board orders (2020–2026) saved in
   `data/orders/jlcpcb/<batch>/`, and 27 entries in `orders.toml`, drafted
   by `kicad-helpers/jlcpcb_order.py`. Board text is read from silkscreen
   pictures (`gerber_silk.py`): KiCad plots text as strokes. An order's
   `fab_order` is its PCB item, since one batch can hold several boards, and
   `assembled_quantity` records the boards JLCPCB assembled when it made more.
   Boards whose layouts no longer exist, and bench equipment, get no entry.
   *PCBWay done:* its 9 board orders (2021–2026) saved in
   `data/orders/pcbway/<order>/`, with 9 entries drafted by
   `pcbway_order.py`. PCBWay assembled every one, usually fewer boards
   than it made; it keeps every file, and shows the mask and silkscreen
   colours only in each board's gerber view.
4. **Match orders to releases.** For each order, find the design and the
   commit its files came from, then propose each design's retroactive
   releases. The user confirms them before any `hw/` tag is made.
   *Done:* every order in `orders.toml` names its `release`, its `source`
   commit, and its `evidence`:
   - `committed`: the files sent are in the commit, byte for byte. Most
     JLCPCB orders since 2026 are, because the fab plugin writes its package
     into the design directory and it was committed with the design.
   - `plotted`: the drill holes of the gerbers sent match the commit's layout
     (vias and drilled pads, after aligning), and it is the last such commit
     before the gerbers' plot date (`TF.CreationDate`). The gerbers were made
     outside the repository (KiBot), so the date is what places them.
   - `holes`: the holes match, but only commits after the plot date do, so
     copper or silkscreen may differ.
   - `assumed`: nothing to compare. CircuitHub keeps no files, so its orders
     are placed by the date of their CircuitHub import; the 2020 orders
     predate the repository.
   Consecutive orders of a design are one release when its schematic and
   layout did not change between them. Fourteen orders carry an `uncertain`
   note, among them tagbase-v8 r1, whose layout changed after its package was
   plotted and before both were committed. The 2021 MultiCharger order was
   plotted from NanoTag-paper (github.iu.edu) `fd9fde0`, whose layout matches
   the hardware repository's first commit. `kicad-helpers/match_orders.py`
   did the hole matching; `hw_release.py verify` repeats the comparison
   against each release.
   **From now on** an order is of a tagged release whose commit holds the
   package sent: plot, commit the design and package together, run
   `hw_release.py new`, tag, upload the committed package, record the order
   with `evidence = "committed"`, and `verify` it once the fab's files are
   saved (the `fab-orders` skill's "Release before you order").
   `check_orders.py` checks that a release's orders share one source, that
   two releases do not, that the source is a commit, and that a tag, once
   made, points at it.
5. **The programming record** (software): `hardware.json` names the supported
   releases and the assumed one; the build sets `TAG_IDENTITY_BOARD_REVISION`;
   `flash_release.py` records it; the board-file check runs against each
   release's frozen contract.
6. **Release tags and CI**: the blocking checks (still open, above), the
   release assets, and a skill that makes a release and records an order.
   *Started:* `hw_release.py` makes and checks the tags, and the
   `fab-orders` skill's release steps use it; still to do are the blocking
   checks, GitHub releases with their assets, and the release on the
   silkscreen, so that the board text names it.
