from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.instrument_approach_procedure_time_slice import (
    InstrumentApproachProcedureTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class InstrumentApproachProcedureTimeSlicePropertyType:
    instrument_approach_procedure_time_slice: InstrumentApproachProcedureTimeSlice = field(
        metadata={
            "name": "InstrumentApproachProcedureTimeSlice",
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
