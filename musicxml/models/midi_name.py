from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class MidiName:
    class Meta:
        name = "midi-name"

    value: str = field()
