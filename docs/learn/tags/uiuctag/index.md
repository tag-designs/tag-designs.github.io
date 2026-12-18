---
render_macros: true
description: >-
  UIUC Tag: an ultralight archival logger for songbirds that records activity
  and barometric pressure together, once a minute, for about a year.
---

# UIUC Tag

<figure class="float-right" style="width: 150px;" markdown>
![UIUC Tag board, top side, rendered from its layout](https://tag-designs.github.io/hardware/images/boards/UIUCTag-top.png)
<figcaption>UIUCTag, 19&nbsp;×&nbsp;10&nbsp;mm. <a href="https://tag-designs.github.io/hardware/tags/uiuctag.html">Board design</a></figcaption>
</figure>

The UIUC Tag records **when a bird was active and how high it was**, on one
board. It combines a BitTag's activity accelerometer with a pressure sensor
about ten times quieter than PresTag's, and logs both once a minute. An active
period can then be read alongside the altitude profile that went with it,
rather than inferred from it.

The board is 19 × 10 mm and 0.4 mm thick, slightly larger than BitTag's, and
runs from the same rechargeable coin cells.

## Sensors, memory and clock

| Part | What it gives you |
| --- | --- |
| Accelerometer | An ADXL362 in its wake-up mode, as on BitTag: it detects movement above a threshold, and the tag counts the seconds it was active. |
| Pressure sensor | A Bosch BMP585: absolute pressure from 300 to 1250 hPa, with a scatter of about 0.41 Pa (3 cm of altitude) per reading. See [pressure sensors compared](../index.md#pressure-sensors-compared) for its accuracy. |
| Temperature | From the pressure sensor, accurate to about ±0.55 °C. |
| Memory | 4 MB of flash, holding one record a minute for 364 days. |
| Clock | A real-time clock accurate to ±1 ppm, about 3 seconds a month. |
| Also recorded | Battery voltage, every 32 minutes. |
| Cell | A rechargeable coin cell: 5.5 mAh (230 mg) or 11 mAh (450 mg). |

## What it records

One record a minute, holding:

- **Activity**, as the share of each 20 s third of the minute that the tag was
  active: three values a minute, from 0 to 100%.
- **Pressure**, in hPa, and **temperature**, one reading each.

A reading that failed leaves a gap rather than a made-up value. The tables and
units of a downloaded log are in the
[log format](https://tag-designs.github.io/software/user/reference/sqlite-logs.html#uiuctag).

## What you set

The schedule, and two activity settings:

- **Wakeup Threshold**, 0.20 to 0.70 g in steps of 0.05 g: a change from the
  accelerometer's resting reading larger than this counts as activity.
- **Inactivity Samples**, 3 to 12 (default 8, about 1.3 s): how many samples in
  a row must stay within the threshold before the tag counts as inactive. On
  BitTag, with the same accelerometer, too few samples broke sustained movement
  into fragments and under-recorded it, so keep the default unless you have a
  reason not to.

There is no pressure period to set: pressure is read once a minute, with the
activity.

## How long it lasts

About a year. The memory holds a year of records whatever the bird does, so on
the 11 mAh cell the memory ends a deployment; on the 5.5 mAh cell the battery
ends it first, sooner the more active the bird.

{{ endurance_table("UIUCTag", drop=["Current while logging"]) }}

Tag Monitor's **Run Time** estimate gives the figures for any configuration.

## Using one

The UIUC Tag goes through the same steps as every tag: see
[Preparing Tags for Flight](../../../use/field/index.md). Its pressure sensor
needs a 3 mm end cap when the tag is built; see
[Building Tags](../../../use/get-tags/tag-building.md).

| To find | See |
| --- | --- |
| Each activity setting | [Tag Monitor: UIUCTag](https://tag-designs.github.io/software/user/apps/tagmonitor.html#uiuctag-and-bittag-ng) |
| The tables and units in a downloaded log | [Log format: UIUCTag](https://tag-designs.github.io/software/user/reference/sqlite-logs.html#uiuctag) |
| The board, its components and measured power | [Hardware: UIUC Tag](https://tag-designs.github.io/hardware/tags/uiuctag.html) |
| Full power measurements | [UIUCTag power results](https://tag-designs.github.io/software/developer/reference/embedded/tags/UIUCTag/design/power-results.html) |
