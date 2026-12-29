from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_diagram_definition_header_lst import (
    CtDiagramDefinitionHeaderLst,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class LayoutDefHdrLst(CtDiagramDefinitionHeaderLst):
    class Meta:
        name = "layoutDefHdrLst"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/diagram"
