from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.standard_instrument_departure_time_slice import (
    StandardInstrumentDepartureTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardInstrumentDepartureTimeSlicePropertyType:
    standard_instrument_departure_time_slice: StandardInstrumentDepartureTimeSlice = field(
        metadata={
            "name": "StandardInstrumentDepartureTimeSlice",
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
