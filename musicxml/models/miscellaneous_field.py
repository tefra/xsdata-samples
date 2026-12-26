from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class MiscellaneousField:
    class Meta:
        name = "miscellaneous-field"

    name: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    value: str = field()
