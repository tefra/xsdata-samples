from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_style_definition_header import CtStyleDefinitionHeader

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtStyleDefinitionHeaderLst:
    class Meta:
        name = "CT_StyleDefinitionHeaderLst"

    style_def_hdr: list[CtStyleDefinitionHeader] = field(
        default_factory=list,
        metadata={
            "name": "styleDefHdr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
