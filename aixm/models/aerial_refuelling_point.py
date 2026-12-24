from __future__ import annotations

from dataclasses import dataclass

from aixm.models.aerial_refuelling_point_type import AerialRefuellingPointType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AerialRefuellingPoint(AerialRefuellingPointType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
