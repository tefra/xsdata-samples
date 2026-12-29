from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_horizontal_alignment import StHorizontalAlignment
from ooxml.models.st_text_rotation_value import StTextRotationValue
from ooxml.models.st_vertical_alignment_2 import StVerticalAlignment2

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


@dataclass(kw_only=True)
class CtCellAlignment:
    class Meta:
        name = "CT_CellAlignment"

    horizontal: StHorizontalAlignment | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    vertical: StVerticalAlignment2 = field(
        default=StVerticalAlignment2.BOTTOM,
        metadata={
            "type": "Attribute",
        },
    )
    text_rotation: int | StTextRotationValue | None = field(
        default=None,
        metadata={
            "name": "textRotation",
            "type": "Attribute",
            "max_inclusive": 180,
        },
    )
    wrap_text: bool | None = field(
        default=None,
        metadata={
            "name": "wrapText",
            "type": "Attribute",
        },
    )
    indent: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    relative_indent: int | None = field(
        default=None,
        metadata={
            "name": "relativeIndent",
            "type": "Attribute",
        },
    )
    justify_last_line: bool | None = field(
        default=None,
        metadata={
            "name": "justifyLastLine",
            "type": "Attribute",
        },
    )
    shrink_to_fit: bool | None = field(
        default=None,
        metadata={
            "name": "shrinkToFit",
            "type": "Attribute",
        },
    )
    reading_order: int | None = field(
        default=None,
        metadata={
            "name": "readingOrder",
            "type": "Attribute",
        },
    )
