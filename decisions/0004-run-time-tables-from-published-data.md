---
type: decision
status: accepted
summary: The family pages' run-time tables are rendered at build time from endurance-tables.json, which the software repository generates from its endurance files and publishes with the user guide; the site rebuilds weekly to pick up changes.
---

# 0004. Run-time tables come from published data

Date: 2026-12-17

## Context

The family pages' run-time tables were copied by hand from the software
repository and had drifted from the measured figures.

## Decision

The software repository's `tagcore` test `manual_tables_are_current_as_data`
writes `host/docs/src/data/endurance-tables.json` from the
`embedded/tags/*/endurance.toml` files, and the user guide publishes it at
`/software/user/data/endurance-tables.json`. This site's `main.py` macro
`endurance_table()` reads it at build time. `.github/workflows/pages.yml`
rebuilds every Monday as well as on every push, to pick up changed tables.

## Alternatives considered

- Hand-copied tables: they drifted.
- Rebuilding the site from a software CI trigger: more machinery than a weekly
  rebuild for one maintainer.

## Consequences

- The software user guide must be published before a site build that needs
  new tables; a strict build fails otherwise. `ENDURANCE_TABLES` points a
  build at a local copy.
- The hardware site's per-board run-time figures are still copied by hand.
