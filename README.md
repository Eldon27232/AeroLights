# AeroLights D5

[简体中文](README.zh-CN.md) · [English license](LICENSE) · [许可证中文译文](LICENSE.zh-CN.md)

**Aviation-light commemorative card · R93AF · Non-commercial source-available hardware**

AeroLights D5 is a compact double-sided aviation-light commemorative card with 64 independently controllable LEDs (32 front + 32 rear), CH592F BLE, passive NT3H2111 NFC, a rechargeable UFX023540 cell, USB-C charging, and sealed assembly design intent. This repository contains the actual R93AF engineering revision: nominal **96 × 62 × 4.98 mm**, **1.0 mm four-layer core PCB**, and two **0.8 mm** full decorative PCBs. The later 3.98 mm promotional model was not an independently verified electrical/mechanical hardware revision.

## Published engineering files

| Directory | Content |
|---|---|
| [hardware/core/](hardware/core/) | Complete editable R93AF KiCad 10.0.9 project: schematic pages, full PCB layout, rules, project-local symbols, referenced footprints and models |
| [hardware/manufacturing/core/](hardware/manufacturing/core/) | Original ordinary four-layer [Gerber ZIP](hardware/manufacturing/core/Gerber.zip), [14 individual CAM files](hardware/manufacturing/core/CAM/), BOM/CPL and conditional process tables |
| [hardware/decoration/](hardware/decoration/) | Exact R90A1 A/B native JLC EDA Professional decorative-board projects and expanded editable native sources |
| [hardware/manufacturing/decoration/](hardware/manufacturing/decoration/) | Original A and B decorative-board Gerber ZIPs, each with 11 individual CAM files |
| [hardware/optics/](hardware/optics/) | Exact 64 optical axes and independent LED control mapping |
| [hardware/mechanical/exports/](hardware/mechanical/exports/) | Original one-piece frame STEP/STL and plain front/back decorative-substrate STEP |
| [hardware/mechanical/frame_source/](hardware/mechanical/frame_source/) | Isolated frame-only recipe, 30 original frame WKT inputs, pinned dependencies |
| [verification/](verification/) | Original digital checks and scoped exceptions, light mapping and charge/sleep calculations |

The full core PCB and both decorative PCB layouts and their original manufacturing CAM are now published as part of the owner's integrated engineering design. [SOURCE_MANIFEST.json](SOURCE_MANIFEST.json) records exact original archive/layout and file checksums. The full mechanical assembly reconstruction archive, vendor original reference files, original media, and private procurement information are not part of this repository. No completed firmware or Android application was developed in this hardware-only revision.

## Third-party rights

The PCB contains a TI AN043-reference-derived IFA antenna footprint, and native decoration projects contain a JLC EDA default template asset and aircraft identifiers. The owner has chosen to publish the exact integrated project layouts and CAM. The AeroLights license covers only the owner's own rights; it does **not** relicense third-party reference designs, trademarks, software/template assets or other third-party material, or attest to their independent permissions. The reference-derived material remains subject to applicable rights and terms. See [third-party notices](THIRD_PARTY_NOTICES.md) and [release status](RELEASE_GATE.md) for details before reuse, modification, redistribution, or manufacture. No original TI Gerber/DXF reference archive, vendor reference document, aircraft photographs, promotional music or private data is separately distributed.

## Engineering status

Original R93AF digital checks: active ERC 0, active DRC 0, unconnected 0, schematic-board parity differences 0. All-severity reports preserve 50 object-scoped ERC and 14 object-scoped DRC exceptions; no whole rule categories were disabled. The original exact native PCB SHA-256 is `d9da91620c486eb2d986621830e7b428e7670638bd5a0b674bc0e58bf5f75343`. The frame-only isolated script was statically checked; its exported R93AF frame comes from the previously verified digital engineering build, not a newly measured sample.

These are engineering sample files, not a manufacturing release, safety certification, or proof of real-world waterproofing or RF, battery, or optical performance. Physical validation and lawful manufacturing remain the recipient's responsibility.

## License

Copyright (c) 2026 eldon.

[**AeroLights Non-Commercial Source License v1.0**](LICENSE) — a custom non-commercial source-available license, **not** OSI-approved open source or OSHWA-certified open hardware. Personal non-commercial study, modification, personal fabrication where authorized, and free share-alike distribution are permitted under the license. Commercial manufacture, paid fabrication or assembly, group orders, sale, crowdfunding or commercial promotion require the owner's written authorization. The original English license governs; the [Chinese translation](LICENSE.zh-CN.md) is provided for reference. No other party's rights are granted.
