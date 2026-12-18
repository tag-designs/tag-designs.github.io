---
description: >-
  The four tag families: BitTag activity logging at 1 Hz for a season,
  PresTag barometric pressure and temperature, UIUC Tag activity and pressure
  together, IMUTag accelerometer,
  gyroscope and magnetometer at 100-1600 Hz.
---

# Tag Families

A tag is a small archival data logger: it records to on-board memory and has no
radio, so the data comes back only when the bird does. What separates one
family from another is what it senses and how fast.

Four families have moved past prototype and are documented here. Others have
been built and measured but are not yet ready to deploy; they are listed under
[Experimental Tags](../experimental/index.md).

| | [BitTag](bittag/index.md) | [PresTag](prestag/index.md) | [UIUC Tag](uiuctag/index.md) | [IMUTag](imutag/index.md) |
| --- | --- | --- | --- | --- |
| Senses | Movement | Barometric pressure | Movement and barometric pressure | Movement, rotation, magnetic field, pressure |
| Records | One activity bit per second, aggregated | Pressure and temperature at a set period | Activity in 20 s parts of each minute, with pressure and temperature once a minute | Acceleration, rotation, magnetic field, pressure, temperature |
| Answers | When was the animal active? | How high was it, and when did it climb or descend? | When was it active, and how high was it then? | How did it move, wingbeat by wingbeat? |
| Sample rate | 1 Hz, aggregated to 1 s – 5 min | One sample every 1 – 300 s | One record a minute | 100 – 1600 Hz |
| Deployment | Most of a year | Over a year at one sample a minute; less at shorter periods | About a year | Hours of continuous recording |
| Cell | Coin cell | Coin cell | Coin cell | LiPo |

The trade running through that table is between resolution and endurance. A
BitTag spends one bit per second and lasts a season; an IMUTag resolves
individual wingbeats and fills its flash in a day. Choosing a family is mostly
choosing where on that line a question sits.

## Pressure sensors compared

Three tags measure pressure, with different sensors. The difference matters
for altitude: **precision** (how much one reading scatters) sets the smallest
climb or descent you can see, and **accuracy** sets how well absolute
altitude is known. Near sea level, 1 Pa is about 8 cm of altitude.

| | [PresTag](prestag/index.md) | [UIUC Tag](uiuctag/index.md) | [IMUTag](imutag/index.md) |
| --- | --- | --- | --- |
| Sensor | ST LPS27HHTW | Bosch BMP585 | Bosch BMP581 |
| Scatter per reading | 1.85–4.4 Pa, by option (15–35 cm) | 0.41 Pa (3 cm)* | 0.41 Pa (3 cm)* |
| Relative accuracy† | ±2.5 Pa over 800–1100 hPa at 25 °C; ±50 Pa at 25–65 °C | ±6 Pa per 10 kPa step, 15–55 °C | ±6 Pa per 10 kPa step, 15–55 °C; ±0.4 Pa per 1 kPa step at 25 °C |
| Absolute accuracy, after soldering | ±50–100 Pa (4–8 m), plus up to ±50 Pa from soldering | ±60–85 Pa (5–7 m) | up to ±75 Pa (6 m) |
| Drift per year | up to 100 Pa | up to ±15 Pa | up to ±10 Pa |
| Temperature accuracy | ±1.5 °C | ±0.55 °C | ±0.5 °C |

PresTag's scatter was measured on a tag and depends on its two pressure
options (see [PresTag](prestag/index.md#pressure-precision-and-accuracy)); the
other figures are typical values from the sensors' datasheets. \*The Bosch
scatter is for the ×4 oversampling the firmware uses now; the sensor ranges from
0.08 Pa (most oversampling) to 0.78 Pa (none), and the firmware may come to
trade oversampling for sample rate. The Bosch sensors are about ten times quieter,
so they resolve much smaller changes of altitude; all three know absolute
altitude only to several metres, and the weather moves it more than that.
†The makers state relative accuracy under different conditions, so this row
does not compare like with like. ST gives one figure for the whole span from
800 to 1100 hPa, but only at 25 °C; Bosch gives one for each 10 kPa change
over 15–55 °C, and for the BMP581 also one for each 1 kPa change (about 80 m of
altitude) at 25 °C.

## Using them

All four are charged, configured, deployed and downloaded the same way, with
the same tools, and their data arrives in the same format; see
[Preparing Tags for Flight](../../use/field/index.md). The processors, sensors
and boards are described on the
[hardware site](https://tag-designs.github.io/hardware/tags/index.html).
