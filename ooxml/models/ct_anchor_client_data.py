from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing"
)


@dataclass(kw_only=True)
class CtAnchorClientData:
    class Meta:
        name = "CT_AnchorClientData"

    f_locks_with_sheet: bool = field(
        default=True,
        metadata={
            "name": "fLocksWithSheet",
            "type": "Attribute",
        },
    )
    f_prints_with_sheet: bool = field(
        default=True,
        metadata={
            "name": "fPrintsWithSheet",
            "type": "Attribute",
        },
    )
