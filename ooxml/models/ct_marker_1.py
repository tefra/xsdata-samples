from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing"


@dataclass(kw_only=True)
class CtMarker1:
    class Meta:
        name = "CT_Marker"

    x: float = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
            "min_inclusive": 0.0,
            "max_inclusive": 1.0,
        }
    )
    y: float = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/chartDrawing",
            "min_inclusive": 0.0,
            "max_inclusive": 1.0,
        }
    )
