---
description: >-
  PresTag: an ultralight archival barometric pressure and temperature logger
  for songbirds, used to recover flight altitude and climb and descent
  profiles.
---

# PresTag

PresTag records **how high a bird is**. It samples barometric pressure and
temperature at a fixed period and stores them in its own memory. Pressure
converts to altitude, so a PresTag record is an altitude profile: how high
the bird flew, and when it climbed and descended.

It carries no accelerometer. A study that needs both altitude and activity
from one tag is what the [UIUC Tag](../../experimental/index.md), still
experimental, is for.

## Sensor, memory and clock

| Part | What it gives you |
| --- | --- |
| Pressure sensor | Absolute pressure from 260 to 1260 hPa; precision and accuracy below. |
| Temperature | From the pressure sensor, in steps of 0.01 °C; accurate to ±1.5 °C between 25 and 65 °C. |
| Memory | 4 MB of flash, holding about a million samples: a year at one sample every 30 s. High-resolution samples are larger, so the memory holds a fifth fewer. |
| Clock | A real-time clock accurate to ±1 ppm, about 3 seconds a month. |
| Also recorded | Battery voltage over the deployment. |

### Pressure precision and accuracy

Near sea level, 1 Pa of pressure is about 8 cm of altitude, and 1 hPa about
8 m.

**Precision**, how much one sample scatters, depends on the two pressure
options. Low-noise conversion lowers the sensor's own noise, and high
resolution keeps all its bits rather than rounding each sample to 1/16 hPa
(6.25 Pa).

| Conversion | Stored as | Scatter per sample | In altitude |
| --- | --- | --- | --- |
| Standard (default) | 1/16 hPa (default) | 4.4 Pa rms | about 35 cm |
| Standard | Full resolution | 4.3 Pa rms | about 35 cm |
| Low noise | 1/16 hPa | 2.8 Pa rms, in 6.25 Pa steps | about 22 cm, in 50 cm steps |
| Low noise | Full resolution | 1.85 Pa rms | about 15 cm |

These were measured on a PresTag at rest on a desk, one run for each
conversion mode. In standard conversion the sensor's noise dominates, so
keeping all the bits gains little; in low-noise conversion the rounding is as
large as the noise, so the two options are best used together.

**Accuracy**, how close a reading is to the true pressure, does not depend on
either option. From the sensor's datasheet:

| | Typical |
| --- | --- |
| Relative accuracy, 800–1100 hPa at 25 °C | ±2.5 Pa (±0.025 hPa) |
| Absolute accuracy, 860–1160 hPa at 25–65 °C | ±50 Pa (±0.5 hPa), about ±4 m |
| Absolute accuracy, 260–1260 hPa at 0–65 °C | ±100 Pa (±1 hPa), about ±8 m |
| Offset change with temperature | 0.75 Pa per °C |
| Long-term drift | 100 Pa (1 hPa) per year |
| Shift from soldering the sensor | ±50 Pa (±0.5 hPa) |

So a PresTag measures **changes** of altitude well, to tens of centimetres
over minutes to hours. **Absolute** altitude is good only to several metres,
and it also depends on the weather, which moves sea-level pressure by several
hPa from day to day: tie a record to a known altitude, such as the capture
site, or to a nearby weather station's pressure.

## What you set

The **sample period**, from 1 to 300 seconds (60 by default), is the main
setting: a shorter period gives a finer altitude track but fills the memory
and uses the battery faster. Two options trade battery and memory for
precision:

- **High-resolution pressure** costs memory but no battery.
- **Low-noise conversion** more than halves the sensor's noise, for about 50%
  more battery per sample.

The [precision table](#pressure-precision-and-accuracy) above shows what each
combination gives.

## How long it lasts

The sample period and the cell decide it. At periods shorter than about half
a minute the memory fills first, whichever cell is fitted; at longer periods
the 5.5 mAh cell runs down first.

<!-- Copied from the PresTag run-time table in the software user guide's Tag
     Monitor page, which is generated from embedded/tags/PresTag/endurance.toml
     in the software repository. Update this when that table changes. -->

| Setting | Battery, 5.5 mAh cell | Battery, 11 mAh cell | Memory |
| --- | --- | --- | --- |
| 60 s period (default) | 560–630 days | 1100–1300 days | 730 days |
| 30 s period | 340–370 days | 690–740 days | 360 days |
| 20 s period | 250–260 days | 500–520 days | 240 days |
| 20 s, high resolution | 250–260 days | 500–520 days | 190 days |
| 30 s, low noise | 240–250 days | 480–510 days | 360 days |
| 20 s, low noise | 170–180 days | 340–350 days | 240 days |

Measured on firmware fw-v0.9. Battery figures use the cell's nominal
capacity, so they are an upper bound. Tag Monitor's **Run Time** estimate
gives the figures for any configuration.

## Using one

PresTag goes through the same steps as every tag: see
[Preparing Tags for Flight](../../../use/field/index.md).

| To find | See |
| --- | --- |
| The period, the pressure sensor options, and what each costs | [Tag Monitor: PresTag](https://tag-designs.github.io/software/user/apps/tagmonitor.html#prestag) |
| The tables and units in a downloaded log | [Log format: PresTag](https://tag-designs.github.io/software/user/reference/sqlite-logs.html#prestag) |
| The board, its components and measured power | [Hardware: PresTag](https://tag-designs.github.io/hardware/tags/prestag.html) |
| Full power measurements | [PresTag power results](https://tag-designs.github.io/software/developer/reference/embedded/tags/families/PresTag/design/power-results.html) |
