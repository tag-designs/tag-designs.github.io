---
type: decision
status: accepted
summary: Board sizes, thickness, copper layers, cells and render paths are generated from each board's layout into the hardware site's data/boards.json, and both sites render them through a board() macro instead of typing them.
---

# 0011. Board facts are published as data

Date: 2026-12-18

## Context

The family pages' board sizes were measured from the KiCad layouts by hand on
2026-12-17 and typed in, and the hardware UIUC Tag page typed its own. A board
revision would have left every copy wrong, with nothing to notice.

## Decision

Follow the run-time tables ([0004](0004-run-time-tables-from-published-data.md)).

- `hardware/BoardDesigns/boards.toml` holds what a layout cannot say: each
  fabricated tag board's family, cells and page, and a measured mass once one
  exists.
- `hardware/BoardDesigns/kicad-helpers/board_facts.py` adds what the layout
  does say (outline size, thickness, copper layers) and the paths of the
  published renders and schematic, and writes
  `hardware/docs/src/data/boards.json`, published at
  <https://tag-designs.github.io/hardware/data/boards.json>. Pure Python; no
  KiCad.
- The hardware documentation workflow fails when the file is not current.
- Both sites read it through a `board()` macro: the hardware site from its
  own copy, the project site from the published file (`BOARDS_JSON` overrides
  it). The project site's `board_figure()` draws each family page's render,
  caption and link.

## Alternatives considered

- **Typed sizes with a note of their source.** The previous state; nothing
  catches drift.
- **The project site reading the hardware checkout at build time.** Its CI
  would need the hardware repository; the published file keeps the two builds
  independent, as the run-time tables do.

## Consequences

- When board facts change, publish `hardware` before the project site; the
  site's weekly rebuild also picks them up.
- The outline is the smallest Edge.Cuts outline containing nearly all the
  footprints, so a panel frame or breakaway rail in a layout is ignored.
