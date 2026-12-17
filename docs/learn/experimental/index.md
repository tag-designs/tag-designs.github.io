---
description: >-
  Experimental tags: BitTagNG, CompassTag and the UIUC Tag, boards that have
  been fabricated and measured but are not yet ready to deploy.
---

# Experimental Tags

These boards have been fabricated and exercised on the bench, but are not yet
ready for a study. Each extends one of the [tag families](../tags/index.md)
with a different sensor or more memory. They are listed here so you can see
where the project is heading. Until a board moves into the families, expect its
design, firmware and data format to change.

| Tag | Builds on | Adds | Board design |
| --- | --- | --- | --- |
| BitTagNG | BitTag | 4 MB of external flash, so a deployment is limited by the battery rather than by memory | [BitTagNG](https://tag-designs.github.io/hardware/tags/bittagng.html) |
| CompassTag | BitTag | A magnetometer, so the tag records heading and orientation as well as movement | [CompassTag](https://tag-designs.github.io/hardware/tags/compasstag.html) |
| UIUC Tag | BitTag and PresTag | Activity and pressure on one board, logged once a minute for about a year, with a pressure sensor about ten times quieter than PresTag's ([compared](../tags/index.md#pressure-sensors-compared)) | [UIUC Tag](https://tag-designs.github.io/hardware/tags/uiuctag.html) |

Tag Monitor already configures all three, and Tag View plots their logs; see
the [software user guide](https://tag-designs.github.io/software/user/).
