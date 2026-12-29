from __future__ import annotations

from dataclasses import dataclass

from ooxml.models.ct_drawing_1 import CtDrawing1

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


@dataclass(kw_only=True)
class UserShapes(CtDrawing1):
    class Meta:
        name = "userShapes"
        namespace = "http://schemas.openxmlformats.org/drawingml/2006/chart"
