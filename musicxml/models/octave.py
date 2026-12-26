from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class Octave:
    class Meta:
        name = "octave"

    value: str = field()
