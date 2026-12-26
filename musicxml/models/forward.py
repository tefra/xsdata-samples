from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.duration import Duration
from musicxml.models.footnote import Footnote
from musicxml.models.level import Level
from musicxml.models.staff import Staff
from musicxml.models.voice import Voice


@dataclass(kw_only=True)
class Forward:
    class Meta:
        name = "forward"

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
    voice: Voice | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    staff: Staff | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
