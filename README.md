# LoomCAD

**[Deutsche Version (README.de.md)](README.de.md)**

**LoomCAD** is an open-source **FreeCAD Workbench** dedicated to designing, routing, and documenting automotive and custom wiring harnesses. It bridges the gap between logical wiring definitions (**WireViz** YAML format) and 3D mechanical CAD routing inside FreeCAD.

> **Project Philosophy:** LoomCAD is not intended to compete with the general-purpose FreeCAD *Cables Workbench* (which focuses on architectural/industrial routing and conduits). Instead, LoomCAD complements FreeCAD with domain-specific automotive harness features: DIN color codes, crimp pinouts, automotive connector libraries, 3D centerline length calculation, and cut-list / BOM generation.

---

## Features (v0.1.0)

* **WireViz YAML Importer:** Import `.yml` / `.yaml` harness definitions directly into FreeCAD.
* **Automotive Connector Generator:** Automatically generates parametric 3D connector housings (AMP Junior Power Timer / EV1, Deutsch DT, generic multi-pin headers) or loads custom `.step` files with defined pin exit vectors.
* **Editable 3D Wire Routing:** Creates true 3D B-Spline centerlines (`LoomWire`) with automatic outer diameter calculation (copper gauge + FLRY insulation) and DIN/automotive color coding (including dual-color stripes).
* **BOM & Cut-List Exporter:** Calculates exact 3D centerline lengths in millimeters, adds configurable crimp/stripping allowances, aggregates total cable lengths by gauge & color, and counts required crimp terminals and wire seals.
* **Example Harness Included:** Comes with a ready-to-test Opel/Vauxhall Vectra B (X18XE / Simtec 56.5) injector & ECU breakout harness example.

---

## Installation

1. Download or clone this repository into your FreeCAD `Mod` directory:
   * **Linux:** `~/.local/share/FreeCAD/Mod/LoomCAD`
   * **Windows:** `%APPDATA%\FreeCAD\Mod\LoomCAD`
   * **macOS:** `~/Library/Application Support/FreeCAD/Mod/LoomCAD`
2. Ensure `PyYAML` is available in FreeCAD's Python environment (included by default in FreeCAD 0.21+ / 1.0+).
3. Restart FreeCAD and select **LoomCAD** from the Workbench dropdown menu.

---

## Quick Start

1. Switch to the **LoomCAD** workbench.
2. Click **Import WireViz YAML** in the toolbar and select `examples/vectra_b_x18xe_sample.yml`.
3. Use FreeCAD's **Transform** tool (right-click a connector -> *Transform*) to position connectors in your 3D engine bay (or align them over calibrated reference photos).
4. Adjust wire routing paths by editing the control points of the generated `WirePath` curves.
5. Click **Export BOM & Cut-List** to generate a semicolon-delimited `.csv` spreadsheet for ordering FLRY cables, terminals, and seals.

---

## Roadmap

* [ ] **v0.2:** Built-in 2.5D Photo Calibration helper (Top/Side engine bay reference planes).
* [ ] **v0.3:** Community library of license-free parametric & STEP automotive connectors (AMP JPT, Deutsch DT/DTM, Bosch EV1/EV6, AMP Superseal) with JSON pin-coordinate maps.
* [ ] **v0.4:** 2D Nailboard / Formboard flattening export (SVG / TechDraw) for 1:1 physical harness assembly.
* [ ] **v0.5:** Bidirectional sync back to WireViz YAML (updating cable lengths automatically).

---

## License

MIT License – free to use, modify, and contribute.
