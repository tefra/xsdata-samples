from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.actual_notes import ActualNotes
from musicxml.models.normal_dot import NormalDot
from musicxml.models.normal_notes import NormalNotes
from musicxml.models.normal_type import NormalType


@dataclass(kw_only=True)
class TimeModification:
    class Meta:
        name = "time-modification"

    actual_notes: ActualNotes = field(
        metadata={
            "name": "actual-notes",
            "type": "Element",
        }
    )
    normal_notes: NormalNotes = field(
        metadata={
            "name": "normal-notes",
            "type": "Element",
        }
    )
    normal_type: NormalType | None = field(
        default=None,
        metadata={
            "name": "normal-type",
            "type": "Element",
        },
    )
    normal_dot: list[NormalDot] = field(
        default_factory=list,
        metadata={
            "name": "normal-dot",
            "type": "Element",
        },
    )
