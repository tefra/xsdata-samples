from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.measure_numbering_halign import MeasureNumberingHalign
from musicxml.models.measure_numbering_multiple_rest_always import (
    MeasureNumberingMultipleRestAlways,
)
from musicxml.models.measure_numbering_multiple_rest_range import (
    MeasureNumberingMultipleRestRange,
)
from musicxml.models.measure_numbering_system import MeasureNumberingSystem
from musicxml.models.measure_numbering_valign import MeasureNumberingValign


@dataclass(kw_only=True)
class MeasureNumbering:
    class Meta:
        name = "measure-numbering"

    system: MeasureNumberingSystem | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    valign: MeasureNumberingValign | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    halign: MeasureNumberingHalign | None = field(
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
    multiple_rest_range: MeasureNumberingMultipleRestRange | None = field(
        default=None,
        metadata={
            "name": "multiple-rest-range",
            "type": "Attribute",
        },
    )
    multiple_rest_always: MeasureNumberingMultipleRestAlways | None = field(
        default=None,
        metadata={
            "name": "multiple-rest-always",
            "type": "Attribute",
        },
    )
    staff: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field()
