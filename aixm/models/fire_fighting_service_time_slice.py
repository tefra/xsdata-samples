from __future__ import annotations

from dataclasses import dataclass

from aixm.models.fire_fighting_service_time_slice_type import (
    FireFightingServiceTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class FireFightingServiceTimeSlice(FireFightingServiceTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
