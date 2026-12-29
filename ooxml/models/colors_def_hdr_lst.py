from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_color_transform_header_lst import (
    CtColorTransformHeaderLst,
)

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class ColorsDefHdrLst(CtColorTransformHeaderLst):
    class Meta:
        name = "colorsDefHdrLst"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/diagram"
