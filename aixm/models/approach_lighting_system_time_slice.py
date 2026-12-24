from __future__ import annotations

from dataclasses import dataclass

from aixm.models.approach_lighting_system_time_slice_type import (
    ApproachLightingSystemTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ApproachLightingSystemTimeSlice(ApproachLightingSystemTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
