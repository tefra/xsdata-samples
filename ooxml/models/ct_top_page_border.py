from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_page_border import CtPageBorder

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtTopPageBorder(CtPageBorder):
    class Meta:
        name = "CT_TopPageBorder"

    top_left: str | None = field(
        default=None,
        metadata={
            "name": "topLeft",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
    top_right: str | None = field(
        default=None,
        metadata={
            "name": "topRight",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
        },
    )
