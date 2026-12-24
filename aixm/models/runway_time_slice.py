from __future__ import annotations

from dataclasses import dataclass

from aixm.models.runway_time_slice_type import RunwayTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayTimeSlice(RunwayTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
