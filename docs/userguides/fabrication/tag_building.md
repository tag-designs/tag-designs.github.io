---
render_macros: true
---

# Building Tags from PCBs

<!-- The tools and supplies tables below are generated from materials.yaml by
     the macros in main.py at the repository root. Edit the YAML, not this page. -->

This document provides guidance on "building" tags from the boards received from the fabrication house. For prototypes we have primarily used jlcpcb and pcbway while for volume production we have primarily used circuit hub. The boards, as received, need some cleanup around the edges (typically small fiberglass nubs around the perimeter), programming, coating, battery attachement, etc.  While there are quite a few steps, none require sophisticated tools or processes.  All of the tools and supplies used are shown throughout this tutorial with suggested sources.

## 1. Prepare PCB

The PCBs that are received from the fab house need several steps before they are ready for use.   First they must have any flashing removed with a small needle file so that they fit cleanly into the tag base housing, then they need programming, and finally labeling.  Coating will be handled separately.

1) Cleaning flashing from pcb

The following image illustrates two tags as received from the fab house.  Notice that there are tiny nubs and bits of stray fiberglass around the perimenter (also small divots).  These are the result of the method used to separate individual PCBs from an array of PCBs fabricated together.  In this case the PCBs were connected via small fiberglass bridges with small holes drilled.  When the boards are separated by breaking them apart, small bits of fiberglass remain.  These bits are removed by filing.  While I typically use a small swiss needle file, fine emory boards would work too. While the ultimate goal is a good fit in the programming base, you should focus on just removing material that protrudes from the boundary.

 ![raw pcb](Tools/images/raw_pcb.jpg)

2) Labeling

While the processors on tags have internal unique identifiers (UUIDs), it is important that the tags be 
labeled prior to use with a convenient two character code.  We use Brother Ptouch label makers with TZe label material. These hold up well once the tags are coated and are not damaged by the heat used for curing coatings.   We prefer white letters on black labels to minimize bright spots on the tag.  9 point serif fonts with underlining produce labels that fit well on the processor (typically the largest on a tag).  A pair of small sharp scissors and fine point tweezers are needed for cutting and positioning the labels. A flat coffee stirrer is handy for smoothing the label once applied.

3) Programming

Tags are programmed using the tagprogram application.  The use of this is described in the software manual pages.  For the current discussion, the important detail is that, when programming a tag, the previously applied label is supplied.  The programmer stores this in a CSV file along with the tag UUID, the specific firmware that was programmed onto the tag, and the results of running the on-chip tests.



![tag programmer](Tools/images/tagprogrammer.png)






### Tools and Supplies

{{ materials(1) }}


## 2. Coat PCB

Once a tag is labeled and programmed, it is necessary to coat the tag with a conformal coating specifically used for electronics.  We use a urethane based coating, which is harder and more durable than acrylic or silicone alternatives.  This coating requires curing at 65C to be fully hardened.  Before coating, it is essential to protect areas of the tag that should not be coated. These areas include the battery contacts (batteries must be applied later because 65C is too hot for them), the 6 test points used to communicate with tags through the base, and pressure sensor ports.

For masking, we use green 3M 233+ masking tape -- typically 3mm (1/8") wide. This tape was developed for automotive painting and is easy to remove without leaving a residue.  The following figure illustrates two tags with their contact areas masked (note that the removal of excess fiberglass seems poorly done).  On the lower tag, the pressure sensor with its open round port is clear.

![masked tags](Tools/images/masked_tags.jpg)

It is important that the pressure sensor ports be covered to protect them from the coating material.  To do this we buy common rubber (or vinyl) "end caps."  These are much longer than needed so we cut off the tip for use.
The PresTags have an lps27 pressure sensor and a 2mm end cap is a good fit.  The UIUC tags have a bmp585 pressure sensor that requires a 3mm end cap.

![end caps](Tools/images/modified_end_cap.jpg)

After masking, the tags should be carefully cleaned with 99.9% isopropyl alcohol (you might do this after hangers are applied in the next step).  After cleaning you should use nitril gloves to handle the tags.

The initial coating process consists of dipping the tags, suspended on small hangers, into the conformal coating and hanging them to dry overnight.   We make the hangers out of sections of "florist" wire using a diagonal cutters and needle nose pliers.  Florist wire is available in convenient 14" lengths -- you need 22 gauge or finer.

![florist wire](Tools/images/hanger_material.jpg)

The florist wire can be cut into three segements and then bent into a simple hanger.

![hangers](Tools/images/hangers.jpg)

A tag with masking and attached hanger is illustrated 

![tag with hanger](Tools/images/tag_with_hanger.jpg)

The coating we now use is MG Chemicals 4223F urethane which comes in 55ml bottles (one bottle is enough for at least 100 tags).  It's helpful to make a small hook out of stiff wire for lowering the tag into the urethane.  Also, nitrile gloves are essential.  

![coating](Tools/images/coating_materials.jpg)

You will need somewhere to hang the tags to dry after coating.  For years we've used simple hooks made from paper clips.

![hanging tags](Tools/images/hanging_tags.jpg)

The coating process is simple -- dip the tags in the coating (the extra hook is a big help here), then hang them to dry.  After 24 hours they will be safe to handle.  At this point the coating is relatively soft and may be slightly sticky -- wear gloves!  There will be excess coating in the holes and battery mounting areas (tag with making removed):

![coated tag](Tools/images/tag_after_coating.jpg)

It is important to clean the holes and battery mounting areas before heat curing.  The set of tools needed are an x-acto knife, pin vise with 1mm (or smaller) drill bit, and fine tweezers.

![cleaning tools](Tools/images/cleaning_tools.jpg)

Once the tags are cleaned of excess coating, they need to be heat cured.  For this we use a simple food dehydrator -- make sure it can heat to at least 65C. We also use appropriately sized silicone mats.  The elite gourmet we use works well:

![dehydrator](Tools/images/dehydrator.jpg)

Arrange the tags on trays (with silicone mats)

![silicone mats](Tools/images/silicone_mats_with_tag.jpg)

Cure at 65C for 17 hours.  Note in the preceding photo we did not adequately remove the coating from the battery mounting area -- the coating after curing was rock hard and challenging to remove !


### Tools and Supplies

{{ materials(2) }}

## 3. Prepare Batteries

### Tools and Supplies

{{ materials(3) }}

## 4. Final Assembly

### Tools and Supplies

{{ materials(4) }}

## 5. Test and Record Parameters

### Tools and Supplies

{{ materials(5) }}

## All Tools and Supplies

{{ materials_table() }}

The full list is also available as a YAML file: [materials.yaml](materials.yaml).
