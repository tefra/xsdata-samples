from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_page_border import CtPageBorder

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtBottomPageBorder(CtPageBorder):
    class Meta:
        name = "CT_BottomPageBorder"

    bottom_left: str | None = field(
        default=None,
        metadata={
            "name": "bottomLeft",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
    bottom_right: str | None = field(
        default=None,
        metadata={
            "name": "bottomRight",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
