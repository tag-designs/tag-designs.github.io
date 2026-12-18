---
description: >-
  Open hardware archival data loggers under one gram for songbirds: BitTag
  activity logging, PresTag barometric altitude, UIUC Tag activity and
  altitude, IMUTag inertial sensing. Board designs, firmware and host software.
---

# Ultralight Archival Data Loggers for Songbirds

This project designs open hardware **archival data loggers** &mdash; *tags*
&mdash; for birds too small to carry a GPS or telemetry tag. The tags weigh
under a gram, record to on-board flash rather than transmitting, and are read
out once the bird is recaptured. Four families are documented here:
[BitTag](learn/tags/bittag/index.md) for season-long activity logging,
[PresTag](learn/tags/prestag/index.md) for barometric pressure and flight altitude,
the [UIUC Tag](learn/tags/uiuctag/index.md) for activity and altitude together,
and [IMUTag](learn/tags/imutag/index.md) for high-rate inertial sensing fine enough
to resolve individual wingbeats. The board designs, firmware and host software
are all open.

## Why under a gram

<div class="pure-g" markdown>

<div class="pure-u-3-4" markdown>

Rapid improvements in low-power, inexpensive, movement and environmental sensors 
has sparked a revolution in animal behavior research by enabling the creation of 
novel data-loggers (tags) that can capture fine-grained activity and 
location data over many months. Nevertheless, development of tags that 
are suitable for use with small species of birds remains challenging because 
of the extreme weight (and hence energy) constraints.

</div>
<div class="pure-u-1-4" markdown>

<figure class="ml-2" style="width: 300px;">
  <img src="https://upload.wikimedia.org/wikipedia/commons/6/6c/Dark_Eyed_Junco_%28197460705%29.jpeg" alt="Dark-eyed Junco">
  <figcaption>Dark-eyed Junco &mdash; <em><a href='https://commons.wikimedia.org/wiki/File:Dark_Eyed_Junco_(197460705).jpeg'> Jocelyn Anderson </a></em></figcaption>
</figure>

</div>

</div>



<div class="pure-g" markdown>

<div class="pure-u-3-4" markdown>

This website documents 
the use, design, and fabrication of  custom tags 
below the mass and power budgets of most low-energy devices -- $1g$ and $1\mu W$, respectively --
that can collect continuous data for up to a year.  The tags we present are *archival*, which
means that the data they collect can only be downloaded by retrieving the tags. 
Tags with 
telemetry interfaces are not generally practical for long-lived data collection at the scale we describe.

</div>
<div class="pure-u-1-4" markdown>

<figure class="ml-2" style="width: 300px;">
  <img src="images/tagv6.png" alt="Example Tag">
  <figcaption>Example Tag</figcaption>
</figure>

</div>

</div>

Our 
biology partners study the behavior and ecology of 
dark-eyed juncos ($20-25g$), pine siskins ($12-18g$), great tits ($16-21g$), and robins. 
[Cornell Lab of Ornithology 2019](#ref-cornelllabofornithology2019aab)

<span id="ref-cornelllabofornithology2019aab"></span>Cornell Lab of Ornithology (2019). All about birds. *All About Birds*. <https://www.allaboutbirds.org>
{: .reference }

## How this site is organized

The documentation is arranged by what you want to do. The tabs at the top of
every page lead to the same three places.

<div class="grid cards" markdown>

-   **[Learn](learn/index.md)**

    ---

    What archival tags are, why small birds need them, and what each tag
    family records. Start here if you are new to the project.

-   **[Use](use/index.md)**

    ---

    For researchers running a study: building tags from boards, configuring
    them, fitting them to birds, and recovering and plotting the data.

-   **[Design](design/index.md)**

    ---

    For people changing the tags: system architecture, board designs, tag
    firmware and host software, and designing a new tag.

</div>

The detailed software and hardware references are published from their own
repositories, as the
[software user guide](https://tag-designs.github.io/software/user/), the
[developer documentation](https://tag-designs.github.io/software/developer/)
and the [hardware documentation](https://tag-designs.github.io/hardware/).
Pages here link into them where you need them.

## Annual Report

The [2026 development report](reports/ultralight-tags-2026-annual-report.pdf)
(PDF) summarizes the year's work: the new IMUTag, UIUCTag and CompassTag
hardware, the firmware restructuring, the Rust host tools, and the bench and
AI-assisted validation methods, with architecture and power measurements for
each tag.
