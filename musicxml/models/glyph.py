from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Glyph:
    class Meta:
        name = "glyph"

    type_value: str = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    value: str = field()
