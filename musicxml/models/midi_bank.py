from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class MidiBank:
    class Meta:
        name = "midi-bank"

    value: str = field()
