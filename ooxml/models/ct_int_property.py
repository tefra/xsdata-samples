from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtIntProperty:
    class Meta:
        name = "CT_IntProperty"

    val: int = field(
        metadata={
            "type": "Attribute",
        }
    )
