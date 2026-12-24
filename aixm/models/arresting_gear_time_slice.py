from __future__ import annotations

from dataclasses import dataclass

from aixm.models.arresting_gear_time_slice_type import (
    ArrestingGearTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ArrestingGearTimeSlice(ArrestingGearTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
