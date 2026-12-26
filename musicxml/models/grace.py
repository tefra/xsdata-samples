from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.grace_slash import GraceSlash


@dataclass(kw_only=True)
class Grace:
    class Meta:
        name = "grace"

    steal_time_previous: str | None = field(
        default=None,
        metadata={
            "name": "steal-time-previous",
            "type": "Attribute",
        },
    )
    slash: GraceSlash | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    make_time: str | None = field(
        default=None,
        metadata={
            "name": "make-time",
            "type": "Attribute",
        },
    )
    steal_time_following: str | None = field(
        default=None,
        metadata={
            "name": "steal-time-following",
            "type": "Attribute",
        },
    )
