from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class MetronomeDot:
    class Meta:
        name = "metronome-dot"
