from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_line_end_length import StLineEndLength
from ooxml.models.st_line_end_type import StLineEndType
from ooxml.models.st_line_end_width import StLineEndWidth

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtLineEndProperties:
    class Meta:
        name = "CT_LineEndProperties"

    type_value: StLineEndType = field(
        default=StLineEndType.NONE,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    w: StLineEndWidth | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    len: StLineEndLength | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
