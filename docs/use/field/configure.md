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

A configuration is for one tag type. The schedule is common to all of them.
Every schedule time is in **UTC** and on a whole hour, and a schedule can
include hibernation periods when the tag does not log. The other settings
depend on the tag type; see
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
