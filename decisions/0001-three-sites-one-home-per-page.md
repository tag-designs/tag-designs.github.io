---
type: decision
status: accepted
summary: The documentation is three sites, each published from the repository whose work it describes; every page has one home and the others link to it.
---

# 0001. Three sites, one home per page

Date: 2026-12-17

## Context

The project's documentation was spread over the project site and the sites of
the `hardware` and `software` repositories, with the same material in more
than one place, and copies that had drifted apart.

## Decision

Keep three separately published sites: the project site
(<https://tag-designs.github.io/>), the hardware site (`/hardware/`), and the
software user guide and developer docs (`/software/user/`,
`/software/developer/`). Each kind of page has one home, given by the table
"Which site a page belongs on" in this repository's `README.md`; the others
link to it rather than copy it.

## Alternatives considered

- **One combined site built from all three repositories.** Declined: each
  repository already publishes from its own CI, and the software user guide is
  also the help installed with the desktop tools, so it has to stand alone. A
  combined build and check in CI is still welcome.

## Consequences

- A page that moves leaves a redirect, because the other sites link to it.
- The hardware README and `software/docs/documentation-guide.md` summarize the
  ownership table and link to it.
