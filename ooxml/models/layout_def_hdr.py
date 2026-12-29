from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_diagram_definition_header import CtDiagramDefinitionHeader

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class LayoutDefHdr(CtDiagramDefinitionHeader):
    class Meta:
        name = "layoutDefHdr"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/diagram"
