from __future__ import annotations

from dataclasses import dataclass

from aixm.models.pilot_controlled_lighting_time_slice_type import (
    PilotControlledLightingTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PilotControlledLightingTimeSlice(PilotControlledLightingTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
