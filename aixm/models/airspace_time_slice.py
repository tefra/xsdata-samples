from __future__ import annotations

from dataclasses import dataclass

from aixm.models.airspace_time_slice_type import AirspaceTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AirspaceTimeSlice(AirspaceTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
