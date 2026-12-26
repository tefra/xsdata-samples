from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class SoundingPitch:
    class Meta:
        name = "sounding-pitch"
