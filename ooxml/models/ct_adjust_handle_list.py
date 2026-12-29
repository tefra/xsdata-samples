from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_polar_adjust_handle import CtPolarAdjustHandle
from ooxml.models.ct_xyadjust_handle import CtXyadjustHandle

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtAdjustHandleList:
    class Meta:
        name = "CT_AdjustHandleList"

    ah_xy_or_ah_polar: list[CtXyadjustHandle | CtPolarAdjustHandle] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ahXY",
                    "type": CtXyadjustHandle,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
                {
                    "name": "ahPolar",
                    "type": CtPolarAdjustHandle,
                    "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
                },
            ),
        },
    )
