---
description: >-
  The life of a tag in a study: from getting tags to analysing their data,
  and the states a tag passes through on the way.
---

# How Tags Are Used

These are archival tags: they keep everything they record in their own
memory, and send nothing while on the bird. To get the data, the bird has to
be caught again and the tag taken off. Everything about a study, from how many
tags to how they are set up, follows from that.

## A deployment, end to end

| Step | Where | What happens |
| --- | --- | --- |
| Choose a tag | Desk | Pick the [tag family](../tags/index.md) whose sensors answer your question, and check that its battery and memory will last until you expect to recapture. |
| Get tags | Lab, once per tag | [Build or obtain tags](../../use/get-tags/index.md); calibrate those with a magnetometer. |
| Prepare | Lab, days before | [Charge, configure, insulate and harness](../../use/field/index.md) each tag. Configuring sets the clock and the schedule and starts the tag. |
| Attach | Field | Fit the harness to the bird. The tag rides on the bird's back, under its feathers, with the harness looping around its legs. |
| Record | On the bird | The tag logs on its schedule, waking only for its sensors, for weeks to months; IMUTag, which samples hundreds of times a second, for hours to days. |
| Recapture | Field | Catch the bird again and remove the harness and tag. |
| Download | Lab | [Download](../../use/field/recover-and-download.md) the log to a single SQLite file, check it, then erase the tag for its next use. |
| Analyse | Desk | [Look at the data](../../use/field/visualize.md) in Tag View, then read the same file from R, Python or any tool that reads SQLite. |

![A dark-eyed junco held in the hand, seen from above, with a tag on its back](images/junco-with-tag.jpg){ width="480" }

*A dark-eyed junco wearing a tag. The tag sits on the bird's back, mostly
hidden by its feathers; the label on top identifies the tag.* Photo: Adam Fudickar.

The same tools are used for every tag type: a charger, a base that connects a
tag to a computer, **Tag Monitor** to configure and download, and **Tag View**
to look at the data.

## What the tag is doing

A tag reports its state to Tag Monitor whenever it sits in a base. These are
the states you will see in a deployment:

| State | Meaning |
| --- | --- |
| IDLE | Ready to be configured. |
| CONFIGURED | Started, waiting for its schedule to begin logging. |
| RUNNING | Logging. |
| HIBERNATING | Started, but in a hibernation period of its schedule, not logging. |
| FINISHED | Done: its schedule ended, or it was stopped. Its data is ready to download. |
| ABORTED | Stopped after an error. Its data can still be downloaded. |

Downloading and erasing a FINISHED or ABORTED tag returns it to IDLE, ready
for its next deployment. For how a tag moves between these states, and what
the firmware does in each, see the
[System Architecture](../../design/architecture/index.md#the-tag-life-cycle).

## Planning a study

- **Plan for recapture.** Only recovered tags give data, so the number of tags
  deployed sets an upper limit, not the size of the dataset.
- **Match the run time to the recapture date.** Tag Monitor estimates how long
  the battery and the memory will last for a configuration, and warns before
  starting a tag that would run out before its schedule ends. Hibernation
  periods stretch a deployment over seasons when you do not need data.
- **Use UTC.** Every schedule time is in UTC, on a whole hour.
- **Weigh the tag with its harness.** The whole package, tag, cell, insulation
  and harness, is what the bird carries.
