---
type: readme
status: current
summary: Decision records for the project sites and for the project as a whole, including decisions that span repositories.
---

# Decision Records

Decisions about the three documentation sites, about the project as a whole,
and any decision that spans repositories are recorded here. Decisions that
belong to one part of the software stay in `software/docs/decisions/`; hardware
design conventions are in `hardware/AGENTS.md`.

The format is the one in `software/docs/decisions/README.md`: a record is named
`NNNN-short-title.md`, numbered in the order written, says what was chosen,
what was rejected and why, and is frozen once written. When a later decision
replaces it, set its status to `superseded` with `superseded-by:`, and leave the
text alone.

| Record | Decision |
| --- | --- |
| [0001](0001-three-sites-one-home-per-page.md) | Three documentation sites, each published from the repository whose work it describes |
| [0002](0002-site-organized-by-reader.md) | The project site is organized by reader: Learn, Use, Design, About |
| [0003](0003-family-pages-for-users.md) | Tag family pages are for users; design detail lives on the hardware and developer sites |
| [0004](0004-run-time-tables-from-published-data.md) | Run-time tables come from the software repository's published data |
| [0005](0005-sibling-sites-share-the-look.md) | The sibling sites share the project site's look and lead back to it |
| [0006](0006-building-tags-is-authoritative.md) | Building Tags is authoritative over the hardware Board Assembly page |
| [0007](0007-uiuc-tag-is-a-family.md) | UIUC Tag is a tag family, not an experimental tag |
| [0008](0008-imutag-overview-stays-in-user-guide.md) | The IMUTag overview stays in the software user guide |
| [0009](0009-how-tags-are-used-overview-first.md) | How Tags Are Used opens with an overview and follows one real tag |
| [0010](0010-three-repositories-site-is-the-hub.md) | Keep three repositories; the project site repository is the hub |
| [0011](0011-board-facts-published-as-data.md) | Board facts are generated from the layouts and published as data |
| [0012](0012-board-contracts.md) | Firmware board files are checked against a contract from the schematic |
| [0013](0013-project-skills.md) | Repeated workflows are project skills that point to their procedures |
| [0014](0014-hardware-releases.md) | Hardware releases and orders (proposed) |
| [0015](0015-case-release-codes.md) | Case release codes and STEP files (proposed) |
| [0016](0016-board-codes-and-packages.md) | Board codes, and fab packages made from the release (proposed) |
