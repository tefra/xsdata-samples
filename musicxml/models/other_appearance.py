from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class OtherAppearance:
    class Meta:
        name = "other-appearance"

    type_value: str = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    value: str = field()
