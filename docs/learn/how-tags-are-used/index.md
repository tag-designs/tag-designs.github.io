---
description: >-
  How a tag is used in a study: charge it, configure it, prepare it for
  flight, recover it, download its data and view it.
---

# How Tags Are Used

A tag records to its own memory and sends nothing while it is on the bird, so
its data comes back only when the bird is caught again. Using one comes down
to six steps: **charge** the tag, **configure** what it will record,
**prepare it for flight** and fit it to the bird, **recover** it, **download**
its data and **view** it. The steps are the same for every tag type, and so
are the tools: a charger, a base that connects a tag to a computer, Tag Monitor
and Tag View.

To make the steps concrete, this page follows one real tag through them: a
BitTag that recorded an American robin's activity for almost a year, from
April 2021 to April 2022, including both of its migrations. The data are Alex
Jahn's.

## Charge

Every tag runs from a small rechargeable cell, which has to be full before the
tag is configured. Coin-cell tags charge on the Multicharger; IMUTag charges
on its base.

*In the example*, the BitTag's coin cell had to last as long as possible, so
the tag was charged in full before it was configured. On the Multicharger its
light turns green within hours, but a coin cell is not full until it has been
held at that voltage for another 48 hours.

[How to charge a tag](../../use/field/charge.md)

## Configure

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

## Prepare for flight

A configured tag is insulated straight away: a strip of Kapton tape covers
the contacts, so nothing can short them. It is then fitted with a leg-loop
harness of elastic thread and put on the bird. The tag rides on the bird's
back, under its feathers.

![A dark-eyed junco held in the hand, seen from above, with a tag on its back](images/junco-with-tag.jpg){ width="480" }

*A dark-eyed junco wearing a tag. The label on top identifies the tag.* Photo:
Adam Fudickar.

*In the example*, the tag went on an American robin. A robin is larger than a
junco, so it needs a larger harness, but the tag and the way it is fitted are
the same.

[How to insulate a tag and fit the harness](../../use/field/insulate-and-harness.md)

## Recover

When the bird is caught again, the harness is cut away and the tape lifted
off the contacts with a wooden stick. Only recovered tags give data, so plan
the number of tags with recapture in mind.

*In the example*, the robin was caught again on 4 April 2022. The tag had
logged for 347 days and stopped two days earlier, on 2 April, when its battery
ran low; everything it recorded up to then was still in its memory.

[How to recover a tag](../../use/field/recover-and-download.md)

## Download data

Back at the computer, Tag Monitor downloads the tag's whole log into one
SQLite file. The data stays on the tag until it is erased, so the tag is
erased for its next use only once the file is safely copied.

*In the example*, the log came off in 2022 as a text file, the format the
software wrote then, and has since been converted to `.db3` with
[`tag-txt-import`](https://tag-designs.github.io/software/user/cli/tag-txt-import.html).
A tag downloaded today comes off as a `.db3` file directly.

[How to download the data](../../use/field/recover-and-download.md#download-the-data)

## View data

Tag View opens a downloaded file and plots what is in it against time. It
recognizes the tag type from the file, so there is nothing to set up, and
alongside the raw readings it derives views from them, such as altitude from
pressure on a tag that records it. The same file opens in R, Python or any
tool that reads SQLite, for the analysis itself.

*In the example*, most days look alike: the robin is active from dawn to dusk
and still at night. Its migrations stand out. On the evening of 18 November
2021 it took off at 22:35 UTC and was active almost without a break for nearly
eleven hours, until it landed at 09:25 the next morning, before dawn.

![Tag View plot of the robin's activity from 17 to 21 November 2021, with an unbroken block at 100 percent through the night of 18 to 19 November](images/robin-fall-migration.png)

*The fall migration: an ordinary day and night on 17 and 18 November, then a
night of continuous flight.* Data: Alex Jahn.

In spring it flew north in stages, in three flights from 3 to 5 March 2022, of
about seven and a half, five and two and a half hours.

![Tag View plot of the robin's activity from 2 to 6 March 2022, with three blocks at 100 percent on successive days](images/robin-spring-migration.png)

*The spring migration: three flights in three days, with ordinary activity in
between.* Data: Alex Jahn.

[How to view the data](../../use/field/visualize.md)
