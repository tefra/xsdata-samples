from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_bottom_page_border import CtBottomPageBorder
from ooxml.models.ct_page_border import CtPageBorder
from ooxml.models.ct_top_page_border import CtTopPageBorder
from ooxml.models.st_page_border_display import StPageBorderDisplay
from ooxml.models.st_page_border_offset import StPageBorderOffset
from ooxml.models.st_page_border_zorder import StPageBorderZorder

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtPageBorders:
    class Meta:
        name = "CT_PageBorders"

    top: CtTopPageBorder | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    left: CtPageBorder | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    bottom: CtBottomPageBorder | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    right: CtPageBorder | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    z_order: StPageBorderZorder = field(
        default=StPageBorderZorder.FRONT,
        metadata={
            "name": "zOrder",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    display: StPageBorderDisplay | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
    offset_from: StPageBorderOffset = field(
        default=StPageBorderOffset.TEXT,
        metadata={
            "name": "offsetFrom",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        },
    )
