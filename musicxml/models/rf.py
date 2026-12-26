from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class Rf:
    class Meta:
        name = "rf"
