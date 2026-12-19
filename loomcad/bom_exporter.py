import csv
from collections import defaultdict
import FreeCAD as App
from PySide import QtGui


def export_bom_csv():
    doc = App.ActiveDocument
    if not doc:
        QtGui.QMessageBox.warning(None, "LoomCAD", "No active FreeCAD document found.")
        return

    allowance_mm, ok = QtGui.QInputDialog.getDouble(
        None,
        "Crimp & Stripping Allowance",
        "Extra length per wire for stripping & crimping (mm):",
        35.0,
        0.0,
        500.0,
        1,
    )
    if not ok:
        return

    save_path, _ = QtGui.QFileDialog.getSaveFileName(
        None, "Save Harness BOM & Cut-List", "LoomCAD_BOM_CutList.csv", "CSV Files (*.csv)"
    )
    if not save_path:
        return

    wire_rows = []
    cable_summary = defaultdict(float)
    connector_rows = []
    total_contacts = 0

    for obj in doc.Objects:
        if hasattr(obj, "LoomRole") and obj.LoomRole == "WirePath" and hasattr(obj, "Shape"):
            net_mm = obj.Shape.Length
            cut_mm = net_mm + allowance_mm
            gauge = getattr(obj, "Gauge", "0.75 mm2")
            color = getattr(obj, "ColorCode", "GY")
            src = getattr(obj, "FromConn", "")
            dst = getattr(obj, "ToConn", "")

            wire_rows.append([
                obj.Label,
                src,
                dst,
                gauge,
                color,
                f"{net_mm:.1f}",
                f"{cut_mm:.1f}",
                f"{cut_mm / 1000.0:.3f}",
            ])
            cable_summary[(gauge, color)] += cut_mm
            total_contacts += 2

        elif hasattr(obj, "ConnectorType") and hasattr(obj, "PinCount"):
            connector_rows.append([
                obj.Name,
                obj.ConnectorType,
                obj.PinCount,
            ])

    with open(save_path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f, delimiter=";")

        writer.writerow(["=== 1. INDIVIDUAL WIRE CUT-LIST ==="])
        writer.writerow(["Wire", "From", "To", "Gauge", "Color", "Net Length (mm)", "Cut Length (mm)", "Cut Length (m)"])
        writer.writerows(wire_rows)
        writer.writerow([])

        writer.writerow(["=== 2. BULK CABLE SHOPPING SUMMARY (FLRY) ==="])
        writer.writerow(["Gauge", "Color", "Total Cut Length (mm)", "Recommended Order Length (m)"])
        for (gauge, color), total_mm in sorted(cable_summary.items()):
            rec_m = (total_mm / 1000.0) * 1.10  # +10% safety margin
            writer.writerow([gauge, color, f"{total_mm:.1f}", f"{rec_m:.2f}"])
        writer.writerow([])

        writer.writerow(["=== 3. CONNECTORS & TERMINALS ==="])
        writer.writerow(["Connector ID", "Type", "Pin Count"])
        writer.writerows(connector_rows)
        writer.writerow([])
        writer.writerow(["Estimated Crimp Terminals & Single-Wire Seals Needed (incl. 2 endpoints per wire)", total_contacts])

    QtGui.QMessageBox.information(
        None,
        "LoomCAD Export Complete",
        f"Saved cut-list with {len(wire_rows)} wires and {len(connector_rows)} connectors to:\n{save_path}",
    )
