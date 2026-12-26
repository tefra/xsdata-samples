from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Encoder:
    class Meta:
        name = "encoder"

    type_value: str | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    value: str = field()
