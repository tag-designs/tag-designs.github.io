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

To make the steps concrete, this page follows one example through them:
a BitTag fitted to a dark-eyed junco to record when it is active through a
winter.

## Charge

Every tag runs from a small rechargeable cell, which has to be full before the
tag is configured. Coin-cell tags charge on the Multicharger; IMUTag charges
on its base.

*In the example*, the BitTags go on the Multicharger two days before they are
needed. Each light turns green within hours, but a coin cell is not full until
it has been held at that voltage for another 48 hours.

[How to charge a tag](../../use/field/charge.md)

## Configure

Configuring sets the tag's clock, writes the study's schedule and sensor
settings to it, and starts it. It is done in Tag Monitor, with the tag seated
in a base connected to a computer. Tag Monitor estimates how long the battery
and the memory will last for the settings chosen, and warns if either would
run out before the schedule ends.

*In the example*, the BitTags log from 1 November to 31 March, counting the
active seconds in every five minutes, the default. Times are set in UTC. A
count every minute would fill the memory in about three months, before the end
of March; at five minutes the run-time estimate shows both the battery and the
memory lasting well past March, so each tag is started, and Tag Monitor shows
it waiting for 1 November.

[How to configure a tag](../../use/field/configure.md)

## Prepare for flight

A configured tag is insulated straight away: a strip of Kapton tape covers
the contacts, so nothing can short them. It is then fitted with a leg-loop
harness of elastic thread and put on the bird. The tag rides on the bird's
back, under its feathers.

![A dark-eyed junco held in the hand, seen from above, with a tag on its back](images/junco-with-tag.jpg){ width="480" }

*A dark-eyed junco wearing a tag. The label on top identifies the tag.* Photo:
Adam Fudickar.

*In the example*, each BitTag is taped as soon as it is started, and given a
harness of about 42 to 44 mm, the size commonly used on juncos.

[How to insulate a tag and fit the harness](../../use/field/insulate-and-harness.md)

## Recover

When the bird is caught again, the harness is cut away and the tape lifted
off the contacts with a wooden stick. Only recovered tags give data, so plan
the number of tags with recapture in mind.

*In the example*, the juncos are recaptured in April. The tags reached the end
of their schedule on 31 March and stopped logging.

[How to recover a tag](../../use/field/recover-and-download.md)

## Download data

Back at the computer, Tag Monitor downloads the tag's whole log into one
SQLite file. The data stays on the tag until it is erased, so the tag is
erased for its next use only once the file is safely copied.

*In the example*, each BitTag's winter of activity counts comes off as one
`.db3` file per tag.

[How to download the data](../../use/field/recover-and-download.md#download-the-data)

## View data

Tag View opens a downloaded file and plots what is in it against time. It
recognizes the tag type from the file, so there is nothing to set up, and
alongside the raw readings it derives views from them, such as altitude from
pressure on a tag that records it. The same file opens in R, Python or any
tool that reads SQLite, for the analysis itself.

*In the example*, Tag View plots each junco's activity through the winter, five
minutes at a time: when it woke and went to roost each day, and how that
shifted from November to March.

[How to view the data](../../use/field/visualize.md)
