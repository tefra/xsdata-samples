from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.direction_directive import DirectionDirective
from musicxml.models.direction_placement import DirectionPlacement
from musicxml.models.direction_system import DirectionSystem
from musicxml.models.direction_type import DirectionType
from musicxml.models.footnote import Footnote
from musicxml.models.level import Level
from musicxml.models.listening import Listening
from musicxml.models.offset import Offset
from musicxml.models.sound import Sound
from musicxml.models.staff import Staff
from musicxml.models.voice import Voice


@dataclass(kw_only=True)
class Direction:
    class Meta:
        name = "direction"

    placement: DirectionPlacement | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "id": True,
        },
    )
    system: DirectionSystem | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    directive: DirectionDirective | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    direction_type: list[DirectionType] = field(
        default_factory=list,
        metadata={
            "name": "direction-type",
            "type": "Element",
            "min_occurs": 1,
        },
    )
    offset: Offset | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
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
    sound: Sound | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    listening: Listening | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
