from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_pane import StPane

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtSelection:
    class Meta:
        name = "CT_Selection"

    pane: StPane = field(
        default=StPane.TOP_LEFT,
        metadata={
            "type": "Attribute",
        },
    )
    active_cell: str | None = field(
        default=None,
        metadata={
            "name": "activeCell",
            "type": "Attribute",
        },
    )
    active_cell_id: int = field(
        default=0,
        metadata={
            "name": "activeCellId",
            "type": "Attribute",
        },
    )
    sqref: list[str] = field(
        default_factory=lambda: [
            "A1",
        ],
        metadata={
            "type": "Attribute",
            "tokens": True,
        },
    )
