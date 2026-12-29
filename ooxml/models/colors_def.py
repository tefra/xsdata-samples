from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_color_transform import CtColorTransform

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class ColorsDef(CtColorTransform):
    class Meta:
        name = "colorsDef"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/diagram"
