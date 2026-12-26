from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class Rfz:
    class Meta:
        name = "rfz"
