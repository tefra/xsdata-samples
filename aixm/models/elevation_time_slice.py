from __future__ import annotations

from dataclasses import dataclass

from aixm.models.elevation_time_slice_type import ElevationTimeSliceType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ElevationTimeSlice(ElevationTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
