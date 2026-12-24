from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_procedure_type import AbstractProcedureType
from aixm.models.standard_instrument_departure_time_slice_property_type import (
    StandardInstrumentDepartureTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardInstrumentDepartureType(AbstractProcedureType):
    time_slice: list[StandardInstrumentDepartureTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
