from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_adj import CtAdj

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


@dataclass(kw_only=True)
class CtAdjLst:
    class Meta:
        name = "CT_AdjLst"

    adj: list[CtAdj] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/diagram",
        },
    )
