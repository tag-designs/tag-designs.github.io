---
description: >-
  How the project is licensed: MIT for its own code, GPL-3.0 for firmware
  images that include ChibiOS, CERN-OHL-P for the hardware designs, and
  where to get the source.
---

# Licenses

The project's own code, host software and firmware alike, is licensed under the
[MIT License](https://github.com/tag-designs/software/blob/main/LICENSE),
Copyright &copy; 2018&ndash;2026 The Trustees of Indiana University. Some
base-firmware files carry their own notice, "Copyright 2018 Geoffrey Brown,
Licensed under the Apache License, Version 2.0", and remain under that license.

The host tools — Tag Programmer, Tag Monitor, Tag Calibrator, Tag View and the
command-line tools — contain no GPL code and are distributed under the MIT
License together with the licenses of the third-party components they include.

The firmware is different. Every tag and base-board firmware image includes the
ChibiOS/RT kernel, OS library and Cortex&#8209;M ports, which are available
only under the
[GNU General Public License, version 3](https://www.gnu.org/licenses/gpl-3.0.html)
(GPL-3.0-only). MIT is compatible with GPL-3.0, so each firmware image as a
whole is conveyed under GPL-3.0, while the MIT grant still applies to the
project's own code taken on its own. The external flash loaders contain no GPL
code.

## Third-party components

The software repository carries one index per side, listing every third-party
component with its version, its license, and which programs it is used in. Each
component has a notice file giving its copyright, where it is used and where its
source is. These are the authoritative lists, kept beside the code they
describe:

[Host tools and their manual](https://github.com/tag-designs/software/blob/main/LICENSES/host/README.md){ .md-button }
[Firmware and flash loaders](https://github.com/tag-designs/software/blob/main/LICENSES/embedded/README.md){ .md-button }

The same files travel with the software itself rather than only living on
GitHub: the host packages install them as `tag_tools/licenses`, builds that
install firmware or loaders place them alongside as `licenses/`, and the
firmware release archive carries them as `firmware/licenses`.

## Getting the source

The complete corresponding source of every program is the
[software repository](https://github.com/tag-designs/software) at the release
tag the package was built from: `vX.Y` for the host tools and the flash
loaders, `fw-vX.Y` for firmware images. For the host tools that includes the
Rust crates pinned by `host/Cargo.lock` and the vcpkg ports at the baseline in
`vcpkg-configuration.json`. For firmware it includes the
[ChibiOS](https://github.com/ChibiOS/ChibiOS) submodule at the commit that
release tag records, which is also written into each image's
`*-build-manifest.json`.

This offer is valid for at least three years from the release date, to anyone
who receives the programs.

### Releases up to v3.5

Host releases up to v3.5 shipped Qt applications (`qtmonitor`, `qtprogram`,
`qtcalibrate` and `sensorviz`), which are no longer built. Two of them
contained GPL code: `sensorviz` statically linked QCustomPlot
(GPL-3.0-or-later), and `qtcalibrate` used Qt Quick 3D and Qt Quick Timeline
(GPL-3.0-only), so as distributed both were covered by GPL-3.0. Their source is
the software repository at the release tag, together with the Qt release from
[the Qt archive](https://download.qt.io/archive/qt/) that the tag names.

## Hardware designs

The board and mechanical designs in the
[hardware repository](https://github.com/tag-designs/hardware) are licensed
under the CERN Open Hardware Licence Version 2 &mdash; Permissive
(`CERN-OHL-P-2.0`), Copyright &copy; 2018&ndash;2026 The Trustees of Indiana
University.

You may use, study, modify, share and distribute the designs, and make and
sell products from them, including in closed products, provided the notices
travel with the source. The designs are distributed without warranty of any
kind; the
[licence text](https://ohwr.org/cern_ohl_p_v2.txt) gives the applicable
conditions.

Of the three CERN licence variants this is the permissive one, matching the
MIT terms the software carries rather than imposing reciprocal obligations the
software side does not have. The `STM32_open_pin_data` submodule is ST's and
carries its own license.

## Citing this work

We request that any use of this work, or of derivatives of this work, in
scientific research appropriately cite our contributions in any publications.

!!! note "Citation pending"

    The preferred citation has not been settled. Until it appears here, please
    [get in touch](../contact.md) and we will tell you what to cite.
