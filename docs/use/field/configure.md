---
description: >-
  How to configure a charged tag in Tag Monitor: check it, set its clock,
  write the study's schedule and the settings for its tag type, and start
  it.
---

# Configure

Configuring checks a charged tag, sets its clock, writes the study's schedule
and sensor settings to it, and starts it. All of this is done in **Tag
Monitor**, with the tag in a base connected to the computer. Configure tags
shortly before they are deployed, and insulate each one as soon as it is
configured.

Each step is described in full, with pictures, in the
[Tag Monitor guide](https://tag-designs.github.io/software/user/apps/tagmonitor.html).

## Before the first tag

Make one configuration for the study and save it to a file
(**File ▸ Save Configuration…**). Tag Monitor edits a configuration without a
tag attached. Opening the same file for every tag gives a batch identical
settings, and keeps a record of what they were set to.

A configuration is for one tag type. Every type except IMUTag has a
**Logging Schedule**: when logging starts and ends, and hibernation periods
when the tag does not log. Every schedule time is in **UTC** and on a whole
hour. The other settings depend on the tag type.

### Settings for each tag type

=== "BitTag"

    - **Log format** (*BitTag Internal Log*): how activity is recorded. One bit
      a second gives the finest detail but fills the memory in about 10 days; a
      count per minute lasts about 98 days, and a count per five minutes (the
      default) about 340 days. Choose the coarsest format that still answers
      your question.
    - **Activity Wakeup**: the thresholds that decide what counts as movement.
      Leave **Inactivity Samples** at 8 or more; fewer breaks sustained
      movement into fragments and under-records it.

    See [BitTag](../../learn/tags/bittag/index.md) for what the formats mean,
    and Tag Monitor's
    [BitTag settings](https://tag-designs.github.io/software/user/apps/tagmonitor.html#bittag)
    for each field.

=== "PresTag"

    - **Period**, in the schedule: seconds between pressure samples, 1 to 300
      (default 60). A shorter period gives a finer altitude track but uses the
      memory and the battery faster.
    - **High-resolution pressure**: keeps the sensor's full reading. It costs
      memory (about a fifth), not battery.
    - **Low-noise conversion**: roughly halves the sensor's noise, for about 50%
      more battery per sample. Combine it with high resolution, or the coarser
      steps hide the gain.

    See [PresTag](../../learn/tags/prestag/index.md#pressure-precision-and-accuracy)
    for what each option gives in altitude, and Tag Monitor's
    [PresTag settings](https://tag-designs.github.io/software/user/apps/tagmonitor.html#prestag).

=== "UIUC Tag"

    - **Activity Wakeup**: a **Wakeup Threshold** (0.20 to 0.70 g) that decides
      what counts as movement, and **Inactivity Samples** (default 8). Leave the
      samples at the default; fewer under-record sustained movement.
    - There is no pressure period: pressure and temperature are read once a
      minute, with the activity.

    See [UIUC Tag](../../learn/tags/uiuctag/index.md#what-you-set), and Tag
    Monitor's
    [UIUCTag settings](https://tag-designs.github.io/software/user/apps/tagmonitor.html#uiuctag-and-bittag-ng).

=== "IMUTag"

    - **Start Delay** instead of a schedule: logging begins 0 to 120 minutes
      after **Start** and runs until the tag is stopped or its memory or
      battery runs out, which takes hours, not months.
    - **Sample Rate**, 100 to 1600 Hz: faster rates fill the memory and use the
      battery faster.
    - **Accelerometer Range** and **Gyro Range**: the largest motion measured.

    Calibrate the magnetometer before the first deployment; see
    [Calibration](../get-tags/calibration.md). See
    [IMUTag](../../learn/tags/imutag/index.md) for choosing a rate and range,
    and Tag Monitor's
    [IMUTag settings](https://tag-designs.github.io/software/user/apps/tagmonitor.html#imutag).

=== "Experimental tags"

    BitTagNG has the same **Activity Wakeup** panel as UIUC Tag, a threshold
    and a sample count. CompassTag has only the schedule. See
    [Experimental Tags](../../learn/experimental/index.md) and Tag Monitor's
    [settings by tag type](https://tag-designs.github.io/software/user/apps/tagmonitor.html#settings-by-tag-type).

For what each type records, see
[what differs by tag type](index.md#what-differs-by-tag-type).

## Each tag

1. **Connect the base** to the computer, then seat the tag in the base the same
   way as in the charger.
2. **Open Tag Monitor.** It attaches to the tag on its own. The status strip
   below the tabs shows the tag's type, state, clock offset, voltage and
   self-test result.
3. **Check the voltage.** A coin-cell tag below 3.0 V will log for less than
   it should, whatever its cell type: recharge it first.
4. **Check the state is IDLE.** A tag that still holds data from an earlier
   deployment must be [downloaded](recover-and-download.md) and erased first.
5. **Synchronize the clock** (**Tag ▸ Synchronize Clock**) and **run the
   self-test** (**Tag ▸ Self-Test**). Do not deploy a tag whose self-test
   fails.
6. **Open the study's configuration** (**File ▸ Open Configuration…**).
7. **Check the run time.** Under **Run Time**, choose the cell the tag was
   built with, and, for tags that wake on movement, how active the animal is
   expected to be. Tag Monitor estimates how long the battery and the memory
   will last, and warns if either runs out before the schedule ends.
8. **Tick Approved** in the status strip once you have reviewed the
   configuration, then press **Start**. Start checks that the clock is set,
   the self-test passed, and the run time covers the schedule. If a check
   fails, it lists what failed.
9. **Check the state is RUNNING**, or **CONFIGURED** if logging starts later
   in the schedule.
10. **Detach** (**Tag ▸ Detach**) and remove the tag from the base.
    [Insulate](insulate-and-harness.md) it straight away.

Attaching a running tag again restarts the tag but does not interrupt its
deployment. The exception is IMUTag: attaching pauses its logging, which then
restarts, leaving a gap in its log.
