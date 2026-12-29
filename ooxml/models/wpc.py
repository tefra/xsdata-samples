from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_wordprocessing_canvas import CtWordprocessingCanvas

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
)


@dataclass(kw_only=True)
class Wpc(CtWordprocessingCanvas):
    class Meta:
        name = "wpc"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
