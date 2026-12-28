from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.feature import Feature
from musicxml.models.grouping_type import GroupingType


@dataclass(kw_only=True)
class Grouping:
    class Meta:
        name = "grouping"

    type_value: GroupingType = field(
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
    member_of: str | None = field(
        default=None,
        metadata={
            "name": "member-of",
            "type": "Attribute",
        },
    )
    number: str = field(
        default="1",
        metadata={
            "type": "Attribute",
        },
    )
    feature: list[Feature] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
