---
description: >-
  How a tag is used in a study: charge it, configure it, put it on the bird,
  download its data once the bird is recaptured, and view it.
---

# How Tags Are Used

A tag records to its own memory and sends nothing while it is on the bird, so
its data comes back only when the bird is caught again. Using one comes down
to five steps, the same for every tag type.

![Five steps in a row: 1 Charge on the Multicharger, 2 Configure in Tag Monitor, 3 Put on bird with a harness, 4 Download with Tag Monitor, 5 View data in Tag View. Steps 3 and 4 are bracketed: the tag records on the bird for months.](images/steps.svg)

<div class="grid" markdown>

<div markdown>

**1. Charge.** Each tag runs from a tiny rechargeable cell, which is charged
full before the tag is used. Coin-cell tags charge on the Multicharger, and a
bank of chargers runs from one USB supply.

</div>

![A bank of three Multichargers on a clear stand](../../use/field/images/image30.jpg)

<div markdown>

**2. Configure.** The tag sits in a base connected to a computer. Tag Monitor
sets its clock, tells it what to record and when, and starts it. Here a BitTag
is set to count activity every five minutes until its memory is full, and Tag
Monitor estimates how long its battery and memory will last.

</div>

![A base with a tag in its holder, connected by USB](../../use/field/images/image38.jpg)

</div>

![Tag Monitor's Configuration tab for a BitTag: run-time estimate, logging schedule, and activity count per five minutes selected](images/tagmonitor-bittag-configuration.png)

<div class="grid" markdown>

<div markdown>

**3. Put on bird.** The tag is fitted with a small harness and rides on the
bird's back, under its feathers, recording for months.

</div>

![A dark-eyed junco held in the hand, seen from above, with a tag on its back](images/junco-with-tag.jpg)

<div markdown>

**4. Download.** When the bird is caught again, the harness is cut away and the
tape covering the tag's contacts lifted off. The tag goes back into a base,
and Tag Monitor downloads its data: the whole log, copied into one file.

</div>

![A recovered tag held in the fingers while a wooden stick lifts the tape off its contacts, with a base in the background](../../use/field/images/image45.png)

</div>

*Photos of the charger, the base and a recovered tag: BitTag field guide,
Jiawei Chen and Tim Greives. Junco: Adam Fudickar.*

**5. View data.** Tag View plots the log against time. Here is what one BitTag
brought back: it recorded an American robin's activity every five minutes for
almost a year, from April 2021 to April 2022. Most days look alike, active
from dawn to dusk and still at night. The migrations stand out. On the evening
of 18 November 2021 the robin took off and was active almost without a break
for nearly eleven hours, landing before dawn.

![Tag View plot of the robin's activity from 17 to 21 November 2021, with an unbroken block at 100 percent through the night of 18 to 19 November](images/robin-fall-migration.png)

*The fall migration: an ordinary day and night on 17 and 18 November, then a
night of continuous flight.* Data: Alex Jahn.

In spring it flew north in stages, in three flights from 3 to 5 March 2022.

![Tag View plot of the robin's activity from 2 to 6 March 2022, with three blocks at 100 percent on successive days](images/robin-spring-migration.png)

*The spring migration: three flights in three days, with ordinary activity in
between.* Data: Alex Jahn.

## The steps in detail

The sections below take each step in turn, with the robin's tag as the
example. Putting the tag on the bird and getting it back are covered
separately, as preparing it for flight and recovering it.

### Charge

Every tag runs from a small rechargeable cell, which has to be full before the
tag is configured. Coin-cell tags charge on the Multicharger; IMUTag charges
on its base.

*In the example*, the BitTag's coin cell had to last as long as possible, so
the tag was charged in full before it was configured. On the Multicharger its
light turns green within hours, but a coin cell is not full until it has been
held at that voltage for another 48 hours.

[How to charge a tag](../../use/field/charge.md)

### Configure

Configuring sets the tag's clock, writes the study's schedule and sensor
settings to it, and starts it. It is done in Tag Monitor, with the tag seated
in a base connected to a computer. Tag Monitor estimates how long the battery
and the memory will last for the settings chosen, and warns if either would
run out before the schedule ends.

*In the example*, the BitTag was started on 19 April 2021 with no end date, so
it would log until its battery ran out. It recorded how active the robin was
in each five minutes, as a percentage, the default. A count every minute would
have filled its memory in about three months; at five minutes both the battery
and the memory last about a year. All times on the tag are in UTC.

[How to configure a tag](../../use/field/configure.md)

### Prepare for flight

A configured tag is insulated straight away: a strip of Kapton tape covers
the contacts, so nothing can short them. It is then fitted with a leg-loop
harness of elastic thread and put on the bird. The tag rides on the bird's
back, under its feathers.

*In the example*, the tag went on an American robin. A robin is larger than a
junco, so it needs a larger harness, but the tag and the way it is fitted are
the same.

[How to insulate a tag and fit the harness](../../use/field/insulate-and-harness.md)

### Recover

When the bird is caught again, the harness is cut away and the tape lifted
off the contacts with a wooden stick. Only recovered tags give data, so plan
the number of tags with recapture in mind.

*In the example*, the robin was caught again on 4 April 2022. The tag had
logged for 347 days and stopped two days earlier, on 2 April, when its battery
ran low; everything it recorded up to then was still in its memory.

[How to recover a tag](../../use/field/recover-and-download.md)

### Download data

Back at the computer, Tag Monitor downloads the tag's whole log into one
SQLite file. The data stays on the tag until it is erased, so the tag is
erased for its next use only once the file is safely copied.

*In the example*, the log came off in 2022 as a text file, the format the
software wrote then, and has since been converted to `.db3` with
[`tag-txt-import`](https://tag-designs.github.io/software/user/cli/tag-txt-import.html).
A tag downloaded today comes off as a `.db3` file directly.

[How to download the data](../../use/field/recover-and-download.md#download-the-data)

### View data

Tag View opens a downloaded file and plots what is in it against time. It
recognizes the tag type from the file, so there is nothing to set up, and
alongside the raw readings it derives views from them, such as altitude from
pressure on a tag that records it. The same file opens in R, Python or any
tool that reads SQLite, for the analysis itself.

*In the example*, the plots in the overview above come from the robin's file:
Tag View showing the five-minute activity counts for the days around each
migration.

[How to view the data](../../use/field/visualize.md)
