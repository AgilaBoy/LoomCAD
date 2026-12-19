import os
import FreeCAD as App
import FreeCADGui as Gui
import loomcad
from loomcad.importer_wireviz import import_wireviz_yaml, rebuild_wire_sheaths
from loomcad.bom_exporter import export_bom_csv


def _icon(name):
    return os.path.abspath(os.path.join(os.path.dirname(loomcad.__file__), "..", "resources", "icons", name))


class CmdImportWireViz:
    def GetResources(self):
        return {
            "Pixmap": _icon("loomcad.svg"),
            "MenuText": "Import WireViz YAML",
            "ToolTip": "Import a WireViz .yml harness definition into 3D",
        }

    def Activated(self):
        import_wireviz_yaml()

    def IsActive(self):
        return True


class CmdRebuildWires:
    def GetResources(self):
        return {
            "Pixmap": _icon("loomcad.svg"),
            "MenuText": "Rebuild 3D Wire Sheaths",
            "ToolTip": "Update 3D colored wire geometry after moving connectors or splines",
        }

    def Activated(self):
        doc = App.ActiveDocument
        if doc:
            count = rebuild_wire_sheaths(doc)
            App.Console.PrintMessage(f"LoomCAD: Rebuilt {count} 3D wire sheaths.\n")

    def IsActive(self):
        return App.ActiveDocument is not None


class CmdExportBOM:
    def GetResources(self):
        return {
            "Pixmap": _icon("loomcad.svg"),
            "MenuText": "Export BOM & Cut-List",
            "ToolTip": "Export wire lengths, cable shopping summary, and connector counts to CSV",
        }

    def Activated(self):
        export_bom_csv()

    def IsActive(self):
        return App.ActiveDocument is not None


Gui.addCommand("LoomCAD_ImportWireViz", CmdImportWireViz())
Gui.addCommand("LoomCAD_RebuildWires", CmdRebuildWires())
Gui.addCommand("LoomCAD_ExportBOM", CmdExportBOM())
