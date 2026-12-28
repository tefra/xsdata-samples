from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.tuplet_actual import TupletActual
from musicxml.models.tuplet_bracket import TupletBracket
from musicxml.models.tuplet_line_shape import TupletLineShape
from musicxml.models.tuplet_normal import TupletNormal
from musicxml.models.tuplet_number_2 import TupletNumber2
from musicxml.models.tuplet_placement import TupletPlacement
from musicxml.models.tuplet_show_number import TupletShowNumber
from musicxml.models.tuplet_show_type import TupletShowType
from musicxml.models.tuplet_type_2 import TupletType2


@dataclass(kw_only=True)
class Tuplet:
    class Meta:
        name = "tuplet"

    type_value: TupletType2 = field(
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
    placement: TupletPlacement | None = field(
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
    line_shape: TupletLineShape | None = field(
        default=None,
        metadata={
            "name": "line-shape",
            "type": "Attribute",
        },
    )
    show_type: TupletShowType | None = field(
        default=None,
        metadata={
            "name": "show-type",
            "type": "Attribute",
        },
    )
    show_number: TupletShowNumber | None = field(
        default=None,
        metadata={
            "name": "show-number",
            "type": "Attribute",
        },
    )
    bracket: TupletBracket | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    number: TupletNumber2 | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    tuplet_actual: TupletActual | None = field(
        default=None,
        metadata={
            "name": "tuplet-actual",
            "type": "Element",
        },
    )
    tuplet_normal: TupletNormal | None = field(
        default=None,
        metadata={
            "name": "tuplet-normal",
            "type": "Element",
        },
    )
