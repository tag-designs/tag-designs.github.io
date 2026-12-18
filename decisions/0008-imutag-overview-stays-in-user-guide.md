---
type: decision
status: accepted
summary: The IMUTag overview stays in the software user guide as the IMUTag data guide, and links to the project site for charging, configuring and calibrating.
---

# 0008. The IMUTag overview stays in the user guide

Date: 2026-12-17

## Context

The IMUTag overview (`software/host/docs/src/imutag-overview.md`) covers both
what IMUTag data means and how to deploy the tag, and the deployment steps now
live on the project site.

## Decision

Keep it in the software user guide as the guide to IMUTag data. Its
deployment section links to the project site's field and calibration pages
instead of repeating them. IMUTag charges, is configured and is downloaded on
the tagbase-lipo base; its DIP-switch modes are not for end users.
