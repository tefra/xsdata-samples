from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCellSmartTagPr:
    class Meta:
        name = "CT_CellSmartTagPr"

    key: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    val: str = field(
        metadata={
            "type": "Attribute",
        }
    )
