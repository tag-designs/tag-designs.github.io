---
type: decision
status: accepted
summary: The hardware, user guide and developer sites use the project site's logo, colours and tabs, are named "Tag Designs: ...", and have a first Project Home tab; the user guide's logo stays local because it is also the tools' installed help.
---

# 0005. The sibling sites share the look and lead back

Date: 2026-12-17

## Context

The hardware site looked different from the project site, and neither the
hardware nor the software sites linked back to the project site.

## Decision

Match fully. The hardware site, the software user guide and the developer docs
use the project site's logo and indigo palette, tabs across the top, names of
the form "Tag Designs: ...", and a first tab, **Project Home**, linking to
<https://tag-designs.github.io/>. On the hardware and developer sites the logo
links to the project site as well. The user guide's logo stays on its own
home, because the user guide is also the help installed with the desktop tools
(opened from disk by `tagapp-shell-rs`), and has to work as a standalone
manual. The hardware site's own "Tag Designs" section was renamed "Tag Boards".

The rule, and the three `mkdocs.yml` files it applies to, are in this
repository's `README.md`.

## Alternatives considered

- Links back only, keeping each site's own look. Declined by the user in
  favour of matching fully.
