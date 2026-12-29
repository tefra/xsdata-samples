from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.st_shape_type import StShapeType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtPresetGeometry2D:
    class Meta:
        name = "CT_PresetGeometry2D"

    av_lst: CtGeomGuideList | None = field(
        default=None,
        metadata={
            "name": "avLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    prst: StShapeType = field(
        metadata={
            "type": "Attribute",
        }
    )
