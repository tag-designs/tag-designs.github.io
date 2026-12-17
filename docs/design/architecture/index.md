# System Architecture

A tag is a small STM32 data logger that records sensor data to flash. A host
computer talks to it through a USB base board, using protobuf messages, to
configure it, start it, and download its log to a SQLite file that the
visualization tools read.

The current one-page map of the system, with links to where each part is
documented, is the
[System Overview](https://tag-designs.github.io/software/developer/reference/docs/architecture/overview.html)
in the developer documentation.

!!! note "Being rewritten"

    The two pages below are the project's original architecture descriptions.
    They explain the design ideas — the low-power hardware domains, the tag
    life cycle, protocol buffers as the contract between tag and host — but
    describe earlier boards and the earlier Qt host library. They will be
    replaced by a current architecture page.

- [Hardware Architecture](hardware.md)
- [Software Architecture](software.md)
