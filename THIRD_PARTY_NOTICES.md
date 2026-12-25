# Third-party notices

[简体中文](THIRD_PARTY_NOTICES.zh-CN.md) · [README](README.md)

The custom AeroLights license applies to the owner's original copyrightable project material only. The author has requested publication of the exact integrated R93AF PCB design and CAM, including A/B decorative boards, with all original source data and relevant notices preserved. The release does not claim to grant any third-party right, remove a third-party notice, or establish a third-party authorization that has not been confirmed.

## TI AN043 reference antenna

The core contains the project-local footprint `AL:TI_AN043_IFA_USB_OriginalGerber`, whose original source description identifies the printed 2.4 GHz IFA as derived from TI's `IFA_USB.spl`. The exact accepted core native PCB, its project-local footprint, and corresponding original CAM are published in the context of this integrated AeroLights hardware design, not as redistribution of the original TI reference archive. The radio in R93AF is WCH CH592F, not the CC2511 device identified in the reference.

- Texas Instruments, [AN043 — Small Size 2.4 GHz PCB Antenna (SWRA117D)](https://www.ti.com/lit/an/swra117d/swra117d.pdf#page=4), original IFA reference geometry and source provenance.
- Texas Instruments, [Important Notice and Disclaimer](https://www.ti.com/legal/important-notice-and-disclaimer.html), [Copyright terms](https://www.ti.com/legal/terms-conditions/copyright.html), and [Online Terms of Use](https://www.ti.com/en-us/legal/terms-conditions/terms-of-use).

TI's published notices limit design-resource authorization to applications using specified TI products and do not establish an unconditional redistribution license. Any relevant rights in the reference-derived portion remain with their respective holder; TI's independent permission for this particular CH592F implementation has **not been established**. The owner has expressly directed publication of the actual integrated board and CAM after this boundary was identified, without claiming TI authorization. Functional geometries and copyrightable expression may receive different treatment under applicable law; that question has not been adjudicated or resolved by this technical review. Recipients must independently evaluate relevant terms before reuse or redistribution. No separate original TI `IFA_USB.spl`, DXF, vendor reference archive or PDF is included.

## Aircraft illustration, identifiers and typography

Original Phase01 project notes document manually defined Bezier, circle and geometric artwork based on aircraft dimensions and visual reference, not automatic photographic tracing or copied brand-logo graphics. Airbus, Qantas, A350, VH-OJA and manufacturer/product names identify the represented aircraft or components. Any intellectual property in those third-party names and marks is reserved; no affiliation, endorsement, trademark authorization or rights to original aircraft drawings and photographs are implied. Native decorative artwork and CAM are included at the owner's express direction. Original manufacturer manuals, copyrighted course illustrations and reference photos are not distributed.

Reference only: Airbus [A350 Aircraft Characteristics — Airport and Maintenance Planning](https://aircraft.airbus.com/sites/g/files/jlcbta126/files/2025-07/AC_A350_20250715.pdf). The original project notes record a separate later internal reference revision used in geometric study. The link is not permission to reproduce the reference document.

Phase01 typography uses Saira (Copyright 2020 The Saira Project Authors; [upstream project](https://github.com/Omnibus-Type/Saira)) with custom static widths/weights under SIL OFL 1.1. Production artwork stores lettering as geometry; no font program is bundled. See the [OFL official text](https://openfontlicense.org/open-font-license-official-text/) and [font-use guidance](https://openfontlicense.org/how-to-use-ofl-fonts/) regarding artwork and font-file redistribution.

## KiCad component data and JLC EDA template

The native KiCad 10.0.9 project includes the actual referenced project-local component definitions and nominal engineering models. Their original source metadata is preserved. No official KiCad program executable or wholesale KiCad library collection is bundled. Any KiCad-derived standard library data remains governed by its applicable original terms; standalone library extracts are not automatically relicensed by this project. The [KiCad library license](https://www.kicad.org/libraries/license/) describes CC BY-SA 4.0 and the design-file/output exception, which does not automatically cover independently redistributed library collections. See also [KiCad licenses](https://www.kicad.org/about/licenses/). Manufacturer package names and functional dimensions do not imply rights in original manufacturer documents. The nominal component models are engineering reconstructions, not OEM-certified native models.

The exact A/B native *.epro2 projects include the JLCEDA logo embedded in the default schematic template, with its original asset data and credit preserved. This is a third-party EDA resource, not an original AeroLights logo; it is not relicensed by the custom license. Native design sources are included as the owner requested; no template asset is distributed as an independently rebranded or relicensed file.

## Material not reproduced

No original OEM reference drawings or manuals, datasheets, original aircraft photographs, courseware, raw supplier product listings, private procurement records, external font programs, third-party application executable, firmware SDK, promotional footage or audio are bundled. The full assembly reconstruction archive remains separate; an original, mechanically independent frame-only recipe and geometry inputs are provided. Its separately installed dependencies are governed by their respective licenses.
