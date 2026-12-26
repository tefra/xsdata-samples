from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(kw_only=True)
class NormalNotes:
    class Meta:
        name = "normal-notes"

    value: str = field()
