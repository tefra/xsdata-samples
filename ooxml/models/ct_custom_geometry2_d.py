from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_adjust_handle_list import CtAdjustHandleList
from ooxml.models.ct_connection_site_list import CtConnectionSiteList
from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.ct_geom_rect import CtGeomRect
from ooxml.models.ct_path2_dlist import CtPath2Dlist

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtCustomGeometry2D:
    class Meta:
        name = "CT_CustomGeometry2D"

    av_lst: CtGeomGuideList | None = field(
        default=None,
        metadata={
            "name": "avLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    gd_lst: CtGeomGuideList | None = field(
        default=None,
        metadata={
            "name": "gdLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    ah_lst: CtAdjustHandleList | None = field(
        default=None,
        metadata={
            "name": "ahLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    cxn_lst: CtConnectionSiteList | None = field(
        default=None,
        metadata={
            "name": "cxnLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    rect: CtGeomRect | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    path_lst: CtPath2Dlist = field(
        metadata={
            "name": "pathLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        }
    )
