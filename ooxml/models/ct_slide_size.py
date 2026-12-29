from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_slide_size_type import StSlideSizeType

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtSlideSize:
    class Meta:
        name = "CT_SlideSize"

    cx: int = field(
        metadata={
            "type": "Attribute",
            "min_inclusive": 914400,
            "max_inclusive": 51206400,
        }
    )
    cy: int = field(
        metadata={
            "type": "Attribute",
            "min_inclusive": 914400,
            "max_inclusive": 51206400,
        }
    )
    type_value: StSlideSizeType = field(
        default=StSlideSizeType.CUSTOM,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
