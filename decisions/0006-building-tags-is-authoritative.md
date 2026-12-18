---
type: decision
status: accepted
summary: Building Tags on the project site is the page to keep; the hardware site's Board Assembly page is a reference only until the user finishes merging it, and where the two disagree Building Tags wins.
---

# 0006. Building Tags is authoritative over Board Assembly

Date: 2026-12-17

## Context

Two pages describe assembling tags: Building Tags on the project site
(`docs/use/get-tags/tag-building.md`) and Board Assembly on the hardware site.

## Decision

Building Tags is the page to keep. The user is merging the Board Assembly
material into it by hand (the "To merge" section at its end). Until that is
finished, Board Assembly stays as a reference; where the two disagree,
Building Tags wins.

## Consequences

- Turn the hardware Board Assembly page into a stub that links to Building
  Tags, but **only after the user says Building Tags is finished**. Tracked
  in `TODO.md`.
