from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.pull_off_number import PullOffNumber
from musicxml.models.pull_off_placement import PullOffPlacement
from musicxml.models.pull_off_type import PullOffType


@dataclass(kw_only=True)
class PullOff:
    class Meta:
        name = "pull-off"

    type_value: PullOffType = field(
        metadata={
            "name": "type",
            "type": "Attribute",
        }
    )
    placement: PullOffPlacement | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    font_weight: str | None = field(
        default=None,
        metadata={
            "name": "font-weight",
            "type": "Attribute",
        },
    )
    font_size: str | None = field(
        default=None,
        metadata={
            "name": "font-size",
            "type": "Attribute",
        },
    )
    font_style: str | None = field(
        default=None,
        metadata={
            "name": "font-style",
            "type": "Attribute",
        },
    )
    font_family: str | None = field(
        default=None,
        metadata={
            "name": "font-family",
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
    number: PullOffNumber = field(
        default=PullOffNumber.VALUE_1,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
