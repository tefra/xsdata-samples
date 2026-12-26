from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class Pp:
    class Meta:
        name = "pp"
