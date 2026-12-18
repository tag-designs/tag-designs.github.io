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
  BitTag's (about 0.64 g without harness) is recorded anywhere. Record a
  measured weight as `mass_g` and `mass_note` in `hardware/BoardDesigns/boards.toml`
  and render it with `board()`, as the sizes are.
- **Material for MkDocs reaches end of life on 2027-05-05.** Trial Zensical
  alongside MkDocs in CI before then.

## Across repositories

The plan in [decision 0010](decisions/0010-three-repositories-site-is-the-hub.md), after the hub:

- **Board contracts still to map** ([decision 0012](decisions/0012-board-contracts.md)):
  `tag-breakout-base-l432-u375-1v8` (which breakout base it describes is
  open); the daughter-card boards `IMUTagNandv1`, `IMUTagU375` and
  `Stop1Test`, whose processor is on the base, and `tag-base-c071-v1` on a
  Nucleo, need a contract that spans two schematics or none.
- **Board file warnings the check reports**, leftovers from earlier
  revisions, each a small firmware change with regenerated board files:
  `BitTagv6` configures PA0 (`WKUP1`) and PA8 (`clockout`), unconnected on
  BitTagv7; `PresTagv3` configures PA0 and PA2 (`INT2`, `INT1`), unconnected
  on PresTag-v6, whose processor is also an STM32L431, not the L432 the board
  file names; `IMUTagNandv2` drives PA8 (`FLASH_PWR`), unconnected since
  imutag-smps lost its flash load switch; `tag-breakout-base-l432-v1` has
  `TAG_MIRROR` on PB0 where the board routes it to PB1 (`PWR_IN_MIRROR`).
- **BitPresTag's `SWAP_I2C 1`** (`BitPresTag`, `BitPresTagMX25R`) drives the
  RTC correctly on a breakout base with SCL on PB6, and backwards on the
  BitPresTag board itself, which has SDA on PB6. Decide which hardware those
  targets are for. `CompassTagAT25Breakout` is the same, for a breakout.
- **Missing datasheets** in `hardware/BoardDesigns/libraries/datasheets/`:
  AK09940A, LIS2DU12 and STM32L431.
- **The stale `kicad` skill copy** in `hardware/.agents/skills/kicad/`: update
  it from the installed `kicad-happy` skill, or remove it.
- **Project skills** for repeated workflows: build, check, publish and confirm
  the site; regenerate the run-time tables; convert and view an old `.txt`
  log; regenerate board figures.
