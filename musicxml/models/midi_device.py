from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class MidiDevice:
    class Meta:
        name = "midi-device"

    port: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "idref": True,
        },
    )
    value: str = field()
