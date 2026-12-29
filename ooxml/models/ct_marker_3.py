from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
)


@dataclass(kw_only=True)
class CtMarker3:
    class Meta:
        name = "CT_Marker"

    col: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
            "min_inclusive": 0,
        }
    )
    col_off: int | str = field(
        metadata={
            "name": "colOff",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    row: int = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
            "min_inclusive": 0,
        }
    )
    row_off: int | str = field(
        metadata={
            "name": "rowOff",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
