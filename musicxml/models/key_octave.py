from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.key_octave_cancel import KeyOctaveCancel


@dataclass(kw_only=True)
class KeyOctave:
    class Meta:
        name = "key-octave"

    number: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    cancel: KeyOctaveCancel | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
