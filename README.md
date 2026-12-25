# AeroLights D5

**航空灯光纪念卡 · R93AF · Non-commercial source-available hardware**

AeroLights D5 is a compact double-sided aviation-light commemorative card design, with 64 independent LEDs (32 front + 32 rear), CH592F BLE, passive NT3H2111 NFC, USB-C charging, and a sealed assembly design intent. This public source snapshot is based on the actual R93AF engineering revision, nominal **96 × 62 × 4.98 mm**, using a **1.0 mm four-layer core** and two **0.8 mm decorative boards**. A later 3.98 mm promotional render is not a completed alternative hardware revision.

## What's available / 已公开的文件

| Directory | Content |
|---|---|
| `hardware/core/` | Native KiCad 10.0.9 schematic pages, project settings and authored design rules |
| `hardware/manufacturing/core/` | Original R93AF BOM and CPL tables (conditional sample-engineering documents, not order-ready) |
| `hardware/optics/` | Actual optical map and 64 independent LED control positions |
| `hardware/mechanical/exports/` | Original one-piece frame STEP/STL and plain decorative-substrate geometry STEP |
| `hardware/mechanical/frame_source/` | Isolated frame-only digital reconstruction recipe, original frame WKT inputs and pinned dependencies |
| `verification/` | Original digital ERC/DRC evidence, scoped exceptions, light-map and charge/sleep calculations |

## Important: incomplete public hardware source / 当前不是完整生产源

The complete R93AF PCB layout, full Gerber manufacturing files, standalone component-library collection, native decorative artwork/EDA projects, and full assembly source are **not in this public snapshot**. The exact PCB contains a directly TI-AN043-reference-derived IFA antenna layout whose publication permission in this CH592F implementation is not established. Native decorative source also includes a third-party EDA template asset and aircraft identifiers. Those materials are retained separately while the applicable rights are reviewed. There is no firmware or Android source in this hardware-only revision.

The public files are inspectable but **cannot be used as a complete manufacturing or assembly package**. See [release status](RELEASE_GATE.md) and [third-party rights](THIRD_PARTY_NOTICES.md). No original vendor datasheets, third-party reference photos or artwork, promotional music, private procurement records, or credentials are included.

## Engineering state / 验证口径

Original R93AF design checks: active ERC 0, active DRC 0, unconnected 0, schematic-board parity differences 0; the corresponding all-severity records contain 50 object-scoped ERC and 14 object-scoped DRC exceptions. These are original digital reports of the withheld exact board, not tests of a complete PCB in this repository. The original exact R93AF native PCB sha256 is `d9da91620c486eb2d986621830e7b428e7670638bd5a0b674bc0e58bf5f75343`. No real hardware production, battery safety, ingress protection (IP), optical, RF, or regulatory certification is asserted. See the original recorded evidence.

## License / 许可

Copyright (c) 2026 eldon.

[**AeroLights Non-Commercial Source License v1.0**](LICENSE) — a custom source-available license, not OSI-approved open source or OSHWA-certified hardware. Personal non-commercial study, modification, personal fabrication where permitted, and free same-license sharing are allowed on the terms of the license. Commercial manufacture, paid fabrication or assembly, group-buying services, sale, crowdfunding or commercial promotional use require prior written permission from the copyright owner. No rights in third-party materials are granted.

仅已公开的权利人原创设计文件适用英文自定义许可，修改版须按同一许可分享；禁止收费代工、团购、销售或变相商业使用。原版工程数字审查不等于实物验证，当前公开范围不完整，不可直接用来下单生产。
