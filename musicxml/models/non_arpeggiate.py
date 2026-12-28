from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.non_arpeggiate_number import NonArpeggiateNumber
from musicxml.models.non_arpeggiate_placement import NonArpeggiatePlacement
from musicxml.models.non_arpeggiate_type import NonArpeggiateType


@dataclass(kw_only=True)
class NonArpeggiate:
    class Meta:
        name = "non-arpeggiate"

    type_value: NonArpeggiateType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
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
    placement: NonArpeggiatePlacement | None = field(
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
    number: NonArpeggiateNumber | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
