---
type: decision
status: proposed
summary: Every printed tag-case part carries an opaque 2-character release code, unique across all cases and listed in a registry; cases are released and ordered as STEP files made by the build123d library and stamped with their identity, rather than as STL; plastic orders join the order database; SLA resin's tolerance and minimum wall are recorded beside the tighter clearances the cases use by choice.
---

# 0015. Case release codes and STEP files

Date: 2026-12-18

## Context

Tag cases (the base, or adapter, the lid and the no-battery lid) are printed
by JLCPCB or PCBWay in SLA resin, ordered by uploading STL files. Decision
[0014](0014-hardware-releases.md) gives cases releases (`hw/case/<case>/r<N>`)
that change only when the tag mechanics change, but a printed part still
cannot be tied to its release:

- **The engraving is a name only.** Each case engraves one string, such as
  `UIUC`, `IMUTAG` or `BPT585`, on the base underside and the lid crossbar.
  About six characters fit on the crossbar
  (`hardware/Mechanical/TAGCASE-PROCESS.md`, section 7). No part says which
  revision it is.
- **STL carries no metadata.** A file sent to a fab, or found later, says
  nothing about where it came from.
- **Both fabs accept STEP**, which can name the product and describe it.
- **OpenSCAD 2021.01, which draws the reference cases, writes only meshes.**
  The build123d library (`hardware/Mechanical/b123d-models/`) derives a case
  from the board's layout, checks it against the real parts, and writes STEP.
  It is marked experimental and has not yet been used for a printed case.
  `UIUCTag/build123d/compare.py` compares one of its cases with the OpenSCAD
  reference.

When a part fails in the field, the question is which design it was printed
from. Today the answer is a guess from the name and the order date.

## Decision

### A release code on every part

- **Every case release gets a 2-character code**, engraved on every part it
  makes: base, lid and no-battery lid. Each part is printed and replaced on its
  own, so each carries the code.
- **The code is opaque.** It encodes neither the case nor the revision; the
  registry says what it means. A part in hand can be identified without
  knowing which tag it came from.
- **Codes are unique across all cases, and never reused.** A code that was
  assigned and then abandoned stays retired.
- **The alphabet leaves out characters that resin at this size confuses**:
  `0 O 1 I L` and `2 Z 5 S 8 B`. That leaves 25 symbols
  (`3 4 6 7 9 A C D E F G H J K M N P Q R T U V W X Y`) and 625 codes.
- The name stays where it is. Where the code goes is measured per case, as the
  name was (section 7 of the process); the base underside has the most room.
  The code is engraved in the same Liberation Sans Bold as the name.

### A registry of codes

`hardware/Mechanical/cases.toml` is the only home of the codes. For each code
it records:

- the case and its release, and the commit the release was tagged at;
- the parts it makes;
- the board releases it fits, and their geometry fingerprint (0014);
- the process and material it was designed for.

A tool assigns the next unused code when a release is made. A check fails when
two releases share a code, when a case's model engraves a code the registry
does not list, or when a released case has none.

### STEP files, made by build123d

- **Cases are released and ordered as STEP**, one file per part. STL may be
  kept for viewing, but it is not what a fab is sent.
- **build123d becomes the production route.** Each case moves to it once its
  comparison with the OpenSCAD reference passes, and its OpenSCAD source is
  then kept as history. A case is not released before it has moved.
- **Each STEP file names itself.** Its header and product record carry the
  case, the part, the release, the code, the commit and the board releases it
  fits. A script stamps them after export; the registry check reads them back.
  A fab ignores them, but the file kept with an order, and any copy found
  later, says what it is.

### Plastic orders join the order database

- `hardware/BoardDesigns/orders.toml` takes print orders beside board orders:
  the case, the code, each part and its quantity, the process and material,
  and the fab's order number and dates. The STEP files sent are kept with the
  order's downloads in the private `data/` repository.
- A print order is checked against `cases.toml` as a board order is checked
  against its layout.
- **Past plastic orders** are harvested from both fabs like their board
  orders. They have no code: their parts carry only the name, so they are
  matched to a design by name and date, and recorded as such.

### The process is a design input

SLA resin, as both fabs print it:

| Property | Value |
| --- | --- |
| Tolerance | ±0.2 mm, or 0.3 % of the dimension, whichever is larger |
| Minimum wall | 0.8 mm |

- **The tolerance is published, not a minimum clearance.** The board pocket
  leaves only 0.076 mm (0.003 in) on each edge (`board_edge_clearance` in each
  case), well inside ±0.2 mm, because the pogo pins need the board located
  closely. Printed parts have fitted well at that clearance, so it stays. The
  clearance around the parts on the board's underside is 0.2 mm
  (`pocket_clearance` in build123d).
- A clearance smaller than the tolerance is a design choice. The case's
  README records it, with the reason and the evidence that it prints.
- Engraving leaves at least the minimum wall behind it. Text is engraved
  0.8 mm deep today, so the material under any engraving must be at least
  1.6 mm thick.
- The registry records the process a release was designed for. A different
  process (MJF, FDM) is a new release.

### Tracing a part in the field

The board database kept outside the repositories gains the case code beside
each tag's board label, firmware and hardware release (0014). A fault is then
traced from the tag to its code, to the case release, to the commit.

## Consequences

- A part printed from now on identifies its design by itself. Parts already
  printed cannot, and stay matched by name and date.
- Releasing a case depends on its build123d port, so the first case release
  waits for one comparison to pass.
- The code uses about 5 mm of text on each part, which has to be found on every
  case, including the lids.
- The process's published figures are recorded beside the clearances
  actually used, so a clearance tighter than the tolerance is visibly a
  choice, backed by experience, rather than an oversight.

## Plan

Each item is separate work:

1. **The alphabet, the registry and its check**: `cases.toml`, a tool that
   assigns codes, and the check in the hardware documentation workflow.
2. **The STEP stamp**: write the identity into build123d's STEP export, read
   it back, and make the check fail on a file whose stamp disagrees with the
   registry.
3. **Port the cases to build123d**, one at a time, starting with UIUCTag,
   whose comparison exists. Each port adds the `release_code` engraving and
   measures where it fits on each part.
4. **Print orders in the order database**: the fields, the check, and the
   `fab-orders` skill's steps for 3D orders at JLCPCB and PCBWay, then the past
   plastic orders from both.
5. **The first case release**, under 0014's case rules, with its code, STEP
   files, renders and fit report.
