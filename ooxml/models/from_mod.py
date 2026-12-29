from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_marker_3 import CtMarker3

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
)


@dataclass(kw_only=True)
class From(CtMarker3):
    class Meta:
        name = "from"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
