from __future__ import annotations

from dataclasses import dataclass

from aixm.models.angle_indication_time_slice_type import (
    AngleIndicationTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AngleIndicationTimeSlice(AngleIndicationTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
