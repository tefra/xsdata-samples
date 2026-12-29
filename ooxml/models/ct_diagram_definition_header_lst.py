from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_diagram_definition_header import CtDiagramDefinitionHeader

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtDiagramDefinitionHeaderLst:
    class Meta:
        name = "CT_DiagramDefinitionHeaderLst"

    layout_def_hdr: list[CtDiagramDefinitionHeader] = field(
        default_factory=list,
        metadata={
            "name": "layoutDefHdr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
