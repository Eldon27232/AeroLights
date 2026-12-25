# Third-party notices and author review boundary

The proposed AeroLights license does not grant rights to any separately protected third-party material. This public snapshot excludes certain complete engineering source with unresolved redistribution conditions. Such material is not designated for publication under the custom AeroLights license.

## 1. TI AN043 reference antenna — publication gate

The withheld exact core includes the custom KiCad footprint named TI_AN043_IFA_USB_OriginalGerber; its source description states that the printed 2.4 GHz IFA is derived directly from TI's IFA_USB.spl. The withheld exact board, its Gerber exports, and a duplicate native PCB inside the full mechanical reconstruction folder therefore carry the reference-derived antenna geometry. None of them is included in this public repository. The radio MCU used here is WCH CH592F, not the CC2511 identified in TI's AN043 reference. Do not designate the TI material or rights in it under the custom AeroLights license.

- Texas Instruments, [AN043 — Small Size 2.4 GHz PCB Antenna (SWRA117D)](https://www.ti.com/lit/an/swra117d/swra117d.pdf#page=4), describes the published IFA reference files and use of exact layout.
- Texas Instruments, [Important Notice and Disclaimer](https://www.ti.com/legal/important-notice-and-disclaimer.html), limits design-resource permission to development of applications using the identified TI products and does not provide a general right of redistribution.
- Texas Instruments, [Copyright terms](https://www.ti.com/legal/terms-conditions/copyright.html), and [online terms](https://www.ti.com/en-us/legal/terms-conditions/terms-of-use).

The engineering geometry may involve unprotectable functional dimensions; its legal status is not determined by this technical review. No specific license validating public distribution of the reference-derived layout in this distinct-radio project was established. Before full public release obtain applicable permission or commission an independently designed and validated replacement antenna. Do not quietly modify the accepted R93AF project or assert infringement merely from this finding.

## 2. Aircraft illustrations, product names and font

Existing Phase01 provenance notes record original, manually specified Bezier, circle and geometric artwork based on factual dimensions and visual reference, not automatically traced photographs, and state ordinary lettering was used rather than copied manufacturer logo graphics. References to Airbus, Qantas, A350, VH-OJA and manufacturer/product names identify the represented aircraft and components; they confer no third-party trademark or design rights, affiliation or endorsement. Rights in the original manufacturer drawings, educational diagrams, reference photographs and courseware are reserved by their owners. None of those original reference documents or photos is bundled in this release. The original author documentation disclosed that aircraft reference-document redistribution permission was not obtained. Independently verify public artwork and brand use as appropriate; the A/B decorative projects are held in author review pending that check.

Source provenance: Airbus [A350 Aircraft Characteristics — Airport and Maintenance Planning](https://aircraft.airbus.com/sites/g/files/jlcbta126/files/2025-07/AC_A350_20250715.pdf), published aircraft reference; the original project notes identify the separate internal 2026 revision used in geometric research. Link is a public reference only, not a grant to redistribute the document.

The earlier typography uses Saira (Copyright 2020 The Saira Project Authors), with custom static widths/weights under SIL OFL 1.1 as documented in Phase01. The manufacturing design stores lettering as geometric artwork; no original or modified TTF/OTF files are distributed here. The [SIL OFL official text](https://openfontlicense.org/open-font-license-official-text/) and [font-use guidance](https://openfontlicense.org/how-to-use-ofl-fonts/) distinguish documents and artwork made with a font from redistribution of the font program itself. Saira: [upstream project](https://github.com/Omnibus-Type/Saira).

## 3. KiCad files and component data

The KiCad 10.0.9 project uses the project-local AL library with original AeroLights source/library metadata. Manufacturer part names, footprint pad geometry based on package specifications, and nominal engineering-model dimensions are not claims of ownership over manufacturer documentation. The custom copyright license applies only to material the Licensor controls. Any KiCad library material that is present remains subject to its original license and applicable exception, and separately redistributed library entries should be subjected to individual provenance review, rather than relicensed under an incompatible non-commercial condition. No official KiCad library collection or program executable is bundled.

Official [KiCad library license](https://www.kicad.org/libraries/license/) (CC-BY-SA 4.0 with design-file/output exception; the exception does not extend to standalone redistributed library collections). Official [KiCad licenses](https://www.kicad.org/about/licenses/). Standalone project-local libraries are retained in the owner-only engineering archive, not in this public snapshot. Native schematic design pages retain embedded symbols; the public subset has no reference-derived PCB footprint artwork.

## 4. JLC EDA template and USB reference drawing

The withheld two exact *.epro2 project archives include a JLCEDA SVG logo embedded by the native schematic template (with its own author credit); it is not an AeroLights brand asset or independently relicensed material. The full native projects are author review only until the template redistribution question is cleared or the logo is appropriately removed from a publication copy and native integrity is re-verified. The actual PCB artwork has not been changed.

The mechanical portable source's manufacturer USB drawing R92_HQ_USB_OEM_G11946289.pdf (original SHA-256 1f161dd466fb993ced63f8ab8f67bb39b080036722c185eb493c09b9bac2f9cd) is excluded. It was reference evidence, not read by the actual rebuild routine. Obtaining the external drawing separately may be needed for independent supplemental process verification. The owner-only stock component envelope models are project-authored nominal engineering reconstructions, not OEM-certified native models.

## 5. Other material excluded from the public snapshot

Vendor product listings, price screenshots, coupon/order details, raw procurement HTML, original manuals/datasheets, source reference images, media assets, V1/V2 brand assets, and promotional source audio/footage/output videos are not part of this package or granted this license. No user music is included. No third-party executable application or firmware SDK is bundled. Mechanical reconstruction dependencies (cadquery-ocp, Shapely, NumPy, Trimesh) are separately installed by the recipient under their own terms. 
