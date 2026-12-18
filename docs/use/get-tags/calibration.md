---
description: >-
  Why IMUTag and CompassTag need a one-time magnetometer calibration, and
  how to do it with Tag Calibrator, step by step, before a tag's first
  deployment.
---

# Calibration

Tags with a magnetometer, **IMUTag** and **CompassTag**, are calibrated once
each, after they are built and before their first deployment. Tags without a
magnetometer need no calibration.

Uncalibrated, a tag's magnetometer is dominated by the steady field of its
own battery and components: the offset is about half the size of the Earth's
field it is trying to measure, so heading cannot be recovered. Calibration
measures that offset, with the accelerometer's zero-g offset alongside it,
and stores the constants on the tag. They are then copied into every download
from that tag, and Tag View applies them automatically.

## Calibrating a tag

Calibration is done with **Tag Calibrator**, with the tag in its base.

1. Make sure the tag is **IDLE**: Tag Calibrator refuses a tag that is logging
   or holds data. Close Tag Monitor, since a base answers only one program at
   a time.
2. Work **away from steel furniture, magnets, motors and other
   electronics**. Anything near the tag that disturbs the field ends up in the
   calibration.
3. Open Tag Calibrator, tick **Stream**, and press **Start**.
4. Turn the tag slowly through as many orientations as you can: end over end,
   side over side, and rolled about each direction as well as spun flat.
   Watch the coverage figures fill in.
5. When the figures stop improving, press **Stop**, untick **Stream**, and
   press **Tag Write** to store the constants on the tag.
6. Tick **Stream** again and check that the heading on the **Orientation**
   tab follows the tag.

The [Tag Calibrator guide](https://tag-designs.github.io/software/user/apps/tagcalibrate.html)
explains how to read the results and when to repeat a calibration.
