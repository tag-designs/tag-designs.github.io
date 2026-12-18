---
type: decision
status: accepted
summary: Keep hardware, software and the project site as three repositories, with no monorepo and no submodules; the project site repository is the hub, holding the project map (hub/AGENTS.md, linked into the parent folder) and the decisions that span repositories.
---

# 0010. Keep three repositories; the project site repository is the hub

Date: 2026-12-18

## Context

Information crosses repository boundaries (pin assignments, datasheets, board
facts, run-time figures), and agents often need more than one repository.
Two outside proposals suggested a monorepo or a submodule, an Obsidian-based
wiki, and staleness hooks.

## Decision

- **Keep three repositories.** Each publishes its own site at its own path,
  has its own release tags (`vX.Y`, `fw-vX.Y`) and its own CI. Information
  flows one way (hardware to software, both to the sites), which published,
  checked data handles without coupling the repositories.
- **The project site repository is the hub.** `hub/AGENTS.md` is the project
  map: repositories, how facts move between them, where decisions are, tools
  and checks. `hub/link-workspace.sh` links it into the parent folder as
  `CLAUDE.md` and `AGENTS.md`, so any agent session under the parent reads it.
  Cross-repository decisions are recorded in this folder.
- **No separate wiki.** The software repository's front matter, generated
  index and decision records are the model; extend them to the other
  repositories rather than add a fourth place to keep current.

## Alternatives considered

- **One repository.** Declined: it would break the per-repository site paths,
  release tags and CI for little gain, since one commit rarely needs to span
  hardware and software.
- **Hardware as a submodule of software.** Declined: submodule friction for a
  one-way dependency.
- **A fourth repository as the hub.** Cleaner in principle, but one more
  repository for one maintainer.
- **An Obsidian wiki with Obsidian plugins.** Declined for now: wikilinks break
  MkDocs and GitHub rendering, and ingesting datasheets into notes copies
  them. Obsidian remains usable as a viewer with relative links.
- **Pre-commit hooks flagging possibly stale pages.** Deferred: checks on
  generated data catch real drift, and blocking hooks for one person tend to
  be bypassed.

## Consequences

Planned next, in order: a generated catalogue of documents across the three
repositories; facts that cross repositories published as data and checked
(board facts, a datasheet index, pin maps); project skills for repeated
workflows.
