from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class MidiProgram:
    class Meta:
        name = "midi-program"

    value: str = field()
