from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_surveillance_radar_type import (
    AbstractSurveillanceRadarType,
)
from aixm.models.primary_surveillance_radar_time_slice_property_type import (
    PrimarySurveillanceRadarTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class PrimarySurveillanceRadarType(AbstractSurveillanceRadarType):
    time_slice: list[PrimarySurveillanceRadarTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
