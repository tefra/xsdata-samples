from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_diagram_definition import CtDiagramDefinition

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class LayoutDef(CtDiagramDefinition):
    class Meta:
        name = "layoutDef"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/diagram"
