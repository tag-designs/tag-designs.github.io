---
type: worklist
status: current
summary: Open work on the project site, and on the plan to make facts that cross repositories easier to find and keep current.
---

# Site Worklist

Delete an item when it is done.

## Site

- **Stub the hardware Board Assembly page** once Building Tags is finished:
  only after the user says so ([decision 0006](decisions/0006-building-tags-is-authoritative.md)).
- **A Tag Monitor screenshot for the Download step** on How Tags Are Used,
  beside the recovery photo ([decision 0009](decisions/0009-how-tags-are-used-overview-first.md)).
- **Weights for PresTag, UIUC Tag and IMUTag** on their family pages. Only
  BitTag's (about 0.64 g without harness) is recorded anywhere. Record a
  measured weight as `mass_g` and `mass_note` in `hardware/BoardDesigns/boards.toml`
  and render it with `board()`, as the sizes are.
- **Material for MkDocs reaches end of life on 2027-05-05.** Trial Zensical
  alongside MkDocs in CI before then.

## Across repositories

The plan in [decision 0010](decisions/0010-three-repositories-site-is-the-hub.md), after the hub:

- **Board contracts still to map** ([decision 0012](decisions/0012-board-contracts.md)):
  the daughter-card boards `IMUTagNandv1`, `IMUTagU375` and `Stop1Test`,
  whose processor is on the base, and `tag-base-c071-v1` on a Nucleo, need a
  contract that spans two schematics or none.
- **The stale `kicad` skill copy** in `hardware/.agents/skills/kicad/`: update
  it from the installed `kicad-happy` skill, or remove it.
- **A logic analyzer skill** ([decision 0013](decisions/0013-project-skills.md)):
  there is no procedure for capturing with the Saleae yet, only the hardware
  site's instruments page. Write the procedure in `software/docs/bench/`, then
  a skill that points to it.
- **`software/docs/bench/debugging-a-tag.md` names an `embedded-debugger` MCP
  server and skill** that are no longer installed. Reinstall them or update the
  page.
