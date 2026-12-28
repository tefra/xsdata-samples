from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.part_clef import PartClef
from musicxml.models.part_transpose import PartTranspose


@dataclass(kw_only=True)
class ForPart:
    class Meta:
        name = "for-part"

    number: str | None = field(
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
    part_clef: PartClef | None = field(
        default=None,
        metadata={
            "name": "part-clef",
            "type": "Element",
        },
    )
    part_transpose: PartTranspose = field(
        metadata={
            "name": "part-transpose",
            "type": "Element",
        }
    )
