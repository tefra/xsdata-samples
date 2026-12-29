from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTlpoint:
    class Meta:
        name = "CT_TLPoint"

    x: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
    y: int | str = field(
        metadata={
            "type": "Attribute",
        }
    )
