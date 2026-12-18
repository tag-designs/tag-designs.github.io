---
type: decision
status: accepted
summary: Hardware generates each board's contract (processor pins, nets, the parts on them, alternate functions, datasheets) from its schematic and publishes it; software's board directories name their contract and CI checks each board file against it.
---

# 0012. Firmware board files are checked against a contract from the schematic

Date: 2026-12-18

## Context

The firmware's board files (`software/embedded/boards/<board>/cfg/board-customizations.json`)
name every processor pin and set its mode and alternate function. They were
written by hand from the schematics, and nothing compared the two. The
firmware also needs the external parts' datasheets, which lived only in the
hardware repository with no index.

The first comparison found real drift. The UIUC Tag's board file named its
RTC lines after a breakout base rather than the tag, and the firmware undid
the mistake with a compile-time swap; other boards carry pins from earlier
revisions that now connect to nothing.

## Decision

Follow the board facts ([0011](0011-board-facts-published-as-data.md)): the
schematic is the home, the derived data is generated and published, and the
reader checks against the published copy.

- `hardware/BoardDesigns/contracts.toml` lists the designs that have a
  contract, with the processor the firmware runs on where a base has two.
- `hardware/BoardDesigns/kicad-helpers/board_contract.py` exports each
  schematic's netlist with `kicad-cli` and writes
  `hardware/docs/src/data/contracts/<key>.json`, published at
  `https://tag-designs.github.io/hardware/data/contracts/<key>.json`: each
  processor pin's net, the parts and pins on it, its alternate functions
  (from ST's pin data, `af_tables/`), and every part with its datasheets
  (from `libraries/datasheets/index.toml`). Each contract stamps its inputs'
  hashes; the hardware documentation workflow fails, without KiCad, when one
  is stale.
- Each software board directory that follows a design has a `hardware.json`
  naming its contract and any accepted differences, with the reason.
  `embedded/boards/tools/check_board_contract.py` compares the board file
  with the contract and writes the directory's `hardware.md` (parts,
  datasheet links, pin table). A job in software's documentation workflow
  fails on an unaccepted error or a stale `hardware.md`; warnings and notes
  are reported only.

## Alternatives considered

- **Generate the board files from the schematic.** The schematic does not say
  a pin's mode, speed, pull or standby state, which the firmware chooses;
  checking keeps those choices in the firmware and catches only what the
  schematic does say.
- **Commit `stm32_pinmap.py` output.** It needs the kicad-happy analyzer's
  JSON, too heavy for CI and silently stale when the analysis predates the
  schematic.
- **Software CI reading the hardware checkout.** As in 0011, the published
  file keeps the two builds independent.

## Consequences

- When a schematic changes, regenerate its contract and publish `hardware`;
  software's check then fails until the board is reviewed and its
  `hardware.md` regenerated. The documentation deploy is not held up.
- Boards that run on a daughter card over a breakout base, or on a Nucleo,
  have no single schematic holding their processor and have no contract.
- The role check (clock to clock, a processor output to a part's input)
  reads pin names, so it is a heuristic: a pin named for several functions is
  not judged.
