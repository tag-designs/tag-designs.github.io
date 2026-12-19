---
type: decision
status: accepted
summary: Repeated workflows are packaged as Claude Code project skills, each in the repository whose files it changes; skills that span repositories live in the hub and are linked into the others; every skill points to the procedure document that owns the detail rather than repeating it.
---

# 0013. Repeated workflows are project skills that point to their procedures

Date: 2026-12-18

## Context

The plan in [0010](0010-three-repositories-site-is-the-hub.md) ended with
project skills for repeated workflows. Most were already documented in their
owner's repository, or carried by a task script: designing and reviewing
boards, board figures and contracts, tag cases, bringing a board up in the
firmware, the run-time tables, converting old text logs, measuring current
with the Joulescope, debugging and capturing a tag, the activity stand,
releasing firmware, and building and checking the site.

An agent still had to find the right document, and its order of work, each
time. Several steps were easy to get wrong across repositories: pushing in
dependency order, waiting for a deploy before pushing a reader of its data,
and keeping recordings out of public repositories.

Claude Code looks for project skills in `.claude/skills/<name>/SKILL.md`, in
the folder where a session starts and in each parent up to the repository
root. It does not reach the parent folder that holds the repositories, and it
follows a symlink for a skill's directory.

## Decision

- **A skill lives in the repository whose files it changes**, in that
  repository's committed `.claude/skills/`:
  - site: `site-check`;
  - software: `board-bringup`, `runtime-tables`, `txt-log`, `power-measure`,
    `logic-analyzer`, `debug-tag`, `activity-stand`, `firmware-release`,
    `release-signing`;
  - hardware: `board-design`, `design-review`, `board-figures`, `tag-case`,
    `fab-orders`, `board-release` (added with decision 0016).
- **A skill that spans repositories lives in the hub**, in
  `hub/skills/`: `publish` (push in dependency order and confirm CI and the
  published data) and `board-contract` (schematic to contract to checked
  board file).
  - This repository links each one into its own `.claude/skills/` with a
    committed relative symlink.
  - `hub/link-workspace.sh` links them into the sibling repositories, and
    lists the links in each one's `.git/info/exclude`. They are not
    committed: a repository cloned on its own has no hub to point at.
- **A skill is an entry point, not a copy.** It gives the order of work and
  the rules that are easy to break, and names the procedure document that
  owns the detail (`power-testing.md`, `REGENERATING.md` and so on). When a
  procedure changes, its skill changes only if the order or a rule did.
- **Skills name no machine's paths.** Build directories are "outside the
  source tree"; the user's own instructions say where.
- `docs.py` treats `SKILL.md` like `AGENTS.md`: it is not an indexed
  document, but its links are checked.

## Consequences

- A session started in any of the three repositories sees its own skills and
  the two hub skills, once `link-workspace.sh` has run.
- Claude Code's documentation does not say what a session started in the
  parent folder, which is not a repository, sees. Start sessions in a
  repository.
- A workflow with no procedure document has no skill until one is written.
  The logic analyzer is the first such case; it is in `TODO.md`.
