from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class Cue:
    class Meta:
        name = "cue"
