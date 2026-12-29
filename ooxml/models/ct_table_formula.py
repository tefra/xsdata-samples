from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtTableFormula:
    class Meta:
        name = "CT_TableFormula"

    value: str = field()
    array: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
