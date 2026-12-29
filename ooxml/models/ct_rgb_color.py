from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtRgbColor:
    class Meta:
        name = "CT_RgbColor"

    rgb: bytes | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "length": 4,
            "format": "base16",
        },
    )
