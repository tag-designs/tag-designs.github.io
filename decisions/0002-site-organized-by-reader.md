---
type: decision
status: accepted
summary: The project site is organized by reader into Learn, Use, Design and About; building tags is under Use, the deployment steps are common to every tag type, and experimental tags are their own branch under Learn.
---

# 0002. The project site is organized by reader

Date: 2026-12-17

## Context

The site mixed legacy pages, pages for researchers and pages for designers in
one flat navigation.

## Decision

- Four tabs: **Learn** (what tags are, the tag families), **Use** (getting,
  building and deploying tags), **Design** (architecture, custom tags), and
  **About**.
- **Building tags is under Use**, because researchers will assemble their own
  tags. Calibration is part of building, on its own page.
- **Preparing tags for flight is separate from building and common to every
  tag type**: charge, configure, harness, download and view, with the same
  tools. What differs by type is the configuration and the sensor data.
- **Experimental tags** (BitTagNG, CompassTag) are their own branch under
  Learn.

## Alternatives considered

- Keeping the flat navigation and adding pages to it. Declined: it was the
  cause of the problem.
