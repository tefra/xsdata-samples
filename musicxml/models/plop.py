from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.plop_line_length import PlopLineLength
from musicxml.models.plop_line_shape import PlopLineShape
from musicxml.models.plop_line_type import PlopLineType
from musicxml.models.plop_placement import PlopPlacement


@dataclass(kw_only=True)
class Plop:
    class Meta:
        name = "plop"

    line_shape: PlopLineShape | None = field(
        default=None,
        metadata={
            "name": "line-shape",
            "type": "Attribute",
        },
    )
    placement: PlopPlacement | None = field(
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
    space_length: str | None = field(
        default=None,
        metadata={
            "name": "space-length",
            "type": "Attribute",
        },
    )
    dash_length: str | None = field(
        default=None,
        metadata={
            "name": "dash-length",
            "type": "Attribute",
        },
    )
    line_length: PlopLineLength | None = field(
        default=None,
        metadata={
            "name": "line-length",
            "type": "Attribute",
        },
    )
    line_type: PlopLineType | None = field(
        default=None,
        metadata={
            "name": "line-type",
            "type": "Attribute",
        },
    )
