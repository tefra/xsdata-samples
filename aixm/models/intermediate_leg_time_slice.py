from __future__ import annotations

from dataclasses import dataclass

from aixm.models.intermediate_leg_time_slice_type import (
    IntermediateLegTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class IntermediateLegTimeSlice(IntermediateLegTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
