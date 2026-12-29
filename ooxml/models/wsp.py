from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_wordprocessing_shape import CtWordprocessingShape

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class Wsp(CtWordprocessingShape):
    class Meta:
        name = "wsp"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
