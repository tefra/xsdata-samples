from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.from_mod import From
from ooxml.models.to import To

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtObjectAnchor:
    class Meta:
        name = "CT_ObjectAnchor"

    from_value: From = field(
        metadata={
            "name": "from",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    to: To = field(
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/spreadsheetDrawing",
        }
    )
    move_with_cells: bool = field(
        default=False,
        metadata={
            "name": "moveWithCells",
            "type": "Attribute",
        },
    )
    size_with_cells: bool = field(
        default=False,
        metadata={
            "name": "sizeWithCells",
            "type": "Attribute",
        },
    )
