---
description: >-
  IMUTag: an ultralight archival inertial logger for songbirds, recording
  acceleration, rotation, magnetic field and pressure at up to 1600 Hz to
  resolve individual wingbeats.
---

# IMUTag

IMUTag records **how a bird moves**. It stores acceleration, rotation rate,
magnetic field, barometric pressure and temperature fast enough to resolve
individual wingbeats, which makes it the family for questions about flight
itself (takeoff, flapping, gliding, landing) rather than activity over a
season.

Like every tag here it is archival: no radio and no position fix, and the
bird must be recaptured to get the data.

## Sensors, memory and clock

| Part | Range | Resolution | Noise and accuracy |
| --- | --- | --- | --- |
| Accelerometer, 3 axes | ±2 to ±16 g, selectable | 0.06 mg per step at ±2 g, up to 0.49 mg at ±16 g | About 1.2 mg rms at 400 Hz; offset ±12 mg typical |
| Gyroscope, 3 axes | ±125 to ±4000 °/s, selectable | 4.4 to 140 m°/s per step, by range | Offset ±1 °/s typical |
| Magnetometer, 3 axes | ±2000 µT | About 0.1 µT | 190–450 nT rms; offset ±2 µT after calibration, ±25 µT before |
| Pressure | 300–1250 hPa | 0.016 Pa | 0.41 Pa rms at the current ×4 oversampling (0.08–0.78 Pa across the sensor's settings); ±6 Pa relative; ±30 Pa absolute before soldering, up to ±75 Pa after; drifts up to ±10 Pa a year |
| Temperature | −40 to +85 °C | 0.01 °C | ±0.5 °C |
| Clock | — | About 1 ms | ±1 ppm, about 4 ms of drift per hour |

**Memory** is 2 Gbit (256 MiB) of flash: about 55 hours at 100 Hz, halving
with every doubling of the sample rate.

Two consequences for planning:

- **Choose the range by what would clip, not by resolution.** The sensors'
  own noise is about ten times the step size, so a wider range costs almost
  nothing in precision, and a clipped wingbeat peak cannot be recovered.
- **Pressure is the precise channel for altitude.** Its noise is about 3 cm
  of altitude, and changes over seconds to minutes are good to about half a
  metre; absolute altitude is good only to several metres, and the weather
  moves it more than that. Its pressure sensor is about ten times quieter
  than PresTag's; see [pressure sensors compared](../index.md#pressure-sensors-compared).

## What it records

| Record | Rate |
| --- | --- |
| Acceleration and rotation | The sample rate: 100, 200, 400, 800 or 1600 Hz |
| Magnetic field and pressure | One tenth of the sample rate |
| Temperature | Once per stored page |

The magnetometer and pressure sensor run ten times slower: they cost current,
and they change more slowly than a wingbeat does.

Each tag's magnetometer is [calibrated](../../../use/get-tags/calibration.md)
once, before its first deployment; without calibration the heading cannot be
recovered.

What the record does not yet give you directly matters when planning a study.
Orientation can be computed from the record, but no tool computes it yet.
Horizontal position cannot be reconstructed from these sensors; altitude can.
The [IMUTag overview](https://tag-designs.github.io/software/user/imutag-overview.html#6-what-isnt-there-yet)
explains both.

## How long it lasts

**Hours, not months.** IMUTag records continuously from when it is started,
after a delay of up to two hours, until it is stopped or its memory or battery
runs out. Below about 240 Hz the 12 mAh cell runs down first; above it the
memory fills first, and a larger cell buys nothing.

<!-- Copied from the IMUTag run-time table in the software user guide's Tag
     Monitor page, which is generated from
     embedded/tags/IMUTagNandBmp581/endurance.toml in the software repository.
     Update this when that table changes. -->

| Sample rate | Battery, 12 mAh cell | Battery, 20 mAh cell | Memory |
| --- | --- | --- | --- |
| 100 Hz (default) | 27 h | 45 h | 55 h |
| 200 Hz | 25 h | 41 h | 27 h |
| 400 Hz | 21 h | 35 h | 14 h |
| 800 Hz | 16 h | 26 h | 6.8 h |
| 1600 Hz | 12 h | 20 h | 3.4 h |

Measured on firmware fw-v0.9. Battery figures use the cell's nominal
capacity, so they are an upper bound. A charged tag that is not recording
still draws a few microamps: left idle on a 12 mAh cell it runs flat in about
74 days, so charge it shortly before deployment.

## Using one

IMUTag goes through the same steps as every tag (see
[Preparing Tags for Flight](../../../use/field/index.md)), with two
differences: its LiPo cell charges on the tagbase-lipo base, and its
magnetometer is calibrated once when the tag is built.

| To find | See |
| --- | --- |
| Rates, resolution, noise, sample timing, and what the tag cannot yet do | [IMUTag overview](https://tag-designs.github.io/software/user/imutag-overview.html) |
| The settings and the run time at each rate | [Tag Monitor: IMUTag](https://tag-designs.github.io/software/user/apps/tagmonitor.html#imutag) |
| The tables and timing in a downloaded log | [Log format: IMUTag](https://tag-designs.github.io/software/user/reference/sqlite-logs.html#imutag) |
| The board, its components and measured power | [Hardware: IMUTag](https://tag-designs.github.io/hardware/tags/imutag.html) |
| Full power measurements | [IMUTag power and runtime](https://tag-designs.github.io/software/developer/reference/embedded/tags/families/IMUTag/design/power.html) |
