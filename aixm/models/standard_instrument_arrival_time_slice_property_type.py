from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.standard_instrument_arrival_time_slice import (
    StandardInstrumentArrivalTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardInstrumentArrivalTimeSlicePropertyType:
    standard_instrument_arrival_time_slice: StandardInstrumentArrivalTimeSlice = field(
        metadata={
            "name": "StandardInstrumentArrivalTimeSlice",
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
