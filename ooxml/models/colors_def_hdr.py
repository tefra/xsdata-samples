from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_color_transform_header import CtColorTransformHeader

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class ColorsDefHdr(CtColorTransformHeader):
    class Meta:
        name = "colorsDefHdr"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/diagram"
