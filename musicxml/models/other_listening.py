from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class OtherListening:
    class Meta:
        name = "other-listening"

    type_value: str = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    time_only: str | None = field(
        default=None,
        metadata={
            "name": "time-only",
            "type": "Attribute",
        },
    )
    player: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "idref": True,
        },
    )
    value: str = field()
