---
description: >-
  How the tags work: the tag, base and host; power domains inside a tag; the
  tag life cycle; protocol buffers as the contract between firmware and host;
  and the path from flash to a SQLite log.
---

# System Architecture

A tag is a small STM32 data logger that records sensor data to flash. A host
computer talks to it through a USB base board, using messages defined with
protocol buffers, to configure it, start it, and download its log to a SQLite
file that the visualization tools read.

This page explains the design ideas behind that system. The current map of
the code, with links to where each part is documented, is the developer
documentation's
[System Overview](https://tag-designs.github.io/software/developer/reference/docs/architecture/overview.html).

## Tag, base and host

<figure markdown>
  ![A generic tag, its base board, and the host](images/genericsystem.svg)
  <figcaption>A generic tag, its base board, and the host</figcaption>
</figure>

A tag carries only what has to fly: a battery, a processor, a real-time
clock, sensors, storage, and a small array of contact pads. It has no
connector, no USB and no programming interface. Everything else needed to
charge, program, configure and measure a tag lives on a **base board** and is
shared by every tag rather than repeated on each.

The base holds the tag on spring-loaded pins against its contact pads. Its
processor emulates an ST-LINK programmer, so the host reaches the tag's
processor over its SWD debug port: the same path programs the firmware and
carries every exchange with a running tag. The
[hardware documentation](https://tag-designs.github.io/hardware/bases/index.html)
describes the bases and chargers.

## Inside a tag

<figure markdown>
  ![Power domains of a generic tag](images/tag-simple.svg)
  <figcaption>Power domains of a generic tag; dashed parts are optional</figcaption>
</figure>

A tag lives on a budget of about a microwatt, so its design starts from
**quiescent current**: what each part draws while nothing is happening.

- The **always-on** domain holds the parts that stay powered for the whole
  deployment: the processor, which spends nearly all its time asleep; the
  real-time clock, which keeps time and wakes it; and any sensors or flash
  whose quiescent current is low enough to leave on.
- The **switched** domain holds parts whose quiescent current is too high to
  leave on, such as some pressure sensors and flash memories. A load switch
  powers them only while they are in use.
- The **power** domain is the battery. On the coin-cell tags the supply
  follows the cell; IMUTag, which draws far more, has a regulator between its
  LiPo cell and everything else.

The processors are STM32L4 parts on the coin-cell tags and an STM32U3 on
IMUTag. The [tag designs](https://tag-designs.github.io/hardware/tags/index.html)
on the hardware site compare the boards and their measured power.

## The tag life cycle

<figure markdown>
  ![The tag life cycle](images/lifecycle.svg)
  <figcaption>The tag life cycle</figcaption>
</figure>

Every tag type follows the same life cycle, which is what lets one set of
tools work with all of them.

- An **erased** tag is IDLE. From there it can run its self-tests (TEST),
  and tags with a magnetometer can stream samples for calibration
  (CALIBRATE).
- **Start** writes a configuration to the tag and makes it **active**. It is
  CONFIGURED until its schedule starts, then RUNNING, and HIBERNATING during
  any period the schedule pauses it.
- A deployment ends **completed**: FINISHED when its schedule ends or it is
  stopped, ABORTED after an error. An unhandled fault ends in EXCEPTION.
- A completed tag keeps its data until it is downloaded and **erased**, which
  returns it to IDLE through RESET.

The configuration is kept in the processor's flash, and the tag's running
state survives the processor's deepest sleep in the real-time clock's backup
registers.

## Protocol buffers: one contract

Every message between host and tag (status, configuration, commands, and the
log data itself) is defined once, in a
[protocol buffer schema](https://tag-designs.github.io/software/developer/reference/proto/index.html).
The firmware compiles the schema with nanopb and the host with the standard
tools, so both sides always agree on what is exchanged.

The schema is what lets the system grow. A new tag type or sensor is added by
extending the definitions, and protocol buffers are designed so that old and
new versions of a message stay compatible. That matters here because a tag
may be in the field for most of a year: host software released in the
meantime must still configure and download the tags already flying.

The host and tag exchange these messages over SWD through the
[monitor](https://tag-designs.github.io/software/developer/reference/docs/shared/monitor-interface.html),
a channel between the host and the running firmware that works through the
processor's debug port.

## From flash to analysis

A tag keeps its configuration and a log of its state changes in the
processor's internal flash. Its sensor data goes to an external flash chip,
or to internal flash on tags without one, in fixed-size pages.

When the tag comes back, the host downloads those pages over the monitor and
writes them to a **SQLite** file: a single, self-describing database with the
tag's identity, configuration and calibration alongside its sensor tables.
[Tag View](https://tag-designs.github.io/software/user/apps/tagview.html) plots
it, and any language with a SQLite library can read it for analysis.

## Host software

The host software is built on one library, `tagcore`, that handles the USB
connection, the monitor, and writing logs. On top of it sit the desktop
applications (Tag Monitor, Tag Programmer, Tag Calibrator and Tag View) and
the command-line tools, which script the same operations. The current
applications are written in Rust; the earlier Qt applications are retired.

## Where to read more

| Topic | Documentation |
| --- | --- |
| The code as a whole, and where each part is documented | [System Overview](https://tag-designs.github.io/software/developer/reference/docs/architecture/overview.html) |
| Tag firmware: how the source is laid out | [Embedded source layout](https://tag-designs.github.io/software/developer/reference/embedded/design/source-layout.html) |
| Contracts shared by host and firmware: the schema, log formats, the monitor | [Shared contracts](https://tag-designs.github.io/software/developer/reference/docs/shared/index.html) |
| Host software, for a newcomer | [Host Software Guide](https://tag-designs.github.io/software/developer/reference/host/design/guide/index.html) |
| Why things are the way they are | [Decision records](https://tag-designs.github.io/software/developer/reference/docs/decisions/index.html) |
| Boards, bases, chargers and mechanical parts | [Hardware documentation](https://tag-designs.github.io/hardware/) |
