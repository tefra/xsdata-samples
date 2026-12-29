from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtColor3:
    class Meta:
        name = "CT_Color"

    auto: bool | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    indexed: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    rgb: bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "length": 4,
            "format": "base16",
        },
    )
    theme: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    tint: float = field(
        default=0.0,
        metadata={
            "type": "Attribute",
        },
    )
