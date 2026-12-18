---
description: >-
  How to charge tags two days before use: coin-cell tags on the
  Multicharger, what its Go and No Go lights mean, and IMUTag on the
  tagbase-lipo base.
---

# Charge

Charge tags **two days before you need them**. A coin cell reaches its charge
voltage within hours, but it is not full until it has been held there for 48
hours.

## Coin-cell tags

Every tag type except IMUTag runs from a rechargeable Seiko MS coin cell and
charges on the Multicharger.

<div class="grid" markdown>

<div markdown>

Plug the charger into a USB supply and check that its power light is on.
Chargers in a bank share power, so one connected charger powers the rest.

</div>

![Charger powered from USB](images/image18.jpg)

<div markdown>

Remove the nuts and the lid from the charger.

</div>

![Charger with its lid removed](images/image41.jpg)

<div markdown>

Seat the tag fully in the plastic holder.

</div>

![A tag seated in the holder](images/image38.jpg)

<div markdown>

Put the lid back on, lining up the dots on the lid and the holder.

</div>

![Lid in place, dots aligned](images/image24.jpg)

<div markdown>

Tighten the nuts gently, with one finger. The tag's electronics are delicate.

</div>

![Tightening the nuts](images/image33.jpg)

</div>

Check that the tag is making contact: one of the two lights at the front of
the charger is lit. Red **No Go** means the cell is below charge voltage;
green **Go** means it has reached it.

<div class="grid" markdown>

![The red No Go light: below charge voltage](images/image13.jpg)

![The green Go light: at charge voltage, not yet full](images/image12.jpg)

</div>

!!! warning "Green does not mean fully charged"

    **Go** only says that the cell has reached its charge voltage. Leave the
    tag on the charger for **48 hours after the light turns green** to charge
    it fully. The
    [Multicharger page](https://tag-designs.github.io/hardware/chargers/multicharger.html)
    explains why, and which resistor setting suits each cell.

Remove the tag by reversing the steps. A charged tag that is not deployed
keeps its charge for one to two months before it needs charging again.

## IMUTag

IMUTag runs from a 12 mAh LiPo cell rather than a coin cell, and charges on
the [tagbase-lipo](https://tag-designs.github.io/hardware/bases/tagbase-lipo-v1.html)
base, which carries a LiPo charger. It is the same base IMUTag is configured
and downloaded on. Seat the tag in it as for any tag. A charge takes several
hours; leave the tag on the base until the base indicates that it is charged.

!!! danger "Never charge an IMUTag on the Multicharger"

    The Multicharger is designed for MS coin cells only. Charge an IMUTag only
    on the tagbase-lipo base.
