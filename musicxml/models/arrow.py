from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.arrow_direction import ArrowDirection
from musicxml.models.arrow_placement import ArrowPlacement
from musicxml.models.arrow_style import ArrowStyle
from musicxml.models.arrowhead import Arrowhead
from musicxml.models.circular_arrow import CircularArrow


@dataclass(kw_only=True)
class Arrow:
    class Meta:
        name = "arrow"

    default_x: str | None = field(
        default=None,
        metadata={
            "name": "default-x",
            "type": "Attribute",
        },
    )
    smufl: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    placement: ArrowPlacement | None = field(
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
    choice: list[ArrowDirection | ArrowStyle | Arrowhead | CircularArrow] = (
        field(
            default_factory=list,
            metadata={
                "type": "Elements",
                "choices": (
                    {
                        "name": "arrow-direction",
                        "type": ArrowDirection,
                    },
                    {
                        "name": "arrow-style",
                        "type": ArrowStyle,
                    },
                    {
                        "name": "arrowhead",
                        "type": Arrowhead,
                    },
                    {
                        "name": "circular-arrow",
                        "type": CircularArrow,
                    },
                ),
                "min_occurs": 1,
                "max_occurs": 3,
            },
        )
    )
