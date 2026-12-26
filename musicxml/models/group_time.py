from __future__ import annotations

from dataclasses import dataclass


@dataclass(kw_only=True)
class GroupTime:
    class Meta:
        name = "group-time"
