---
type: worklist
status: current
summary: Open work on the project site, and on the plan to make facts that cross repositories easier to find and keep current.
---

# Site Worklist

Delete an item when it is done.

## Site

- **Stub the hardware Board Assembly page** once Building Tags is finished:
  only after the user says so ([decision 0006](decisions/0006-building-tags-is-authoritative.md)).
- **A Tag Monitor screenshot for the Download step** on How Tags Are Used,
  beside the recovery photo ([decision 0009](decisions/0009-how-tags-are-used-overview-first.md)).
- **Weights for PresTag, UIUC Tag and IMUTag** on their family pages. Only
  BitTag's (about 0.64 g without harness) is recorded anywhere.
- **Material for MkDocs reaches end of life on 2027-05-05.** Trial Zensical
  alongside MkDocs in CI before then.

## Across repositories

The plan in [decision 0010](decisions/0010-three-repositories-site-is-the-hub.md), after the hub:

- **A catalogue of documents across the three repositories.** Generalize
  `software/docs/tools/docs.py` so the same front matter, index and check
  cover `hardware/docs/` and this site, and generate one combined list.
- **Board facts as data.** Hardware generates a `boards.json` from KiCad (board
  size, thickness, cell, render paths) and checks it with the renders; the
  family pages and hardware pages read it instead of hand-copied sizes.
- **Run-time figures on the hardware pages** read the published
  `endurance-tables.json` instead of copied figures.
- **A datasheet index** in hardware (part, file, boards that use it), linked
  from software and the sites.
- **A pin-map check.** Hardware commits each board revision's
  `stm32_pinmap.py` output; software checks its
  `embedded/boards/*/cfg/board-customizations.json` against it.
- **Project skills** for repeated workflows: build, check, publish and confirm
  the site; regenerate the run-time tables; convert and view an old `.txt`
  log; regenerate board figures.
