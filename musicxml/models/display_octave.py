from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class DisplayOctave:
    class Meta:
        name = "display-octave"

    value: str = field()
