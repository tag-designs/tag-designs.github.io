---
type: decision
status: accepted
summary: How Tags Are Used opens with a figure of the five steps and one short paragraph per step, illustrated with photos of the devices and screenshots of the software, then gives each step in detail; its running example is a real BitTag on an American robin.
---

# 0009. How Tags Are Used opens with an overview and follows one real tag

Date: 2026-12-17

## Context

The first version of the page opened with too much detail and no context,
with a table of steps and where each happened.

## Decision

- Open with a figure of the five steps (charge, configure, put on bird,
  download, view data) and one short paragraph per step. **Photos show the
  devices; screenshots show the software.** Harness detail comes later.
- Then "The steps in detail", one section per step.
- The running example is a real tag: a BitTag that recorded an American
  robin's activity from April 2021 to April 2022, with its fall and spring
  migrations shown in Tag View. The data are Alex Jahn's, credited under each
  plot. The log was converted from `.txt` with `tag-txt-import`; the `.db3`
  is kept beside the original in the user's data folder.

## Alternatives considered

- A table of steps with where and when each happens. Rejected by the user.
- An invented example (a PresTag on a junco). Replaced by real data, which
  shows what the tags actually record.

## Consequences

- The Download step still lacks a Tag Monitor screenshot. Tracked in
  `TODO.md`.
