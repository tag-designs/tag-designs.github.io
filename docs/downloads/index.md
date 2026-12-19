---
render_macros: true
description: >-
  The latest releases to download: the desktop and command-line tools, the
  tag firmware, and the design of the board each tag family builds now.
---

# Downloads

The latest release of each part of the project. This page is rebuilt every
day from the projects' GitHub releases, so it lists the newest without
anyone editing it.

## Desktop and command-line tools

Tag Monitor, the tag programmer, Tag View and the command-line tools, for
macOS, Windows and Linux:

{{ latest_software("host") }}

[First Setup](https://tag-designs.github.io/software/user/workflows/first-setup.html)
in the software user guide says which file to download and how to install it.
The link to the newest release is always
<https://github.com/tag-designs/software/releases/latest>.

## Tag firmware

The firmware image for every tag type, in one archive:

{{ latest_software("firmware") }}

The [Tag Programmer](https://tag-designs.github.io/software/user/apps/tagprogram.html)
page says how to program it onto a tag.

## Tag boards

The board each tag family builds now, and its latest release. Each release
holds the schematic, renders, a 3D model (STEP) and the board outline (DXF);
its page on GitHub lists all of them. Fabrication files are made from the
release when a board is ordered.

{{ production_boards() }}

Older boards and the experimental designs are on the
[hardware site](https://tag-designs.github.io/hardware/), and every release is
listed under the hardware repository's
[releases](https://github.com/tag-designs/hardware/releases).
