---
name: publish
description: Push committed work to main in the tag designs repositories (hardware, software, tag-designs.github.io) in dependency order, then confirm each repository's CI and the published data. Use only when the user has asked to push or publish.
---

# Publish to main

A push to `main` publishes, in all three public repositories. Push only what
the user asked to publish, and commit only when asked. Never force-push, and
never push anything from the private `data/` repository into a public one.

## 1. Decide the order

Facts flow from `hardware` to `software`, and from both to the site (the
table "How facts move between repositories" in `hub/AGENTS.md`). Push the
source before its readers, and let its deploy finish before pushing a reader
that checks against the published copy:

| What changed | Push first | Then |
| --- | --- | --- |
| Board contracts, board facts (`boards.json`), datasheets | `hardware` | `software` (its CI checks board files against the published contracts), then the site |
| Run-time tables (`endurance-tables.json`) | `software` | the site |
| Anything else | any order | |

## 2. Before each push

In each repository:

```sh
git fetch -q origin
git rev-parse main origin/main      # must be equal
git status --short                  # only what is meant to go
```

If `main` and `origin/main` differ, stop and tell the user. Do not merge or
rebase on your own. Leave the user's own uncommitted files out of commits.

Run the repository's checks first:

- **site:** the `site-check` skill.
- **hardware and software:** `../software/docs/tools/docs.py --root . check`
  from the repository root (`docs/tools/docs.py` in software), and whatever the
  change needs: `board_contract.py --check` in hardware, or the
  `board-contract` skill.

## 3. Push and watch

```sh
git push origin main
gh run list -b main -c "$(git rev-parse HEAD)"
gh run watch <run-id> --exit-status        # for each run listed
```

The runs:

- **hardware:** Documentation (`docs.yml`), which also checks contracts and
  board figures.
- **software:** Documentation (`docs.yml`, including "Check board files
  against the hardware") and Embedded reproducibility.
- **site:** Build and deploy Pages (`pages.yml`).

A run can take a few seconds to appear after the push.

## 4. Confirm what readers will see

When the push changed published data, fetch it after the deploy finishes and
check that the change is there:

- `https://tag-designs.github.io/hardware/data/boards.json`
- `https://tag-designs.github.io/hardware/data/contracts/<key>.json`
- `https://tag-designs.github.io/software/user/data/endurance-tables.json`

Only then push the repository that reads it.

## 5. Report

For each repository, give the commit hash and subject, and the result of each
run. If a run failed, quote the failing step's output, and do not push
dependent repositories.
