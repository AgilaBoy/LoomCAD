# LoomCAD

**[English Version (README.md)](README.md)**

**LoomCAD** ist eine freie Open-Source-**Workbench für FreeCAD** zur Konstruktion, 3D-Verlegung und Dokumentation von Kfz-, Motorsport- und Custom-Kabelbäumen. Sie verbindet logische Kabelbaum-Definitionen im **WireViz-YAML-Format** mit echter 3D-CAD-Verlegung in FreeCAD, um passgenaue Kabelbäume anhand eines 3D-Modells zu generieren.

> **Projekt-Philosophie:** LoomCAD versteht sich ausdrücklich nicht als Konkurrenz zur bestehenden FreeCAD *Cables Workbench* (die auf allgemeine Elektro-/Gebäudeinstallation und Kabelkanäle ausgelegt ist), sondern als spezialisierte Ergänzung für den Fahrzeugbau: DIN-Kabelfarben, Crimp-Kontakte, Kfz-Steckerbibliotheken, exakte 3D-Mittellinienlängen sowie Zuschnitt- und Einkaufslisten.

---

## Funktionen (v0.1.0)

* **WireViz YAML-Importer:** Importiert `.yml`- / `.yaml`-Kabelbaumdateien direkt nach FreeCAD.
* **Kfz-Stecker-Generator:** Erzeugt parametrische 3D-Steckergehäuse (u. a. AMP Junior Power Timer / EV1, Deutsch DT, Standard-Buchsen) oder lädt eigene `.step`-Dateien mit definierten Pin-Austrittsvektoren.
* **Editierbare 3D-Kabelverlegung:** Erstellt echte 3D-B-Spline-Mittellinien (`WirePath`) inklusive automatischer Außendurchmesser-Berechnung (Kupferquerschnitt + FLRY-Isolierung) und Kfz-Farbcodes (inkl. Zweifarbigkeit).
* **Stücklisten- & Zuschnitt-Exporter:** Liest die exakten 3D-Mittellinienlängen auf den Millimeter aus, addiert einen konfigurierbaren Crimp-/Abisolierzuschlag, summiert die benötigten Meterware-Längen pro Farbe/Querschnitt und zählt Stecker, Kontakte und Einzeladerabdichtungen.
* **Praxis-Beispiel enthalten:** Enthält ein direkt testbares Beispiel für einen Opel Vectra B (X18XE / Simtec 56.5) Einspritz- und Steuergeräte-Kabelbaum.

---

## Installation

1. Dieses Repository herunterladen oder klonen und in den FreeCAD-Ordner `Mod` kopieren:
   * **Linux:** `~/.local/share/FreeCAD/Mod/LoomCAD`
   * **Windows:** `%APPDATA%\FreeCAD\Mod\LoomCAD`
   * **macOS:** `~/Library/Application Support/FreeCAD/Mod/LoomCAD`
2. Sicherstellen, dass `PyYAML` in der FreeCAD-Python-Umgebung vorhanden ist (in FreeCAD 26.3 standardmäßig enthalten).
3. FreeCAD neu starten und im Workbench-Menü **LoomCAD** auswählen.

---

## Schnellstart

1. In FreeCAD zur Workbench **LoomCAD** wechseln.
2. In der Werkzeugleiste auf **Import WireViz YAML** klicken und die Beispieldatei `examples/vectra_b_x18xe_sample.yml` auswählen.
3. Mit dem FreeCAD-Werkzeug **Transformieren** (Rechtsklick auf einen Stecker -> *Transformieren*) die Stecker im 3D-Raum an ihre echte Position im Motorraum schieben (optional anhand skalierter Motorraum-Fotos).
4. Den Kabelverlauf über die Stützpunkte der erzeugten `WirePath`-Kurven anpassen.
5. Auf **Export BOM & Cut-List** klicken, um eine fertig formatierte `.csv`-Datei für Zuschnitt und Einkauf (FLRY-Leitungen, Pins, Dichtungen) zu erzeugen.

---

## Roadmap

* [ ] **v0.2:** Integrierter 2,5D-Foto-Kalibrierungs-Assistent (Motorraumfotos von oben/seitlich 1:1 skalieren).
* [ ] **v0.3:** Offene Community-Bibliothek lizenzfreier parametrischer & STEP-Stecker (AMP JPT, Deutsch DT/DTM, Bosch EV1/EV6, AMP Superseal) inkl. JSON-Pinout-Koordinaten.
* [ ] **v0.4:** 2D-Nagelbrett-Export (Formboard als SVG / TechDraw) im Maßstab 1:1 zum physischen Nachbau auf einer Holzplatte.
* [ ] **v0.5:** Bidirektionaler Rück-Export in die WireViz-YAML-Datei (automatische Aktualisierung der Kabellängen).


