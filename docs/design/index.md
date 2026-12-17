---
description: >-
  Tag internals for designers: system architecture, board designs, embedded
  firmware, host software, and designing a custom tag.
---

# Design

This section is for people changing the tags: their boards, their firmware,
or the host software that talks to them. It gives an overview of the system
and points to the detailed documentation, most of which lives with the code in
the [`software`](https://github.com/tag-designs/software) and
[`hardware`](https://github.com/tag-designs/hardware) repositories.

| To work on | Start with |
| --- | --- |
| Which repository holds what, and how to build each one | [Repositories and Builds](repositories/index.md) |
| How the tags, bases, firmware and host fit together | [System Architecture](architecture/index.md) |
| Board designs for tags, bases and chargers; printed cases and jigs | [Hardware documentation](https://tag-designs.github.io/hardware/) |
| Tag and base firmware, the host libraries and applications, the protocol and log formats shared between them | [Developer documentation](https://tag-designs.github.io/software/developer/) |
| A new tag for a new question: energy budgets and design constraints | [Designing a Custom Tag](custom-tag/index.md) |
