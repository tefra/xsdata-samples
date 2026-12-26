from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.line_detail_line_type import LineDetailLineType
from musicxml.models.line_detail_print_object import LineDetailPrintObject


@dataclass(kw_only=True)
class LineDetail:
    class Meta:
        name = "line-detail"

    line: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    print_object: LineDetailPrintObject | None = field(
        default=None,
        metadata={
            "name": "print-object",
            "type": "Attribute",
        },
    )
    line_type: LineDetailLineType | None = field(
        default=None,
        metadata={
            "name": "line-type",
            "type": "Attribute",
        },
    )
    color: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    width: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
