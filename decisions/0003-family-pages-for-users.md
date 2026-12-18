---
type: decision
status: accepted
summary: Each tag family page tells users what the tag senses and stores, its size and its run time against battery and settings; design detail and full performance data live on the hardware site and in the developer docs.
---

# 0003. Tag family pages are for users

Date: 2026-12-17

## Context

Family pages had grown to hold design detail that users do not need and
designers already find elsewhere.

## Decision

A family page on the project site gives a user: what the tag records, its
sensors and memory with their accuracy, its size, and its run time against
battery and settings. It opens with the board's render, linked from the
hardware site, and the board's size (added 2026-12-18). Board design detail
belongs on the hardware site; full performance data belongs with the
measurements in the developer docs.

## Alternatives considered

- One page per family holding everything. Declined: it serves neither
  reader well, and it copies material whose home is elsewhere.
