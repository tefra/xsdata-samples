from __future__ import annotations

from dataclasses import dataclass, field

from musicxml.models.bottom_margin import BottomMargin
from musicxml.models.left_margin import LeftMargin
from musicxml.models.page_margins_type import PageMarginsType
from musicxml.models.right_margin import RightMargin
from musicxml.models.top_margin import TopMargin


@dataclass(kw_only=True)
class PageMargins:
    class Meta:
        name = "page-margins"

    type_value: PageMarginsType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    left_margin: LeftMargin = field(
        metadata={
            "name": "left-margin",
            "type": "Element",
        }
    )
    right_margin: RightMargin = field(
        metadata={
            "name": "right-margin",
            "type": "Element",
        }
    )
    top_margin: TopMargin = field(
        metadata={
            "name": "top-margin",
            "type": "Element",
        }
    )
    bottom_margin: BottomMargin = field(
        metadata={
            "name": "bottom-margin",
            "type": "Element",
        }
    )
