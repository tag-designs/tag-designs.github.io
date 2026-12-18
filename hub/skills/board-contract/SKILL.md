---
name: board-contract
description: Regenerate a board's contract from its KiCad schematic (hardware) and check the firmware's board file against it (software), when a schematic, the datasheet index or a firmware board file changes. Explains each finding and how to resolve it.
---

# Board contract: schematic to firmware

The decision is `tag-designs.github.io/decisions/0012-board-contracts.md`.
The hardware side is described in `hardware/BoardDesigns/REGENERATING.md`, and
the firmware side in "Checking a board against its hardware" in
`software/embedded/boards/tools/README.md`. Read those for detail. This skill
is the order of work.

## 1. Hardware: write the contract

From `hardware/`, with KiCad installed (the generator runs `kicad-cli`):

```sh
python3 BoardDesigns/kicad-helpers/board_contract.py <key>     # or --all
python3 BoardDesigns/kicad-helpers/board_contract.py --check   # no KiCad needed
```

- `<key>` is the design's table in `BoardDesigns/contracts.toml`. A new design
  needs an entry there. A base with two STM32s needs `mcu = "<ref>"` for the
  processor the firmware runs on.
- The generator lists any part with no datasheet, except passives. Add the
  datasheet to `BoardDesigns/libraries/datasheets/` and its part-number prefix
  to `index.toml`, then regenerate. A change to `index.toml` makes every
  contract stale, so use `--all`.
- A processor with no alternate-function table needs
  `kicad-helpers/af_tables/generate.py <part>` first.

## 2. Software: check the board file

From `software/`, against the contracts not yet published:

```sh
export BOARD_CONTRACTS=../hardware/docs/src/data/contracts
python3 embedded/boards/tools/check_board_contract.py embedded/boards/<board>           # findings
python3 embedded/boards/tools/check_board_contract.py --write embedded/boards/<board>   # hardware.md
```

What CI runs, on every board with a `hardware.json` (works in bash and zsh):

```sh
boards=(); for f in embedded/boards/*/hardware.json; do boards+=("${f%/hardware.json}"); done
python3 embedded/boards/tools/check_board_contract.py --check "${boards[@]}"
```

`<board>/hardware.json` names the contract. The boards tools README
has the table of boards and their designs.

## 3. Resolve each finding

- **error:** a pin the processor does not have, or a function that cannot
  work. Fix the board file.
- **warning, configured but not connected:** blank the pin's `"ID"` in
  `cfg/board-customizations.json` and keep its other settings. First check
  that no code uses the name (search for `LINE_<ID>` and `GPIO<port>_<ID>`).
- **warning, connected but left out:** name the pin after the schematic's net.
  Keep the settings the generator gave it while it was unnamed (see the old
  `generated/board.h`), unless the user wants them changed.
- **a deliberate difference:** add it under `"accepted"` in `hardware.json`,
  keyed by port, with the reason.
- **note:** usually a name that differs from the net. Change it only if asked.

Ask the user before changing a pin's mode, pull or level. It changes the
firmware.

## 4. Regenerate and prove nothing else changed

A board with committed generated files (`<board>/generated/`) regenerates
when the embedded build is configured with `-DREGENERATE_SOURCES=AUTO`.
Configure with `-DBUILD_HOST=OFF -DBUILD_HOST_DOCS=OFF -DBUILD_EMBEDDED=ON`, in
a build directory outside the source tree whose path has no spaces (fmpp
fails on one).

Build each target on the board from the pushed tree (a `git worktree`) and
from the edited one, and compare the `.bin` files. A rename should leave them
identical apart from the build stamp's `dirty=` flag. Report any other
difference before committing.

## 5. Publish

Use the `publish` skill: hardware first, then software once the hardware
site has deployed. CI checks against the published contracts.
