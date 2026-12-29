from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtTextFont:
    class Meta:
        name = "CT_TextFont"

    typeface: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    panose: bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "length": 10,
            "format": "base16",
        },
    )
    pitch_family: str = field(
        default="0",
        metadata={
            "name": "pitchFamily",
            "type": "Attribute",
        },
    )
    charset: int = field(
        default=1,
        metadata={
            "type": "Attribute",
        },
    )
