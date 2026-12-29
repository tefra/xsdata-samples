from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_common_view_properties import CtCommonViewProperties
from ooxml.models.ct_guide_list import CtGuideList

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtCommonSlideViewProperties:
    class Meta:
        name = "CT_CommonSlideViewProperties"

    c_view_pr: CtCommonViewProperties = field(
        metadata={
            "name": "cViewPr",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        }
    )
    guide_lst: CtGuideList | None = field(
        default=None,
        metadata={
            "name": "guideLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
        },
    )
    snap_to_grid: bool = field(
        default=True,
        metadata={
            "name": "snapToGrid",
            "type": "Attribute",
        },
    )
    snap_to_objects: bool = field(
        default=False,
        metadata={
            "name": "snapToObjects",
            "type": "Attribute",
        },
    )
    show_guides: bool = field(
        default=False,
        metadata={
            "name": "showGuides",
            "type": "Attribute",
        },
    )
