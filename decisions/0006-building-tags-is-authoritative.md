---
type: decision
status: accepted
summary: Building Tags on the project site is the page to keep, and where it and the hardware site's Board Assembly page disagreed Building Tags won; since 2026-12-23 Board Assembly only points to it.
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
  Tags, but **only after the user says Building Tags is finished**.

## Outcome

2026-12-23: the user declared Building Tags finished, dropped the "To
merge" section and its work-in-progress warning, and asked for the stub.
Board Assembly on the hardware site now only points to Building Tags; the
BitTag procedure it held is in the hardware repository's history.
