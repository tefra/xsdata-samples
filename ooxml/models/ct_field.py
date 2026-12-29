from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtField:
    class Meta:
        name = "CT_Field"

    x: int = field(
        metadata={
            "type": "Attribute",
        }
    )
