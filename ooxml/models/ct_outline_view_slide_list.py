from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_outline_view_slide_entry import CtOutlineViewSlideEntry

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtOutlineViewSlideList:
    class Meta:
        name = "CT_OutlineViewSlideList"

    sld: list[CtOutlineViewSlideEntry] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
