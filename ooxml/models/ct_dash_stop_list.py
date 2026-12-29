from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_dash_stop import CtDashStop

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


@dataclass(kw_only=True)
class CtDashStopList:
    class Meta:
        name = "CT_DashStopList"

    ds: list[CtDashStop] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://schemas.openxmlformats.org/drawingml/2006/main",
        },
    )
