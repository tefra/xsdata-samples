from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class MidiChannel:
    class Meta:
        name = "midi-channel"

    value: str = field()
