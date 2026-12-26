from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.duration import Duration
from musicxml.models.footnote import Footnote
from musicxml.models.level import Level


@dataclass(kw_only=True)
class Backup:
    class Meta:
        name = "backup"

    duration: Duration = field(
        metadata={
            "type": "Element",
        }
    )
    footnote: Footnote | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    level: Level | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
