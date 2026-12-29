from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtPrintOptions:
    class Meta:
        name = "CT_PrintOptions"

    horizontal_centered: bool = field(
        default=False,
        metadata={
            "name": "horizontalCentered",
            "type": "Attribute",
        },
    )
    vertical_centered: bool = field(
        default=False,
        metadata={
            "name": "verticalCentered",
            "type": "Attribute",
        },
    )
    headings: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
    grid_lines: bool = field(
        default=False,
        metadata={
            "name": "gridLines",
            "type": "Attribute",
        },
    )
    grid_lines_set: bool = field(
        default=True,
        metadata={
            "name": "gridLinesSet",
            "type": "Attribute",
        },
    )
