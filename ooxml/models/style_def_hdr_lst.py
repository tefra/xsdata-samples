from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_style_definition_header_lst import (
    CtStyleDefinitionHeaderLst,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class StyleDefHdrLst(CtStyleDefinitionHeaderLst):
    class Meta:
        name = "styleDefHdrLst"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/diagram"
