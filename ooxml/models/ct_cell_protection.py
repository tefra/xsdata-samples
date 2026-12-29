from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCellProtection:
    class Meta:
        name = "CT_CellProtection"

    locked: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    hidden: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
