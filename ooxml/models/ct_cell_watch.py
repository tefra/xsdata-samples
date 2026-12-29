from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCellWatch:
    class Meta:
        name = "CT_CellWatch"

    r: str = field(
        metadata={
            "type": "Attribute",
        }
    )
