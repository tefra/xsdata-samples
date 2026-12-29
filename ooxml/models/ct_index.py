from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtIndex:
    class Meta:
        name = "CT_Index"

    v: int = field(
        metadata={
            "type": "Attribute",
        }
    )
