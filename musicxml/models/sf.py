from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class Sf:
    class Meta:
        name = "sf"
