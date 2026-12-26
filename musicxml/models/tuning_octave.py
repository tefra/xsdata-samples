from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class TuningOctave:
    class Meta:
        name = "tuning-octave"

    value: str = field()
