from __future__ import annotations

from dataclasses import dataclass

from aixm.models.departure_leg_time_slice_type import DepartureLegTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class DepartureLegTimeSlice(DepartureLegTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
