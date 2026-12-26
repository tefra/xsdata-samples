from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.tuplet_dot import TupletDot
from musicxml.models.tuplet_number_1 import TupletNumber1
from musicxml.models.tuplet_type_1 import TupletType1


@dataclass(kw_only=True)
class TupletNormal:
    class Meta:
        name = "tuplet-normal"

    tuplet_number: TupletNumber1 | None = field(
        default=None,
        metadata={
            "name": "tuplet-number",
            "type": "Element",
        },
    )
    tuplet_type: TupletType1 | None = field(
        default=None,
        metadata={
            "name": "tuplet-type",
            "type": "Element",
        },
    )
    tuplet_dot: list[TupletDot] = field(
        default_factory=list,
        metadata={
            "name": "tuplet-dot",
            "type": "Element",
        },
    )
