---
description: >-
  BitTag: an ultralight archival activity logger for songbirds, recording
  whether the bird was active each second, aggregated over up to five
  minutes, for most of a year.
---

# BitTag

BitTag records **when a bird is active**. Each second it decides whether the
bird moved, and it stores those decisions, either one bit per second or
counted over a minute to five minutes, in its own memory. It is the family
for questions about activity over a season: daily rhythms, the onset of
migration, nocturnal flights, and changes around breeding. It has been used
with captive and free-living birds to study circadian rhythms, activity
around migration and egg laying, and when migrating birds fly.

It is the simplest and longest-lived tag in the project, weighing about
0.64 g without its harness, and runs from a rechargeable coin cell of
5.5 mAh (230 mg) or 11 mAh (450 mg).

## How it detects activity

<div class="pure-g" markdown>

<div class="pure-u-2-3" markdown>

BitTag's accelerometer, an ADXL362, detects activity in hardware, sampling
acceleration about six times a second without waking the processor. A bird
sitting still feels a steady 1 g of gravity; what the detector watches for is
**change**.

The figure shows the two states. An inactive tag (a) stays inactive until the
change in acceleration exceeds the *active threshold* (b). An active tag stays
active until acceleration has stayed within the *inactive threshold* for a
set number of samples (d); each time the threshold is exceeded, the centre of
that range moves (c–d). Flight produces large, sustained changes, so it is
detected reliably at very little cost in energy.

The processor wakes only when the state changes, and from those changes
reconstructs which seconds were active.

</div>
<div class="pure-u-1-3 pa3" markdown>

![Activity detection: inactive and active states and the thresholds between them](../../../images/activity-monitor.png)

</div>

</div>

## Sensor, memory and clock

| Part | What it gives you |
| --- | --- |
| Accelerometer | Watches for movement about six times a second, in hardware, without waking the processor. The active and inactive thresholds are each set between 0.03 and 2 g, and an active period ends after 1 to 255 quiet samples in a row (8 by default, about 1.3 s). |
| Memory | The processor's own flash: about 10 days of one bit a second, 98 days of counts per minute, or 340 days of counts per five minutes. |
| Clock | A real-time clock accurate to ±1 ppm, about 3 seconds a month. |
| Also recorded | Battery voltage and processor temperature, alongside the activity. |

## What it records

| Log format | Each record holds |
| --- | --- |
| Activity bit per second | Whether the tag was active in that second |
| Activity count per minute | The number of active seconds in the minute, 0 to 60 |
| Activity count per four minutes | The number of active seconds, 0 to 240 |
| Activity count per five minutes (default) | The number of active seconds, 0 to 300 |

How faithfully the record follows the bird, as measured on a test stand:

- **Activity is counted in whole seconds.** A movement that starts and ends
  within one second counts zero, in every format.
- **The detector sees change, not motion.** Settling into a new posture is one
  short episode; the bird must keep moving to stay active.
- **The quiet-sample setting matters.** A workload active 20% of the time
  logged as 18.6% at the default of 8 samples, but as 4.8% at 1 sample,
  because each bout broke into fragments.

## How long it lasts

Battery life hardly depends on the log format: the current is set by the
accelerometer watching for movement, not by how often a record is stored. The
log format decides how soon the **memory** fills; the cell and how active the
bird is decide how soon the **battery** runs down. A deployment ends at
whichever comes first.

<!-- Copied from the BitTag run-time table in the software user guide's Tag
     Monitor page, which is generated from embedded/tags/BitTag/endurance.toml
     in the software repository. Update this when that table changes. -->

| Log format | Bird active | Battery, 5.5 mAh cell | Battery, 11 mAh cell | Memory |
| --- | --- | --- | --- | --- |
| Count per five minutes | 10% | 400–410 days | 800–820 days | 340 days |
| Count per five minutes | 20% | 360–370 days | 730–750 days | 340 days |
| Count per minute | 20% | 360–370 days | 730–750 days | 98 days |
| Count per five minutes, 1 quiet sample | 20% | 280–300 days | 560–590 days | 340 days |

Measured on firmware fw-v0.6. Battery figures use the cell's nominal
capacity, so they are an upper bound. Tag Monitor's **Run Time** estimate
gives the figures for any configuration.

## What the data looks like

<div class="grid" markdown>

<div markdown>

A BitTag record from several days of a robin's migration. The long flight on
November 12, and several shorter ones, stand out clearly; a GPS logger on the
same bird confirmed the migration. (Figure courtesy of Alex Jahn.)

</div>

<figure markdown>
  ![Activity of a robin over several days of migration](images/robin-migration.png)
  <figcaption>Robin migration</figcaption>
</figure>

<div markdown>

Activity is often read as an **actogram**: rows of 48-hour windows, each row
starting a day after the last, so every day appears twice, once on the right
of one row and again on the left of the next. Daily rhythms, and how they
shift, line up down the page. This one was made with the project's earlier
visualizer.

</div>

<figure markdown>
  ![A BitTag actogram](images/actogram.png)
  <figcaption>BitTag actogram</figcaption>
</figure>

</div>

## Using one

BitTag goes through the same steps as every tag: see
[Preparing Tags for Flight](../../../use/field/index.md).

| To find | See |
| --- | --- |
| The settings and what each changes | [Tag Monitor: BitTag](https://tag-designs.github.io/software/user/apps/tagmonitor.html#bittag) |
| The tables and units in a downloaded log | [Log format: BitTag](https://tag-designs.github.io/software/user/reference/sqlite-logs.html#bittag-bittag-le-and-bittagng) |
| The board, its components and measured power | [Hardware: BitTag](https://tag-designs.github.io/hardware/tags/bittag.html) |
| Full power measurements | [BitTag power results](https://tag-designs.github.io/software/developer/reference/embedded/tags/BitTag/design/power-results.html) |
