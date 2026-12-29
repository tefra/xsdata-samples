from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_style_definition_header import CtStyleDefinitionHeader

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class StyleDefHdr(CtStyleDefinitionHeader):
    class Meta:
        name = "styleDefHdr"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/diagram"
