# R93AF frame-only source

This isolated recipe contains the original R93AF frame planar booleans and exact relative WKT inputs. It deliberately omits full-PCBA integrity checks and assembly dependencies, including the withheld reference antenna layout and decorative artwork; it does not alter any nominal frame coordinates or operations. The original full R93AF cold-built frame was valid and exported as a watertight STL. The published exact STEP/STL exports are in ../exports/. This separately isolated script was statically checked for complete input and manifest references; a new cold OCP rebuild of the isolated script has not been performed in this publishing task.

Recommended environment: Python 3.12.14 and the pinned packages in requirements.txt. Run:

`python -m pip install -r requirements.txt`

`python rebuild_frame.py --out result`

The source includes no manufacturer reference PDF and no full PCB/assembly. The results are only digital nominal geometry; manufacturing tolerances, materials, fit and sealing still require physical validation.
