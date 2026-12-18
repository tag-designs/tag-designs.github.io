---
description: >-
  How to open a downloaded SQLite log in Tag View, check what it holds and
  plot its data, with pointers to the log format for further analysis.
---

# Visualize

A downloaded log is inspected with **Tag View**, a desktop application that
plots the SQLite logs (`.db3` files) the download tools write. It reads logs
from every tag type and never changes the file it opens.

1. **Open Tag View** and choose **File ▸ Load…**, then select the downloaded
   `.db3` file.
2. **Check the File Info tab**: it names the tag type and lists what the log
   holds.
3. **Look at the data on the Plot tab.** Each stream is drawn against time on
   an axis of its own. Drag to pan, scroll to zoom in time, and use the
   cursors to read values or zoom to an interval.

What is plotted depends on the tag type, because each records different
sensor data; see [what differs by tag type](index.md#what-differs-by-tag-type).
Beside the raw streams, Tag View derives views from them: altitude from
pressure, IMU magnitudes, and compass heading and orientation. The time axis
can be shown in local time, plot settings can be saved per tag type, and a
plot can be exported as a PDF.

The step-by-step guide is in the software documentation:

[Tag View guide](https://tag-designs.github.io/software/user/apps/tagview.html){ .md-button }

For analysis beyond plotting, the log is an ordinary SQLite database: any
language with a SQLite library can read it. The
[SQLite log format](https://tag-designs.github.io/software/user/reference/sqlite-logs.html)
describes its tables, and `dataprocessing` adds derived streams to a copy of a
log.
