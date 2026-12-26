from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Creator:
    class Meta:
        name = "creator"

    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    value: str = field()
