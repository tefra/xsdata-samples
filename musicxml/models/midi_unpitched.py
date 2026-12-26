from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class MidiUnpitched:
    class Meta:
        name = "midi-unpitched"

    value: str = field()
