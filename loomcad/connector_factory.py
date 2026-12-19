import FreeCAD as App
import Part


def create_parametric_connector(doc, name: str, props: dict, x_offset: float):
    """
    Creates a parametric 3D connector housing with defined rear pin-exit coordinates.
    Supports automotive profiles like AMP JPT / EV1 and Deutsch DT.
    """
    conn_type = str(props.get("type", "Generic")).upper()
    pincount = int(props.get("pincount", 2))
    pinlabels = props.get("pinlabels", [])

    if "JPT" in conn_type or "EV1" in conn_type:
        pitch = 5.0
        width = pincount * pitch + 5.0
        length = 26.0
        height = 14.0
        color = (0.15, 0.15, 0.18)
    elif "DEUTSCH" in conn_type or "DT" in conn_type:
        pitch = 4.5
        cols = max(1, (pincount + 1) // 2) if pincount >= 4 else pincount
        width = cols * pitch + 6.0
        length = 32.0
        height = 18.0 if pincount >= 4 else 12.0
        color = (0.45, 0.47, 0.50)
    else:
        pitch = 4.0
        width = max(10.0, pincount * pitch + 4.0)
        length = 20.0
        height = 10.0
        color = (0.25, 0.28, 0.32)

    housing = Part.makeBox(width, length, height)
    # Add locking latch detail on top
    latch = Part.makeBox(width * 0.5, length * 0.4, 2.5, App.Vector(width * 0.25, length * 0.2, height))
    shape = housing.fuse(latch)

    obj = doc.addObject("Part::Feature", name)
    obj.Label = f"{name} ({props.get('type', 'Conn')})"
    obj.Shape = shape
    obj.Placement.Base = App.Vector(x_offset, 0.0, 0.0)
    if hasattr(obj, "ViewObject") and obj.ViewObject:
        obj.ViewObject.ShapeColor = color

    # Attach metadata properties
    obj.addProperty("App::PropertyString", "ConnectorType", "LoomCAD", "Connector family").ConnectorType = str(props.get("type", "Generic"))
    obj.addProperty("App::PropertyInteger", "PinCount", "LoomCAD", "Number of pins").PinCount = pincount
    obj.addProperty("App::PropertyStringList", "PinLabels", "LoomCAD", "Pin signal names").PinLabels = [str(p) for p in pinlabels]

    # Compute local pin exit points at the rear face (Y = length)
    local_pins = {}
    if ("DEUTSCH" in conn_type or "DT" in conn_type) and pincount >= 4:
        cols = (pincount + 1) // 2
        for p in range(1, pincount + 1):
            row = 0 if p <= cols else 1
            col = (p - 1) if row == 0 else (p - 1 - cols)
            px = 3.0 + (col + 0.5) * pitch
            pz = height * (0.68 if row == 0 else 0.32)
            local_pins[p] = App.Vector(px, length, pz)
    else:
        start_x = (width - (pincount - 1) * pitch) / 2.0
        for p in range(1, pincount + 1):
            px = start_x + (p - 1) * pitch
            pz = height * 0.5
            local_pins[p] = App.Vector(px, length, pz)

    return obj, local_pins, width
