from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class BeatUnitDot:
    class Meta:
        name = "beat-unit-dot"
