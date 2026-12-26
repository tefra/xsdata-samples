from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.footnote import Footnote
from musicxml.models.group_abbreviation import GroupAbbreviation
from musicxml.models.group_abbreviation_display import GroupAbbreviationDisplay
from musicxml.models.group_barline import GroupBarline
from musicxml.models.group_name import GroupName
from musicxml.models.group_name_display import GroupNameDisplay
from musicxml.models.group_symbol import GroupSymbol
from musicxml.models.group_time import GroupTime
from musicxml.models.level import Level
from musicxml.models.part_group_type import PartGroupType


@dataclass(kw_only=True)
class PartGroup:
    class Meta:
        name = "part-group"

    type_value: PartGroupType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    number: str = field(
        default="1",
        metadata={
            "type": "Attribute",
        },
    )
    group_name: GroupName | None = field(
        default=None,
        metadata={
            "name": "group-name",
            "type": "Element",
        },
    )
    group_name_display: GroupNameDisplay | None = field(
        default=None,
        metadata={
            "name": "group-name-display",
            "type": "Element",
        },
    )
    group_abbreviation: GroupAbbreviation | None = field(
        default=None,
        metadata={
            "name": "group-abbreviation",
            "type": "Element",
        },
    )
    group_abbreviation_display: GroupAbbreviationDisplay | None = field(
        default=None,
        metadata={
            "name": "group-abbreviation-display",
            "type": "Element",
        },
    )
    group_symbol: GroupSymbol | None = field(
        default=None,
        metadata={
            "name": "group-symbol",
            "type": "Element",
        },
    )
    group_barline: GroupBarline | None = field(
        default=None,
        metadata={
            "name": "group-barline",
            "type": "Element",
        },
    )
    group_time: GroupTime | None = field(
        default=None,
        metadata={
            "name": "group-time",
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
