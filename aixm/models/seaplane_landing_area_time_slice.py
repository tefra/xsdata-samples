from __future__ import annotations

from dataclasses import dataclass

from aixm.models.seaplane_landing_area_time_slice_type import (
    SeaplaneLandingAreaTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SeaplaneLandingAreaTimeSlice(SeaplaneLandingAreaTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
