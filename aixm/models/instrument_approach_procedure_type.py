from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_procedure_type import AbstractProcedureType
from aixm.models.instrument_approach_procedure_time_slice_property_type import (
    InstrumentApproachProcedureTimeSlicePropertyType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class InstrumentApproachProcedureType(AbstractProcedureType):
    time_slice: list[InstrumentApproachProcedureTimeSlicePropertyType] = field(
        default_factory=list,
        metadata={
            "name": "timeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "min_occurs": 1,
        },
    )
