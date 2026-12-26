from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.first_fret_location import FirstFretLocation


@dataclass(kw_only=True)
class FirstFret:
    class Meta:
        name = "first-fret"

    text: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    location: FirstFretLocation | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
