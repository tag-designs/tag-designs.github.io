---
description: >-
  Preparing tags for flight and getting the data back: charging, configuring,
  insulating and harnessing, recovering and downloading, and visualizing.
  The same steps and tools for every tag type.
---

# Preparing Tags for Flight

Every tag goes through the same cycle between deployments, whatever it
senses:

1. [**Charge**](charge.md) the battery, ahead of time: a coin cell needs two
   days on the charger.
2. [**Configure**](configure.md) the tag for the study: check it, set its
   clock, write its schedule and sensor settings, and start it.
3. [**Insulate and harness**](insulate-and-harness.md): cover the contacts
   and fit the [loop harness](harnesses/index.md).
4. [**Recover and download**](recover-and-download.md) the log when the bird
   comes back.
5. [**Visualize**](visualize.md) the data.

These steps assume finished tags. Building tags from boards, and calibrating
the tags that need it, is a separate job, done once per tag; see
[Get Tags](../get-tags/index.md).

These pages grew out of the BitTag field guide written by Jiawei Chen and Tim
Greives, and use its photographs.

## Equipment

The same equipment serves every tag type.

<div class="grid" markdown>

<div markdown>

**Charger.** The Multicharger holds one coin-cell tag and shows whether its
cell has reached charge voltage. Chargers can share power, so a bank of them
runs from one USB supply. IMUTag, which has a LiPo cell, charges on its
base instead.

</div>

![A bank of three chargers](images/image30.jpg)

<div markdown>

**Base.** A base connects one tag to a computer over USB. Every exchange with
a tag goes through it: checking, configuring, starting, stopping and
downloading. IMUTag uses the tagbase-lipo base, which also charges it.

</div>

![A base with a tag in its holder](images/image38.jpg)

<div markdown>

**Tag Monitor and Tag View.** Tag Monitor checks, configures, starts, stops
and downloads a tag through the base. Tag View plots the downloaded log. Both
are in the [software release](https://tag-designs.github.io/software/user/).

</div>

<div markdown>

**Supplies.** Mini-USB cables for the chargers and base; 3 mm Kapton tape and
4 mm wooden stirring sticks to insulate the contacts; elastic thread for
harnesses; small, sharp scissors.

</div>

</div>

## What differs by tag type

The steps and the tools are the same for every tag. What differs is what you
set when you configure a tag, and what comes back in its log.

| Tag | Settings beyond the schedule | What the log holds | Cell |
| --- | --- | --- | --- |
| [BitTag](../../learn/tags/bittag/index.md) | Log format (how activity is aggregated), activity wakeup | Activity, aggregated from one bit per second; voltage; temperature | Coin |
| [PresTag](../../learn/tags/prestag/index.md) | Sample period, pressure sensor | Pressure and temperature; voltage | Coin |
| [UIUC Tag](../../learn/tags/uiuctag/index.md) | Activity wakeup | Activity in 20 s parts of each minute, and pressure and temperature once a minute; voltage | Coin |
| [IMUTag](../../learn/tags/imutag/index.md) | Start delay in place of a schedule; IMU rates and ranges | Acceleration, rotation, magnetic field, pressure, temperature | LiPo, charged on the tagbase-lipo base |
| [CompassTag](../../learn/experimental/index.md) | None | Activity; acceleration and magnetic field, giving heading | Coin |
| [BitTagNG](../../learn/experimental/index.md) | Activity wakeup | Activity, as BitTag | Coin |

For each tag type's settings, see Tag Monitor's
[settings by tag type](https://tag-designs.github.io/software/user/apps/tagmonitor.html#settings-by-tag-type).
For each log's tables and units, see the
[SQLite log format](https://tag-designs.github.io/software/user/reference/sqlite-logs.html).
