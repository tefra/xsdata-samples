from __future__ import annotations

from dataclasses import dataclass

from aixm.models.aerial_refuelling_time_slice_type import (
    AerialRefuellingTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AerialRefuellingTimeSlice(AerialRefuellingTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
