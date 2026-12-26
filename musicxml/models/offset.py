from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.offset_sound import OffsetSound


@dataclass(kw_only=True)
class Offset:
    class Meta:
        name = "offset"

    sound: OffsetSound | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
