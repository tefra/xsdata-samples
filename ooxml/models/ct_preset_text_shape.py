from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_geom_guide_list import CtGeomGuideList
from ooxml.models.st_text_shape_type import StTextShapeType

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtPresetTextShape:
    class Meta:
        name = "CT_PresetTextShape"

    av_lst: CtGeomGuideList | None = field(
        default=None,
        metadata={
            "name": "avLst",
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
    prst: StTextShapeType = field(
        metadata={
            "type": "Attribute",
        }
    )
