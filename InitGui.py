# LoomCAD FreeCAD GUI workbench registration
import os
import FreeCAD as App
import FreeCADGui as Gui


class LoomCADWorkbench(Gui.Workbench):
    MenuText = "LoomCAD"
    ToolTip = "Automotive & Custom Wiring Harness Workbench"

    def GetIcon(self):
        import loomcad
        icon_path = os.path.join(os.path.dirname(loomcad.__file__), "..", "resources", "icons", "loomcad.svg")
        return os.path.abspath(icon_path)

    def Initialize(self):
        from loomcad import commands
        self.command_list = [
            "LoomCAD_ImportWireViz",
            "LoomCAD_RebuildWires",
            "LoomCAD_ExportBOM",
        ]
        self.appendToolbar("LoomCAD Tools", self.command_list)
        self.appendMenu("&LoomCAD", self.command_list)

    def Activated(self):
        App.Console.PrintMessage("LoomCAD Workbench activated.\n")

    def Deactivated(self):
        pass

    def GetClassName(self):
        return "Gui::PythonWorkbench"


Gui.addWorkbench(LoomCADWorkbench())
