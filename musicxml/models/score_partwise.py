from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.credit import Credit
from musicxml.models.defaults import Defaults
from musicxml.models.identification import Identification
from musicxml.models.movement_number import MovementNumber
from musicxml.models.movement_title import MovementTitle
from musicxml.models.part import Part
from musicxml.models.part_list import PartList
from musicxml.models.work import Work


@dataclass(kw_only=True)
class ScorePartwise:
    class Meta:
        name = "score-partwise"

    version: str = field(
        default="1.0",
        metadata={
            "type": "Attribute",
        },
    )
    work: Work | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    movement_number: MovementNumber | None = field(
        default=None,
        metadata={
            "name": "movement-number",
            "type": "Element",
        },
    )
    movement_title: MovementTitle | None = field(
        default=None,
        metadata={
            "name": "movement-title",
            "type": "Element",
        },
    )
    identification: Identification | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    defaults: Defaults | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    credit: list[Credit] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    part_list: PartList = field(
        metadata={
            "name": "part-list",
            "type": "Element",
        }
    )
    part: list[Part] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "min_occurs": 1,
        },
    )
