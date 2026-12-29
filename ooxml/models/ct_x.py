from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtX:
    class Meta:
        name = "CT_X"

    v: int = field(
        default=0,
        metadata={
            "type": "Attribute",
        },
    )
