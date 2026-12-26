from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class NormalDot:
    class Meta:
        name = "normal-dot"
