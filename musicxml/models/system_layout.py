from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.system_distance import SystemDistance
from musicxml.models.system_dividers import SystemDividers
from musicxml.models.system_margins import SystemMargins
from musicxml.models.top_system_distance import TopSystemDistance


@dataclass(kw_only=True)
class SystemLayout:
    class Meta:
        name = "system-layout"

    system_margins: SystemMargins | None = field(
        default=None,
        metadata={
            "name": "system-margins",
            "type": "Element",
        },
    )
    system_distance: SystemDistance | None = field(
        default=None,
        metadata={
            "name": "system-distance",
            "type": "Element",
        },
    )
    top_system_distance: TopSystemDistance | None = field(
        default=None,
        metadata={
            "name": "top-system-distance",
            "type": "Element",
        },
    )
    system_dividers: SystemDividers | None = field(
        default=None,
        metadata={
            "name": "system-dividers",
            "type": "Element",
        },
    )
