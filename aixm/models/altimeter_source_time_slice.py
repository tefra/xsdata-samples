from __future__ import annotations

from dataclasses import dataclass

from aixm.models.altimeter_source_time_slice_type import (
    AltimeterSourceTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AltimeterSourceTimeSlice(AltimeterSourceTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
