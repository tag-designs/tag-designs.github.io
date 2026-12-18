---
description: >-
  How a new tag is designed on the project's platform: from choosing sensors
  and prototyping on a breakout base, through power measurement and the tag
  board, to firmware and host support.
---

# Designing a Custom Tag

Every tag in the project shares one design: a low-power processor, a real-time
clock, flash memory and a rechargeable cell, programmed and read through the
same bases and the same host software (see the
[System Architecture](../architecture/index.md)). A custom tag changes the part
that answers a new question, usually the sensors and sometimes the memory, and
reuses the rest. UIUC Tag and IMUTag were both made this way.

This page follows the path a new tag takes, then covers the energy and
fabrication constraints that shape every design.

## From idea to tag

1. **Choose the sensors and memory.** Start from the question and the power
   budget. A tag that should run for months has well under 1 µA to spend on
   average, so a sensor's sleep current and the charge per reading matter more
   than its headline performance. See [choosing sensors](#choosing-sensors)
   and [energy and power](#energy-and-power).
2. **Prototype on a breakout base.** A
   [breakout base](https://tag-designs.github.io/hardware/bases/index.html)
   carries the half of a tag that is not changing: the processor, the clock
   and, where needed, a regulator. A
   [prototype board](https://tag-designs.github.io/hardware/prototypes/index.html)
   carries the new sensors and memory and plugs into it. Together they make a
   working tag that can be programmed, measured and debugged long before a
   tag-shaped board exists. The
   [steval-daughter](https://tag-designs.github.io/hardware/prototypes/steval-daughter.html)
   board takes ST's sensor evaluation cards, so a sensor can be tried without
   designing a board at all.
3. **Measure the power.** Datasheets guide the design but do not predict a
   tag's lifetime: the current at rest and the charge of each wake have to be
   measured on the prototype, with the firmware tuned between measurements.
   See [measuring power](#measuring-power).
4. **Design the tag board.** The tag-shaped board is drawn in KiCad from the
   shared symbol, footprint and 3D-model libraries, reviewed, and fabricated.
   See [Board Designs](https://tag-designs.github.io/hardware/boards/index.html)
   and [fabrication constraints](#fabrication-constraints).
5. **Write the firmware target.** A new target is a directory under
   `embedded/tags/` that selects shared modules (the clock, the flash, sensor
   drivers) and adds the tag's own logging code. Most of the work is the
   sensor driver, and drivers are shared once written. See the
   [embedded tags guide](https://tag-designs.github.io/software/developer/reference/embedded/tags/index.html).
6. **Teach the host software.** The tag's configuration and log records are
   added to the shared protocol definitions, Tag Monitor learns the new tag
   type, and the downloaded log gets its tables. An endurance file records
   the measured power, so Tag Monitor can estimate run time. See
   [adding a tag type to Tag Monitor](https://tag-designs.github.io/software/developer/reference/host/applications/tagmonitor-rs/design/adding-a-tag-type.html)
   and [run-time estimates](https://tag-designs.github.io/software/developer/reference/docs/shared/design/run-time-estimates.html).

Two families show the path in practice:

- **UIUC Tag** combines a BitTag's activity accelerometer with a pressure
  sensor. Its sensor and memory half was prototyped on the
  [UIUCBreakout](https://tag-designs.github.io/hardware/prototypes/uiuc.html)
  board. It grew out of BitPresTag, which paired the same accelerometer with
  an LPS27 pressure sensor, and was redrawn around the quieter BMP585 to
  become the [UIUC Tag](../../learn/tags/uiuctag/index.md).
- **IMUTag** was prototyped on the
  [IMUTagNandBMP581-breakout](https://tag-designs.github.io/hardware/prototypes/imutag-nand-bmp581.html)
  board, the sensor and memory half of what became the
  [IMUTag](../../learn/tags/imutag/index.md).

## Energy and power

The dominant issue in a long-life sub-gram tag is energy. All of it is carried
in the cell: the project does not use energy harvesting, because of the power
management it needs, the weight of a harvester such as a solar cell, and how
often a solar cell would be covered by feathers. Power delivery is a closely
related problem. The small cells suitable for tags deliver little peak current,
so writing flash and running some sensors needs a load capacitor, and
capacitors bring leakage and board area of their own.

### Cells

The project uses rechargeable cells above 2 V, of two kinds.

**Lithium-manganese coin cells** are robust, well characterized and available
in a range of sizes, so the same tag can be built at different weights for
different species and deployment lengths. The tag families use the Seiko
MS621FE (5.5 mAh, 230 mg) and MS920SE (11 mAh, 450 mg). Their limitation is
high internal impedance, which severely restricts peak current and is the
reason for the load capacitor.

**Lithium-polymer cells** deliver much more peak current, which a tag sampling
hundreds of times a second needs; IMUTag runs from a 12 mAh LiPo. They are
harder to obtain in small, well characterized quantities, are physically
fragile, and charge to 4.2 V, so they need their own charger:
the [tagbase-lipo](https://tag-designs.github.io/hardware/bases/tagbase-lipo-v1.html)
base.

### Peak current and the load capacitor

A burst of current that the cell cannot supply comes from a capacitor across
it, which must hold enough charge to keep the voltage up through the burst.
For a burst of charge $q$ and a voltage drop limited to $\Delta V$:

$$ C\ = \ \frac{q}{\Delta V} $$

For example, a pair of 64-bit writes to the STM32L4's internal flash, measured
on an early BitTag, took 0.4 µC. Holding the drop to 0.1 V then needs

$$ \frac{0.4\ \mu C}{0.1\ V}\ = \ 4\ \mu F $$

and in practice the capacitor is sized up to allow for its loss of capacitance
with temperature and DC bias. The same reasoning, starting from the energy
$\frac{1}{2}CV^2$ and a single 64-bit write (about 90 µs at 3.4 mA, 0.77 µJ at
2.5 V), gives 3 µF at 2.5 V and 3.7 µF at 2 V, the lowest useful cell voltage.
A 4.7 µF capacitor covers a write with less than 0.1 V of droop.

### Capacitor leakage

A load capacitor leaks, through its insulation resistance. Suppliers specify
it in Ω·F; Murata specifies 50 Ω·F for many parts. For a 1 µF capacitor that
is 50 MΩ, and at 2.5 V a leakage of 50 nA. At the same rating:

| Capacitor | Leakage at 2.5 V |
| --- | --- |
| 0.1 µF | 5 nA |
| 1 µF | 50 nA |
| 4.7 µF | 235 nA |
| 10 µF | 500 nA |

With a whole running budget under 1 µA, larger capacitors have to be chosen
with care. The rating is conservative, by as much as ten times according to
this [study](https://escies.org/download/webDocumentFile?id=60885), but it is
the figure a design can rely on.

### Measuring power

A tag's current spans about five orders of magnitude, from about 100 nA asleep
to 10 mA or more while writing flash, in events as short as tens of
microseconds. Measuring it needs an instrument with both that range and a high
sample rate. The project uses a [Joulescope](https://www.joulescope.com/), and
the bases hand a tag's supply to it, so a tag or prototype is measured in the
same fixture it is programmed in. The
[power-testing procedure](https://tag-designs.github.io/software/developer/reference/docs/bench/power-testing.html)
covers the setup and how to take a number that can be trusted, and
[Measuring and Debugging](https://tag-designs.github.io/hardware/prototypes/instruments.html)
covers the instruments.

<div class="grid" markdown>

<div markdown>

The figure shows one log write on an early BitTag, captured with the
X-Nucleo-LPM01A the project used before the Joulescope: the processor wakes
from Standby (the small spike at the left), runs, and makes two 64-bit flash
writes (the pulses at the right) before returning to Standby. Integrating the
current over such a capture gives the charge of the event, which is the figure
the load capacitor is sized from and the run-time estimate is built on.

</div>

![Current during one BitTag log write](images/brown7.png)

</div>

Small configuration errors, such as a processor pin or a sensor left in the
wrong state, show up as current leaks of tens or hundreds of nanoamps, so
power is measured throughout firmware development, not only at the end.

## Fabrication constraints

Prototypes and small runs are cheap only within the design rules of low-cost
fabricators, which limit both the board and the packages on it. The smallest
processors come in wafer-level chip-scale packages, whose pin spacing is
usually too fine for low-cost assembly, and passives below 0402 (1.0 × 0.5 mm)
are not supported by every assembler. The project's boards are fabricated and
assembled by JLCPCB or PCBWay; each board's fabricator settings live in the
hardware repository's `Kibot-config/`, so a board can be ordered from either
without editing it. See
[Board Designs](https://tag-designs.github.io/hardware/boards/index.html).

## Choosing sensors

Accelerometers, pressure sensors and light sensors are the most widely used
sensors in studies of bird behaviour.

**Acceleration.** BitTag's accelerometer is chosen for its very low-power
activity detection. An accelerometer with digital low- and high-pass filters
can record more: body position, or flight
([Liechti et al. 2013](#ref-liechti2013nc),
[Liechti et al. 2018](#ref-liechti2018me),
[Hedenström et al. 2016](#ref-hedenstrom2016cb)). A common measure for
detecting flight and estimating energy expenditure is the vectorial dynamic
body acceleration (VeDBA), the magnitude of the high-pass filtered
acceleration ([Stothart et al. 2016](#ref-stothart2016jeb),
[Williams et al. 2015](#ref-williams2015ab),
[Spivey & Bishop 2013](#ref-spivey2013jotrsi),
[Gleiss et al. 2011](#ref-gleiss2011mee)); the low-pass filtered acceleration
gives pitch and roll. Sample rates and windows should match the wing-beat
frequency and flap-glide pattern of the species
([Bruderer et al. 2010](#ref-bruderer2010ia)).

**Pressure.** Pressure has proved very useful in studying migration: it can
show which birds from a site migrate together
([Dhanjal-Adams et al. 2018](#ref-dhanjal-adams2018cb)), when birds are
migrating ([Liechti et al. 2018](#ref-liechti2018me)), and that small birds can
fly above 5000 m ([Sjöberg et al. 2021](#ref-sjoberg2021sa)). An earlier
sub-gram pressure logger had much less storage and needed more energy
([Shipley et al. 2018](#ref-shipley2018mee)).

**Light.** Light-level geolocation is a fundamental technique for tracing
migration routes ([Hill & Braun 2001](#ref-hill2001etatimfrmatifbafv1),
[Fudickar et al. 2012](#ref-fudickar2012mee)). Commercial geolocators exist,
but geolocation combined with acceleration or altitude data is especially
useful.

Sensors are often most useful combined: light, pressure and temperature with
weather data give altitude, and pressure, temperature and altitude have been
used to study the flight of soaring birds
([Williams et al. 2020](#ref-williams2020p)). The data collection protocol
matters as much: some studies need high-rate data for days or weeks, and
migration studies need low-rate data for months.

## The first custom tags (2021)

The approach was first tried in 2021, on an earlier development platform:
a board combining the base's interfaces with the tag's processor and clock,
with a daughter card carrying an AT25XE321 flash and an adapter for ST's
sensor evaluation boards.

![The 2021 development platform with a daughter card and two sensor boards](images/breakout-boards.jpg)

Three prototype tags were built on it: an accelerometer tag (LIS2DW12,
recording pitch and VeDBA), a pressure tag (LPS27, pressure and temperature)
and a light tag (OPT3002). Each woke at a set period, measured and stored its
values. Measured on that platform, with the cells then in use:

| Sensor | Idle | Per sample | MS518 | MS614 | MS920 |
| :---: | :---: | :---: | :---: | :---: | :---: |
| Accelerometer | 300 nA | 57 µJ | 208 days | 337 days | 674 days |
| Pressure | 230 nA | 30 µJ | 329 days | 532 days | 1065 days |
| Light | 260 nA | 21.4 µJ | 351 days | 569 days | 1138 days |

The software for each needed little beyond its sensor driver: under 200 lines
of C per driver, about 50 lines for logging, and about 100 lines on the host
to read the new log records. The approach, prototype first and measure
throughout, is the one the later families followed.

## References

<span id="ref-bruderer2010ia"></span>Bruderer, Peter, Boldt & Liechti (2010). Wing-beat characteristics of birds recorded with tracking radar and cine camera. *Ibis*, 152(2), 272-291. <https://doi.org/10.1111/j.1474-919X.2010.01014.x>
{: .reference }

<span id="ref-dhanjal-adams2018cb"></span>Dhanjal-Adams, Bauer, Emmenegger, Hahn, Lisovski et al. (2018). Spatiotemporal Group Dynamics in a Long-Distance Migratory Bird. *Current Biology*, 28(17), 2824-2830.e3. <https://doi.org/10.1016/j.cub.2018.06.054>
{: .reference }

<span id="ref-fudickar2012mee"></span>Fudickar, Wikelski & Partecke (2012). Tracking migratory songbirds: Accuracy of light-level loggers (geolocators) in forest habitats. *Methods in Ecology and Evolution*, 3(1), 47-52. <https://doi.org/10.1111/j.2041-210X.2011.00136.x>
{: .reference }

<span id="ref-gleiss2011mee"></span>Gleiss, Wilson & Shepard (2011). Making overall dynamic body acceleration work: on the theory of acceleration as a proxy for energy expenditure. *Methods in Ecology and Evolution*, 2(1), 23-33. <https://doi.org/10.1111/j.2041-210X.2010.00057.x>
{: .reference }

<span id="ref-hedenstrom2016cb"></span>Hedenström, Norevik, Warfvinge, Andersson, Bäckman et al. (2016). Annual 10-Month Aerial Life Phase in the Common Swift Apus apus. *Current Biology*, 26(22), 3066-3070. <https://doi.org/10.1016/j.cub.2016.09.014>
{: .reference }

<span id="ref-hill2001etatimfrmatifbafv1"></span>Hill & Braun (2001). Geolocation by Light Level. *Electronic Tagging and Tracking in Marine Fisheries. Reviews: Methods and Technologies in Fish Biology and Fisheries, vol 1.*. <https://doi.org/10.1007/978-94-017-1402-0_17>
{: .reference }

<span id="ref-liechti2013nc"></span>Liechti, Witvliet, Weber & Bächler (2013). First evidence of a 200-day non-stop flight in a bird. *Nature Communications*, 4(1), 2554-2554. <https://doi.org/10.1038/ncomms3554>
{: .reference }

<span id="ref-liechti2018me"></span>Liechti, Bauer, Dhanjal-Adams, Emmenegger, Zehtindjiev et al. (2018). Miniaturized multi-sensor loggers provide new insight into year-round flight behaviour of small trans-Sahara avian migrants. *Movement Ecology*, 6(1), 19-19. <https://doi.org/10.1186/s40462-018-0137-1>
{: .reference }

<span id="ref-shipley2018mee"></span>Shipley, Kapoor, Winkler & W (2018). An open-source sensor-logger for recording vertical movement in free-living organisms. *Methods in Ecology and Evolution*, 9(3), 465-471. <https://doi.org/10.1111/2041-210X.12893>
{: .reference }

<span id="ref-sjoberg2021sa"></span>Sjöberg, Malmiga, Nord, Andersson, Bäckman et al. (2021). Extreme altitudes during diurnal flights in a nocturnal songbird migrant. *Science*, 372(6542), 646-648. <https://doi.org/10.1126/science.abe7291>
{: .reference }

<span id="ref-spivey2013jotrsi"></span>Spivey & Bishop (2013). Interpretation of body-mounted accelerometry in flying animals and estimation of biomechanical power. *Journal of The Royal Society Interface*, 10(87), 20130404. <https://doi.org/10.1098/rsif.2013.0404>
{: .reference }

<span id="ref-stothart2016jeb"></span>Stothart, Elliott, Wood, Hatch & Speakman (2016). Counting calories in cormorants: dynamic body acceleration predicts daily energy expenditure measured in pelagic cormorants. *Journal of Experimental Biology*, jeb.130526. <https://doi.org/10.1242/jeb.130526>
{: .reference }

<span id="ref-williams2015ab"></span>Williams, Shepard, Duriez & Lambertucci (2015). Can accelerometry be used to distinguish between flight types in soaring birds?. *Animal Biotelemetry*, 3(1), 45-45. <https://doi.org/10.1186/s40317-015-0077-0>
{: .reference }

<span id="ref-williams2020p"></span>Williams, Shepard, Holton, Alarcón, Wilson et al. (2020). Physical limits of flight performance in the heaviest soaring bird. *Proceedings of the National Academy of Sciences*, 117(30), 17884-17890. <https://doi.org/10.1073/pnas.1907360117>
{: .reference }
