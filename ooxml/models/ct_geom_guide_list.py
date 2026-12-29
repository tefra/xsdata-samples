from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_geom_guide import CtGeomGuide

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtGeomGuideList:
    class Meta:
        name = "CT_GeomGuideList"

    gd: list[CtGeomGuide] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
