from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_cell_style import CtCellStyle

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCellStyles:
    class Meta:
        name = "CT_CellStyles"

    cell_style: list[CtCellStyle] = field(
        default_factory=list,
        metadata={
            "name": "cellStyle",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/spreadsheetml/2006/main",
            "min_occurs": 1,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
