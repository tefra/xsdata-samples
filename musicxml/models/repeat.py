from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.repeat_after_jump import RepeatAfterJump
from musicxml.models.repeat_direction import RepeatDirection
from musicxml.models.repeat_winged import RepeatWinged


@dataclass(kw_only=True)
class Repeat:
    class Meta:
        name = "repeat"

    direction: RepeatDirection = field(
        metadata={
            "type": "Attribute",
        }
    )
    winged: RepeatWinged | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    after_jump: RepeatAfterJump | None = field(
        default=None,
        metadata={
            "name": "after-jump",
            "type": "Attribute",
        },
    )
    times: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
