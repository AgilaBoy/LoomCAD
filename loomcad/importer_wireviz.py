import os
import FreeCAD as App
import FreeCADGui as Gui
import Part
import Draft
from PySide import QtGui

from loomcad.colors import parse_color_rgb, gauge_to_outer_radius_mm
from loomcad.connector_factory import create_parametric_connector

try:
    import yaml
except ImportError:
    yaml = None


def rebuild_wire_sheaths(doc):
    """Rebuilds 3D pipe sheaths along all editable WirePath splines in the document."""
    sheath_group = doc.getObject("WireSheaths")
    if not sheath_group:
        sheath_group = doc.addObject("App::DocumentObjectGroup", "WireSheaths")

    # Remove old sheaths
    for child in list(sheath_group.Group):
        doc.removeObject(child.Name)

    count = 0
    for obj in doc.Objects:
        if hasattr(obj, "LoomRole") and obj.LoomRole == "WirePath":
            if not hasattr(obj, "Shape") or obj.Shape.isNull():
                continue
            radius = getattr(obj, "OuterRadius", 1.0)
            color_code = getattr(obj, "ColorCode", "GY")
            rgb = parse_color_rgb(color_code)

            try:
                edge = obj.Shape.Edges[0]
                start_pt = edge.valueAt(edge.FirstParameter)
                tangent = edge.tangentAt(edge.FirstParameter)
                circle = Part.makeCircle(radius, start_pt, tangent)
                profile = Part.Wire([circle])
                pipe = Part.Wire([edge]).makePipeShell([profile], True, True)

                sheath = doc.addObject("Part::Feature", f"{obj.Name}_3D")
                sheath.Label = f"{obj.Label} [3D]"
                sheath.Shape = pipe
                if hasattr(sheath, "ViewObject") and sheath.ViewObject:
                    sheath.ViewObject.ShapeColor = rgb
                sheath_group.addObject(sheath)
                count += 1
            except Exception as e:
                App.Console.PrintWarning(f"Could not sweep {obj.Label}: {e}\n")

    doc.recompute()
    return count


def import_wireviz_yaml(file_path=None):
    if yaml is None:
        QtGui.QMessageBox.critical(
            None,
            "Missing Dependency",
            "PyYAML is not installed in FreeCAD's Python environment.",
        )
        return

    if not file_path:
        file_path, _ = QtGui.QFileDialog.getOpenFileName(
            None, "Select WireViz YAML File", "", "WireViz YAML (*.yml *.yaml)"
        )
    if not file_path or not os.path.exists(file_path):
        return

    with open(file_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}

    doc = App.ActiveDocument or App.newDocument("LoomCAD_Harness")
    conn_group = doc.getObject("Connectors") or doc.addObject("App::DocumentObjectGroup", "Connectors")
    path_group = doc.getObject("WirePaths") or doc.addObject("App::DocumentObjectGroup", "WirePaths")

    connectors = data.get("connectors", {})
    cables = data.get("cables", {})
    connections = data.get("connections", [])

    conn_objects = {}
    local_pin_map = {}
    x_cursor = 0.0

    for conn_name, props in connectors.items():
        obj, local_pins, width = create_parametric_connector(doc, conn_name, props or {}, x_cursor)
        conn_group.addObject(obj)
        conn_objects[conn_name] = obj
        local_pin_map[conn_name] = local_pins
        x_cursor += width + 45.0

    wire_counter = 1
    for block in connections:
        if not isinstance(block, list) or len(block) < 3:
            continue

        c1_entry, cable_entry, c2_entry = block[0], block[1], block[2]
        c1_name, c1_pins = list(c1_entry.items())[0]
        cable_name, cable_wires = list(cable_entry.items())[0]
        c2_name, c2_pins = list(c2_entry.items())[0]

        if not isinstance(c1_pins, list):
            c1_pins = [c1_pins]
        if not isinstance(c2_pins, list):
            c2_pins = [c2_pins]
        if not isinstance(cable_wires, list):
            cable_wires = [cable_wires]

        cable_props = cables.get(cable_name, {}) or {}
        colors = cable_props.get("colors", ["GY"] * len(cable_wires))
        gauge_str = str(cable_props.get("gauge", "0.75 mm2"))
        outer_r = gauge_to_outer_radius_mm(gauge_str)

        c1_obj = conn_objects.get(c1_name)
        c2_obj = conn_objects.get(c2_name)
        if not c1_obj or not c2_obj:
            continue

        for idx in range(len(cable_wires)):
            p1_num = c1_pins[idx]
            p2_num = c2_pins[idx]
            lp1 = local_pin_map.get(c1_name, {}).get(p1_num)
            lp2 = local_pin_map.get(c2_name, {}).get(p2_num)
            if lp1 is None or lp2 is None:
                continue

            wp1 = c1_obj.Placement.multVec(lp1)
            wp2 = c2_obj.Placement.multVec(lp2)

            p1_exit = wp1 + App.Vector(0, 20.0, 0)
            p2_exit = wp2 + App.Vector(0, 20.0, 0)
            mid = (p1_exit + p2_exit) * 0.5 + App.Vector(0, 35.0 + wire_counter * 2.5, 0)

            spline = Draft.makeBSpline([wp1, p1_exit, mid, p2_exit, wp2], closed=False)
            col_code = colors[idx] if idx < len(colors) else "GY"
            spline.Label = f"{cable_name}_W{cable_wires[idx]}_{col_code}"

            spline.addProperty("App::PropertyString", "LoomRole", "LoomCAD", "Role").LoomRole = "WirePath"
            spline.addProperty("App::PropertyString", "CableName", "LoomCAD", "Cable ID").CableName = str(cable_name)
            spline.addProperty("App::PropertyString", "ColorCode", "LoomCAD", "DIN color").ColorCode = str(col_code)
            spline.addProperty("App::PropertyString", "Gauge", "LoomCAD", "Wire gauge").Gauge = gauge_str
            spline.addProperty("App::PropertyFloat", "OuterRadius", "LoomCAD", "Outer radius mm").OuterRadius = outer_r
            spline.addProperty("App::PropertyString", "FromConn", "LoomCAD", "Source").FromConn = f"{c1_name}:{p1_num}"
            spline.addProperty("App::PropertyString", "ToConn", "LoomCAD", "Target").ToConn = f"{c2_name}:{p2_num}"

            path_group.addObject(spline)
            wire_counter += 1

    doc.recompute()
    rebuild_wire_sheaths(doc)
    Gui.SendMsgToActiveView("ViewFit")
    App.Console.PrintMessage(f"LoomCAD: Imported {len(conn_objects)} connectors and {wire_counter - 1} wires.\n")
