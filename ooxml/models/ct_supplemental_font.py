from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtSupplementalFont:
    class Meta:
        name = "CT_SupplementalFont"

    script: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    typeface: str = field(
        metadata={
            "type": "Attribute",
        }
    )
