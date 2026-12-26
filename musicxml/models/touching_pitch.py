from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class TouchingPitch:
    class Meta:
        name = "touching-pitch"
