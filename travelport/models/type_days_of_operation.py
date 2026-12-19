from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.travelport.com/schema/air_v52_0"


@dataclass(kw_only=True)
class TypeDaysOfOperation:
    class Meta:
        name = "typeDaysOfOperation"

    mon: bool | None = field(
        default=None,
        metadata={
            "name": "Mon",
            "type": "Attribute",
        },
    )
    tue: bool | None = field(
        default=None,
        metadata={
            "name": "Tue",
            "type": "Attribute",
        },
    )
    wed: bool | None = field(
        default=None,
        metadata={
            "name": "Wed",
            "type": "Attribute",
        },
    )
    thu: bool | None = field(
        default=None,
        metadata={
            "name": "Thu",
            "type": "Attribute",
        },
    )
    fri: bool | None = field(
        default=None,
        metadata={
            "name": "Fri",
            "type": "Attribute",
        },
    )
    sat: bool | None = field(
        default=None,
        metadata={
            "name": "Sat",
            "type": "Attribute",
        },
    )
    sun: bool | None = field(
        default=None,
        metadata={
            "name": "Sun",
            "type": "Attribute",
        },
    )
