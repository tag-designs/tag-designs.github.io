---
description: >-
  What to do when a tag comes back: remove the harness and tape, download
  its log with Tag Monitor, and erase and recharge it for the next
  deployment.
---

# Recover and Download

When a tag comes back, its data is on the tag and nowhere else. Download it
before doing anything that could change the tag.

## Remove the harness and tape

<div class="grid" markdown>

<div markdown>

Cut away the harness, and lift the Kapton tape off the contacts with a
wooden stirring stick. Keep sharp and metal tools away from the tag: they can
scratch the coating or short the contacts.

</div>

![Working the tape with a wooden stick](images/image45.png)

</div>

## Download the data

1. **Connect the base** to the computer, then seat the tag in it.
2. **Open Tag Monitor.** It attaches to the tag; check the state in the
   status strip.
3. **Stop the tag** (**Tag ▸ Stop**) if it is still logging. A tag that has
   reached the end of its schedule is already FINISHED.
4. **Download** (**File ▸ Download Data…**) and choose where to save the log.
   The log is a SQLite file with the extension `.db3`.
5. **Check that the file was written** before going further; make a copy if
   it matters.
6. **Detach** (**Tag ▸ Detach**) and remove the tag from the base.

`tag-stop` and `tag-dwnld` do the same from a terminal, which is quicker for
a batch of tags; see the
[command-line tools](../software/command-line/index.md).

The full description is in the software user guide's
[Data Download](https://tag-designs.github.io/software/user/workflows/data-download.html)
workflow and
[Tag Monitor guide](https://tag-designs.github.io/software/user/apps/tagmonitor.html#downloading-and-erasing).

## Before the next deployment

A tag that has been downloaded is erased (**Tag ▸ Erase…**) to return it to
IDLE, recharged, and configured again. Erasing cannot be undone: erase only
once the download is safely stored.

BitTag and PresTag logs saved as `.txt` files by the older tools can be
converted to SQLite with `tag-txt-import`, so the same tools read old and new
data.
