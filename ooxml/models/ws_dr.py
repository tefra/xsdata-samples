from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_drawing_2 import CtDrawing2

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
)


@dataclass(kw_only=True)
class WsDr(CtDrawing2):
    class Meta:
        name = "wsDr"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
