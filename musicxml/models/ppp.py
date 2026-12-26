from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class Ppp:
    class Meta:
        name = "ppp"
