from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class ActualNotes:
    class Meta:
        name = "actual-notes"

    value: str = field()
