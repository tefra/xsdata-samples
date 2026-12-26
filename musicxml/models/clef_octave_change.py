from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class ClefOctaveChange:
    class Meta:
        name = "clef-octave-change"

    value: str = field()
