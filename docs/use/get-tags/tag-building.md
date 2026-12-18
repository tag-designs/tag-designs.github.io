---
description: >-
  A work-in-progress procedure for building tags from fabricated boards:
  preparing and labelling the PCB, coating, batteries, final assembly and
  testing, with the tools and supplies for each step.
render_macros: true
---

# Building Tags from PCBs

!!! warning "Work in progress"

    This procedure is being written and is not yet complete enough to build
    tags from on its own. The hardware site's
    [Board Assembly](https://tag-designs.github.io/hardware/assembly/index.html)
    procedure, written for BitTag, covers the same bench work and is
    being merged into this page.

<!-- The tools and supplies tables below are generated from materials.yaml by
     the macros in main.py at the repository root. Edit the YAML, not this page. -->

This document provides guidance on "building" tags from the boards received from the fabrication house. For prototypes we have primarily used jlcpcb and pcbway while for volume production we have primarily used circuit hub. The boards, as received, need some cleanup around the edges (typically small fiberglass nubs around the perimeter), programming, coating, battery attachement, etc.  While there are quite a few steps, none require sophisticated tools or processes.  All of the tools and supplies used are shown throughout this tutorial with suggested sources.

## 1. Prepare PCB

The PCBs that are received from the fab house need several steps before they are ready for use.   First they must have any flashing removed with a small needle file so that they fit cleanly into the tag base housing, then they need programming, and finally labeling.  Coating will be handled separately.

1) Cleaning flashing from pcb

The following image illustrates two tags as received from the fab house.  Notice that there are tiny nubs and bits of stray fiberglass around the perimenter (also small divots).  These are the result of the method used to separate individual PCBs from an array of PCBs fabricated together.  In this case the PCBs were connected via small fiberglass bridges with small holes drilled.  When the boards are separated by breaking them apart, small bits of fiberglass remain.  These bits are removed by filing.  While I typically use a small swiss needle file, fine emory boards would work too. While the ultimate goal is a good fit in the programming base, you should focus on just removing material that protrudes from the boundary.

 ![raw pcb](tools/images/raw_pcb.jpg)

2) Labeling

While the processors on tags have internal unique identifiers (UUIDs), it is important that the tags be 
labeled prior to use with a convenient two character code.  We use Brother Ptouch label makers with TZe label material. These hold up well once the tags are coated and are not damaged by the heat used for curing coatings.   We prefer white letters on black labels to minimize bright spots on the tag.  9 point serif fonts with underlining produce labels that fit well on the processor (typically the largest on a tag).  A pair of small sharp scissors and fine point tweezers are needed for cutting and positioning the labels. A flat coffee stirrer is handy for smoothing the label once applied.


3) Programming

Tags are programmed using the tagprogram application.  The use of this is described in the software manual pages.  For the current discussion, the important detail is that, when programming a tag, the previously applied label is supplied.  The programmer stores this in a CSV file along with the tag UUID, the specific firmware that was programmed onto the tag, and the results of running the on-chip tests.

Before programming a batch of tags, you can select (and create) a new file for storing the data (Station->Choose Record File).  The stored data include the tag label (which you supply), the tag type, the unique id, test results, and other data about the tag and its firmware.  This record is useful if a tag loses its label or there are issues in use.  After assembling the tag with a battery, you should rerun the tests with tagprogram (no need to reprogram) to synchronize its clock and ensuring that the assembly process did not damage the tag.



![tag programmer](tools/images/tagprogrammer.png)

### Tools and Supplies

{{ materials(1) }}

## 2. Coat PCB

Once a tag is labeled and programmed, it is necessary to coat the tag with a conformal coating specifically used for electronics.  We use a urethane based coating, which is harder and more durable than acrylic or silicone alternatives.  This coating requires curing at 65C to be fully hardened.  Before coating, it is essential to protect areas of the tag that should not be coated. These areas include the battery contacts (batteries must be applied later because 65C is too hot for them), the 6 test points used to communicate with tags through the base, and pressure sensor ports.

For masking, we use green 3M 233+ masking tape -- typically 3mm (1/8") wide. This tape was developed for automotive painting and is easy to remove without leaving a residue.  The following figure illustrates two tags with their contact areas masked (note that the removal of excess fiberglass seems poorly done).  On the lower tag, the pressure sensor with its open round port is clear.

![masked tags](tools/images/masked_tags.jpg)

It is important that the pressure sensor ports be covered to protect them from the coating material.  To do this we buy common rubber (or vinyl) "end caps."  These are much longer than needed so we cut off the tip for use.
The PresTags have an lps27 pressure sensor and a 2mm end cap is a good fit.  The UIUC tags have a bmp585 pressure sensor that requires a 3mm end cap.

![end caps](tools/images/modified_end_cap.jpg)

After masking, the tags should be carefully cleaned with 99.9% isopropyl alcohol (you might do this after hangers are applied in the next step).  After cleaning you should use nitril gloves to handle the tags.

The initial coating process consists of dipping the tags, suspended on small hangers, into the conformal coating and hanging them to dry overnight.   We make the hangers out of sections of "florist" wire using a diagonal cutters and needle nose pliers.  Florist wire is available in convenient 14" lengths -- you need 22 gauge or finer.

![florist wire](tools/images/hanger_material.jpg)

The florist wire can be cut into three segements and then bent into a simple hanger.

![hangers](tools/images/hangers.jpg)

A tag with masking and attached hanger is illustrated 

![tag with hanger](tools/images/tag_with_hanger.jpg)

The coating we now use is MG Chemicals 4223F urethane which comes in 55ml bottles (one bottle is enough for at least 100 tags).  It's helpful to make a small hook out of stiff wire for lowering the tag into the urethane.  Also, nitrile gloves are essential.  

![coating](tools/images/coating_materials.jpg)

You will need somewhere to hang the tags to dry after coating.  For years we've used simple hooks made from paper clips.

![hanging tags](tools/images/hanging_tags.jpg)

The coating process is simple -- dip the tags in the coating (the extra hook is a big help here), then hang them to dry.  After 24 hours they will be safe to handle.  At this point the coating is relatively soft and may be slightly sticky -- wear gloves!  There will be excess coating in the holes and battery mounting areas (tag with making removed):

![coated tag](tools/images/tag_after_coating.jpg)

After air drying, remove any masking tape.  It is important to clean the holes and battery mounting areas before heat curing.  The set of tools needed are an x-acto knife, pin vise with 1mm (or smaller) drill bit, and fine tweezers.

![cleaning tools](tools/images/cleaning_tools.jpg)

Once the tags are cleaned of excess coating, they need to be heat cured.  For this we use a simple food dehydrator -- make sure it can heat to at least 80C. We also use appropriately sized silicone mats.  The elite gourmet we use works well:

![dehydrator](tools/images/dehydrator.jpg)

Arrange the tags on trays (with silicone mats)

![silicone mats](tools/images/silicone_mats_with_tag.jpg)

Cure at 80C for 17 hours.  Note in the preceding photo we did not adequately remove the coating from the battery mounting area -- the coating after curing was rock hard and challenging to remove !

### Tools and Supplies

{{ materials(2) }}

## 3. Prepare Batteries

The batteries we use for all of the tags except the IMUtag are small
LiMnSi cells that are bare metal which must be coated to prevent short circuits.

![ms621](tools/images/ms621.webp)

For coating, we use a standard "liquid tape" thinned with acetone.

![liquid tape](tools/images/batterycoatingmaterials.jpg)

The process is simple, but some care must be taken to avoid excess liquid tape on the battery contacts.  First we use green masking tape to wrap the contacts.

![battery contacts wrapped](tools/images/batterytapestage1.jpg)

Then, using a longer piece of tape hang them from a convenient drying spot.

![batteries hanging](tools/images/batterieshanging.jpg)

Pour some liquid tape into a small disposable cup and thin it with a small amount of acetone.  The goal is to make it just thin enough to coat the batteries by dipping -- some experimentation is needed.  The batteries are then dipped into the coating.

![coated batteries](tools/images/coatedbatteries.jpg)

After the batteries have dried overnight, carefully remove the tape - using an xacto knife and scisors as needed. liquid tape is very flexible - so this can be challenging. Especially if care was not taken during the coating process!

### Tools and Supplies

{{ materials(3) }}

## 4. Final Assembly

The final assembly process consists of the following steps (photos needed)

1) Solder the batteries to the tags
2) Clean with flux cleaner.
3) apply epoxy to battery terminals and over flash chip
4) Cure at 45c for 17 hours

Soldering the batteries is best achieved under a microscope with a good quality temperature controlled soldering iron.  Although I primarily use rosin core leaded solder, you may prefer to used lead free solder.

To hold the batteries in place, I secure them to the tags with a wrap of green tape.  After examining under the microscope to ensure proper alignment, I solder each tab in sequence. I typically use my thumb on the battery to ensure that the battery terminal remains flush with the tag contact while the solder cools.

Remove the tape and inspect the joints.  Then clean the area with flux cleaner.

Once a batch of tags are ready, put a small amount of 832fxt epoxy into a disposable cup -- while you don't need much for the coating, put enough in the cup that it will mix properly.   Although I initially used mixing tips, this isn't needed.  Mix carefully with a coffee stirrer -- at least 60 seconds.  The epoxy is too thin to use at this point.  Heat cure it at 45C for 15-30 minutes until it begins to thicken (check after 15 minutes).

![epoxy](tools/images/832fxt.webp)

Using a small touch up brush, coat the battery terminals and any flash memory chip with epoxy.  Be careful not to plug the tag mounting holes or to get epoxy in a pressure sensor.

![touch up brush](tools/images/touch-up-brush.jpeg)

### Tools and Supplies

{{ materials(4) }}

## 5. Test and Record Parameters

Using the tagprogram application, retest each tag recording the test results in your selected file.

### Tools and Supplies

{{ materials(5) }}

## All Tools and Supplies

{{ materials_table() }}

The full list is also available as a YAML file: [materials.yaml](materials.yaml).

## To merge: from the hardware site's Board Assembly

<!-- Temporary. Material from hardware/docs/src/assembly/index.md that this
     page does not yet cover, grouped by the step it belongs to, for merging
     by hand. Delete each block once merged, and this section when empty;
     then the hardware page becomes a link here. -->

The hardware site's
[Board Assembly](https://tag-designs.github.io/hardware/assembly/index.html)
page, adapted from the field team's *Preparing Bit Tags* (March to July 2023),
covers the same work for BitTag. What it has that this page does not yet is
collected below, by step, with the photos left on that page. Where the two
disagree, both versions are given.

??? note "Before you start: the bench"

    - A temperature-controlled iron with a fine tip: a Hakko FX-951 with a
      T15 ILS fine-point tip, set to 750 °F.
    - Leaded rosin-core solder, 24 gauge (0.02–0.025 in); a Kester 952-D6 flux
      pen; Chem-Wik Lite 0.025 in solder wick.
    - Fume extraction beside the iron (Xytronic 426DLX), or a fume hood.
    - Magnification, and a non-conductive work surface such as a manila folder
      or cardboard.
    - Ceramic-tipped tweezers, to avoid metal-to-metal contact with the board.
    - Keep a working amount of flux remover in a small jar with a lid.

??? note "1. Prepare PCB: why filing matters, labels, and the first drift check"

    - **Filing.** A board with rough edges will not seat properly in the
      programming base. File each side flat.
    - **Labels.** Two-digit codes on a Brother P-touch. *Disagrees with this
      page:* the hardware page uses black type on 9 mm white tape; this page
      prefers white on black. Its tips: 9 pt font (Helvetica works), about
      three spaces between codes so there is room to cut, and underlining to
      show the reading direction. Stick the label on the processor, the large
      chip on the battery side; position it with tweezers, and peel the
      backing with an x-acto blade. **Orient every label the same way**: it
      costs nothing now and saves confusion in the field.
    - **Programming.** *Disagrees with this page:* the hardware page programs
      with STM32CubeProgrammer (Connect, Erase, then download the BitTag `.elf`)
      or a shell script; this page uses Tag Programmer.
    - **First drift check.** After programming, check that the clock drift is
      small and the self-test reports All Passed. Some drift at this stage is
      normal; drift still present at the final check, after coating, means
      something is wrong with the tag.

??? note "2. Coat PCB: dipping, drying, supplies, and removing hangers"

    - Dip to submerge fully, hold 3–4 seconds, and let it drip back into the
      jar for a couple of seconds before hanging over paper towel.
    - *Disagrees with this page:* the hardware page dries tags overnight, or
      about eight hours, "not more than 24 hours; less is better", and has no
      heat cure. This page waits 24 hours, then cures at 80 °C for 17 hours.
    - *Disagrees with this page:* the hardware page says the MG Chemicals
      urethane is no longer sold in small quantities, and suggests Techspray
      2104-12S, brushed rather than dipped: two thickish coats a side, 30–60
      minutes apart. This page uses MG Chemicals 4223F in 55 ml bottles.
    - Clean the lip of the jar with flux cleaner before closing it. Decant a
      working amount from a large jar into a small one for dipping, to keep
      the rest clean.
    - **Removing the hanger:** snip one short wire close to the tag and the
      other part way up, then wiggle the wire gently free. The tag can break
      here.
    - A second coat after a couple of hours adds durability at the cost of
      some weight.

??? note "3. Prepare Batteries: Kapton wrap, and other insulation methods"

    **Kapton wrap**, the hardware page's main method. Use Kapton tape wider
    than the battery.

    1. Stand the battery with its terminals flat on the table, pointing up.
    2. Lay a strip of Kapton over the round face, clear of the terminals,
       holding it by the ends. Do not cut it too long: it curls and sticks to
       itself.
    3. Pick the battery up by the terminals and trim the tape into a T with
       sharp sewing scissors.
    4. Fold the top down, then the sides, smoothing as you go, so the tape
       just overlaps on the back with nothing standing up at the corners.
    5. Rub the edges down and check that no tape touches the terminals.

    Keep fingers off the adhesive; position it with tweezers or a wooden
    stick. **Tape must not touch the battery terminals.**

    **Liquid electrical tape, painted.** Piloted on two tags and worked well:
    fold thin masking tape over the terminals, hold the battery by them, and
    paint the rest. Workable after about an hour; overnight is better. A
    second coat may be worth trying if the weight allows (untested).

    **Liquid electrical tape, dipped.** As on this page. *Disagrees with this
    page:* the hardware page thins it with a few drops of naphtha, this page
    with acetone.

    **Clear polyurethane varnish**, brushed on, was suggested to help bind
    everything together. Untested.

??? note "4. Final Assembly: soldering the battery"

    - Apply flux to the battery attachment points first.
    - Hold the battery with about an inch of masking tape wrapped around the
      back of the tag by the battery stem (the "diving board"), working in
      your hand rather than on the bench, with the terminals over the copper
      contacts.
    - Heat a terminal on its contact for 5–10 seconds, touch the solder, and
      withdraw it once it flows. Spread it with the iron until the contact
      carries a thin, even layer.
    - Press near the terminals as you lift the iron: pressure at the far end of
      the battery lifts the terminals off the contacts.
    - It is fine to leave the first side imperfect, do the second, and come
      back.
    - Check: terminals flat, contacts fully covered, no clumps, terminals far
      enough down the tag to maximize contact, solder shiny and smooth. Lift
      excess with clean solder wick, cutting off the used length each time.
    - **Minimize heating time**, and keep the tip clean of excess solder.

??? note "5. Test and Record Parameters: reject criterion and records"

    - **The final drift check is a reject criterion.** If the clock has
      drifted a lot since the tag was programmed, do not use the tag.
    - The hardware page keeps a spreadsheet with one row per tag: label code,
      UUID, board version, firmware version (the repository hash), and
      battery type. Tag Programmer's record file may already cover this.
    - **Keep the firmware version the same across all tags in an
      experiment.**

??? note "New section: replacing a battery"

    Use a wider iron tip (T12 DL32).

    1. Lay copper wick over the contacts and heat it with the iron, cutting
       fresh wick as it loads up.
    2. Once enough solder is gone, hold the tag in your hand, apply the iron to
       the terminals, and push the old battery off with a little pressure.
    3. Clean the contacts: they need not be bare copper, but should carry only
       a thin layer of solder.
    4. Clean the area with flux cleaner (urethane remover also works), then
       attach the new battery as in Final Assembly.

??? note "New section: handling"

    - Keep tags in separate bags once a battery is attached.
    - Unplug the base before removing a tag from it, especially during final
      setup before deployment.
