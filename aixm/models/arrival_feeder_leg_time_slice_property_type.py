from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.arrival_feeder_leg_time_slice import ArrivalFeederLegTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ArrivalFeederLegTimeSlicePropertyType:
    arrival_feeder_leg_time_slice: ArrivalFeederLegTimeSlice = field(
        metadata={
            "name": "ArrivalFeederLegTimeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
