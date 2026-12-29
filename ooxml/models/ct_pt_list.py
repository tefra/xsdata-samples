from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_pt import CtPt

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtPtList:
    class Meta:
        name = "CT_PtList"

    pt: list[CtPt] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
