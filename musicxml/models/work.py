from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.opus import Opus
from musicxml.models.work_number import WorkNumber
from musicxml.models.work_title import WorkTitle


@dataclass(kw_only=True)
class Work:
    class Meta:
        name = "work"

    work_number: WorkNumber | None = field(
        default=None,
        metadata={
            "name": "work-number",
            "type": "Element",
        },
    )
    work_title: WorkTitle | None = field(
        default=None,
        metadata={
            "name": "work-title",
            "type": "Element",
        },
    )
    opus: Opus | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
