---
description: >-
  The command-line tools that share Tag Monitor's library, from tag-info and
  tag-dwnld to tag-flash and dataprocessing, and what each one does.
---

# Command-Line Tools

The same library that Tag Monitor is built on also backs a set of command-line
tools. They do the same work without a graphical interface, which matters in
two places: during tag building, where each board is programmed, tested and
clock-set in turn, and in data processing, where a step belongs in a script
rather than in a person's hands.

| Tool | Purpose |
| --- | --- |
| `tag-info` | Report the tag's identity, firmware, state and configuration |
| `tag-test` | Set and check the real-time clock, run the self-test |
| `tag-start`, `tag-stop` | Start and stop logging |
| `tag-reset` | Stop a tag and erase completed log data |
| `tag-dwnld` | Download a finished log to text or SQLite |
| `tag-cal` | Stream raw samples for calibration |
| `tag-flash`, `base-flash` | Program a tag's firmware through its base; update a base's firmware |
| `tag-endurance` | Estimate a configuration's battery and storage life, with no tag attached |
| `dataprocessing` | Add derived sensor streams to a downloaded SQLite log |
| `tag-txt-import` | Convert old BitTag and PresTag `.txt` logs to SQLite |

[Command-line reference](https://tag-designs.github.io/software/user/cli/index.html){ .md-button }

Each tool's options and output are documented in the software documentation,
along with the data-download workflow.
