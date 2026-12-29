from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTuple:
    class Meta:
        name = "CT_Tuple"

    fld: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    hier: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    item: int = field(
        metadata={
            "type": "Attribute",
        }
    )
