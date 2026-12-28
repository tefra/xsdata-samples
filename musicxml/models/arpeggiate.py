from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.arpeggiate_direction import ArpeggiateDirection
from musicxml.models.arpeggiate_number import ArpeggiateNumber
from musicxml.models.arpeggiate_placement import ArpeggiatePlacement
from musicxml.models.arpeggiate_unbroken import ArpeggiateUnbroken


@dataclass(kw_only=True)
class Arpeggiate:
    class Meta:
        name = "arpeggiate"

    number: ArpeggiateNumber | None = field(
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
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    placement: ArpeggiatePlacement | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    relative_y: str | None = field(
        default=None,
        metadata={
            "name": "relative-y",
            "type": "Attribute",
        },
    )
    relative_x: str | None = field(
        default=None,
        metadata={
            "name": "relative-x",
            "type": "Attribute",
        },
    )
    default_y: str | None = field(
        default=None,
        metadata={
            "name": "default-y",
            "type": "Attribute",
        },
    )
    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    unbroken: ArpeggiateUnbroken | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    direction: ArpeggiateDirection | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
