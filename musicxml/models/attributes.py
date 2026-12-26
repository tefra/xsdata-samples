from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.clef import Clef
from musicxml.models.directive import Directive
from musicxml.models.divisions import Divisions
from musicxml.models.footnote import Footnote
from musicxml.models.for_part import ForPart
from musicxml.models.instruments import Instruments
from musicxml.models.key import Key
from musicxml.models.level import Level
from musicxml.models.measure_style import MeasureStyle
from musicxml.models.part_symbol import PartSymbol
from musicxml.models.staff_details import StaffDetails
from musicxml.models.staves import Staves
from musicxml.models.time import Time
from musicxml.models.transpose import Transpose


@dataclass(kw_only=True)
class Attributes:
    class Meta:
        name = "attributes"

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
    divisions: Divisions | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    key: list[Key] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    time: list[Time] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    staves: Staves | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    part_symbol: PartSymbol | None = field(
        default=None,
        metadata={
            "name": "part-symbol",
            "type": "Element",
        },
    )
    instruments: Instruments | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    clef: list[Clef] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    staff_details: list[StaffDetails] = field(
        default_factory=list,
        metadata={
            "name": "staff-details",
            "type": "Element",
        },
    )
    transpose_or_for_part: list[Transpose | ForPart] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "transpose",
                    "type": Transpose,
                },
                {
                    "name": "for-part",
                    "type": ForPart,
                },
            ),
        },
    )
    directive: list[Directive] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    measure_style: list[MeasureStyle] = field(
        default_factory=list,
        metadata={
            "name": "measure-style",
            "type": "Element",
        },
    )
